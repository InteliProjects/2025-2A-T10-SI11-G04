
# mlp_fraude_pipeline.py
# Utilitários de treino/avaliação para MLP com repeated random undersampling

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from typing import Dict, List, Tuple, Optional, Any
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.neural_network import MLPClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_selection import VarianceThreshold
from sklearn.metrics import (
    roc_auc_score, average_precision_score, precision_recall_curve, roc_curve,
    f1_score, fbeta_score, confusion_matrix, PrecisionRecallDisplay, RocCurveDisplay
)
import joblib

def _coerce_target(df: pd.DataFrame, target: str) -> pd.DataFrame:
    df = df.copy()
    if df[target].dtype == bool:
        df[target] = df[target].astype(int)
    else:
        df[target] = pd.to_numeric(df[target], errors="coerce").fillna(0).astype(int)
    return df

def _drop_high_cardinality_numeric_ids(df: pd.DataFrame, target: str, max_unique: int = 50000):
    drop_cols: List[str] = []
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    for c in num_cols:
        if c == target:
            continue
        nunq = df[c].nunique(dropna=True)
        if nunq > max_unique:
            drop_cols.append(c)
    cleaned = df.drop(columns=drop_cols, errors="ignore")
    return cleaned, drop_cols

def split_train_eval(df: pd.DataFrame, target: str = "FRAUDE", test_size: float = 0.20, random_state: int = 42, max_nonfraud_test: int = 100_000):
    df = _coerce_target(df, target=target)
    df, dropped_ids = _drop_high_cardinality_numeric_ids(df, target=target, max_unique=50_000)
    train_pool, test_pool = train_test_split(df, stratify=df[target], test_size=test_size, random_state=random_state)
    test_pos = test_pool[test_pool[target] == 1]
    test_neg = test_pool[test_pool[target] == 0]
    n = min(len(test_neg), max_nonfraud_test)
    test_neg_sample = test_neg.sample(n=n, random_state=random_state)
    test_eval = pd.concat([test_pos, test_neg_sample], axis=0)
    return train_pool, test_eval, dropped_ids

def build_preprocessor(df: pd.DataFrame, target: str = "FRAUDE"):
    X = df.drop(columns=[target])
    bool_cols = X.select_dtypes(include=["bool"]).columns.tolist()
    num_cols = [c for c in X.columns if c not in bool_cols]
    num_pipe = Pipeline(steps=[("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())])
    preprocessor = ColumnTransformer(transformers=[("num", num_pipe, num_cols), ("bool", "passthrough", bool_cols)], remainder="drop")
    return preprocessor, num_cols, bool_cols

def make_balanced_train(df_train_pool: pd.DataFrame, target: str = "FRAUDE", neg_ratio: float = 1.0, random_state: Optional[int] = None) -> pd.DataFrame:
    pos = df_train_pool[df_train_pool[target] == 1]
    neg = df_train_pool[df_train_pool[target] == 0]
    n_pos = len(pos)
    n_neg = int(max(1, n_pos * neg_ratio))
    neg_sample = neg.sample(n=min(n_neg, len(neg)), random_state=random_state)
    balanced = pd.concat([pos, neg_sample], axis=0).sample(frac=1.0, random_state=random_state)
    return balanced

def train_eval_once(train_pool: pd.DataFrame, test_eval: pd.DataFrame, preprocessor: ColumnTransformer, model_params: Dict[str, Any], seed: int, target: str = "FRAUDE") -> Dict[str, Any]:
    train_bal = make_balanced_train(train_pool, target=target, neg_ratio=1.0, random_state=seed)
    X = train_bal.drop(columns=[target])
    y = train_bal[target].astype(int)
    X_test = test_eval.drop(columns=[target])
    y_test = test_eval[target].astype(int)
    from sklearn.model_selection import train_test_split
    X_tr, X_val, y_tr, y_val = train_test_split(X, y, stratify=y, test_size=0.20, random_state=seed)
    base_pipe = Pipeline(steps=[("prep", preprocessor), ("var", VarianceThreshold(threshold=0.0)), ("mlp", MLPClassifier(**model_params, early_stopping=True, n_iter_no_change=10, max_iter=1000, random_state=seed))])
    clf = CalibratedClassifierCV(base_pipe, method="sigmoid", cv=3)
    clf.fit(X_tr, y_tr)
    val_proba = clf.predict_proba(X_val)[:, 1]
    from sklearn.metrics import precision_recall_curve
    p, r, thr = precision_recall_curve(y_val, val_proba)
    f2_scores = np.where((4 * p + r) > 0, (5 * p * r) / (4 * p + r), 0.0)
    best_idx = np.argmax(f2_scores[:-1]) if len(thr) > 0 else 0
    best_thresh = float(thr[best_idx]) if len(thr) > 0 else 0.5
    test_proba = clf.predict_proba(X_test)[:, 1]
    roc = float(roc_auc_score(y_test, test_proba))
    ap = float(average_precision_score(y_test, test_proba))
    y_pred = (test_proba >= best_thresh).astype(int)
    f1 = float(f1_score(y_test, y_pred))
    f2 = float(fbeta_score(y_test, y_pred, beta=2))
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()
    return {"seed": int(seed), "roc_auc": roc, "avg_precision": ap, "f1": f1, "f2": f2, "threshold": best_thresh, "tp": int(tp), "fp": int(fp), "tn": int(tn), "fn": int(fn), "params": model_params, "model": clf}

def run_mlp_experiments(df: pd.DataFrame, target: str = "FRAUDE", n_runs: int = 20, random_state: int = 42, test_size: float = 0.20, max_nonfraud_test: int = 100_000, save_dir: str = "data"):
    rng = np.random.RandomState(random_state)
    train_pool, test_eval, dropped_ids = split_train_eval(df, target=target, test_size=test_size, random_state=random_state, max_nonfraud_test=max_nonfraud_test)
    preprocessor, num_cols, bool_cols = build_preprocessor(train_pool, target=target)
    hls_grid = [(32, 16), (64, 32), (64, 64, 32), (128, 64)]
    alpha_grid = [1e-5, 1e-4, 1e-3]
    lr_grid = [1e-3, 5e-4]
    batch_grid = [32, 64, 128]
    results = []
    best_idx = -1
    best_ap = -np.inf
    for i in range(n_runs):
        params = {"hidden_layer_sizes": hls_grid[rng.randint(len(hls_grid))], "alpha": alpha_grid[rng.randint(len(alpha_grid))], "learning_rate_init": lr_grid[rng.randint(len(lr_grid))], "batch_size": batch_grid[rng.randint(len(batch_grid))], "activation": "relu", "solver": "adam", "shuffle": True}
        seed = int(rng.randint(0, 10**9))
        out = train_eval_once(train_pool=train_pool, test_eval=test_eval, preprocessor=preprocessor, model_params=params, seed=seed, target=target)
        results.append(out)
        if out["avg_precision"] > best_ap:
            best_ap = out["avg_precision"]
            best_idx = i
    res_table = pd.DataFrame([{k: v for k, v in d.items() if k != "model"} for d in results]).sort_values("avg_precision", ascending=False).reset_index(drop=True)
    results_path = f"{save_dir}/mlp_fraud_results.csv"
    res_table.to_csv(results_path, index=False)
    best_run = results[best_idx]
    best_model = best_run["model"]
    model_path = f"{save_dir}/best_mlp_pipeline.joblib"
    joblib.dump(best_model, model_path)
    out = {"results_table": res_table, "results_path": results_path, "best_model": best_model, "model_path": model_path, "best_run": best_run, "train_pool": train_pool, "test_eval": test_eval, "dropped_id_like_cols": dropped_ids, "num_cols": num_cols, "bool_cols": bool_cols}
    return out

def plot_diagnostics(best_model, test_eval: pd.DataFrame, target: str, threshold: float):
    X_test = test_eval.drop(columns=[target])
    y_test = test_eval[target].astype(int).values
    proba = best_model.predict_proba(X_test)[:, 1]
    disp_pr = PrecisionRecallDisplay.from_predictions(y_test, proba)
    plt.title("Precision-Recall (PR) - Teste")
    plt.show()
    disp_roc = RocCurveDisplay.from_predictions(y_test, proba)
    plt.title("ROC - Teste")
    plt.show()
    from sklearn.metrics import confusion_matrix
    y_pred = (proba >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()
    import pandas as pd
    print("Matriz de Confusão (threshold = %.4f)" % threshold)
    print(pd.DataFrame([[tn, fp], [fn, tp]], index=["Neg (real 0)", "Pos (real 1)"], columns=["Pred 0", "Pred 1"]))
