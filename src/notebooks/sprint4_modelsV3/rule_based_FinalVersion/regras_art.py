
import pandas as pd
import numpy as np
import re
from datetime import timedelta
import unicodedata

# ------------- Helpers -------------
def _norm(s: str) -> str:
    if pd.isna(s):
        return ""
    if not isinstance(s, str):
        s = str(s)
    # remove accents
    s = unicodedata.normalize("NFKD", s).encode("ASCII", "ignore").decode("ASCII")
    s = s.lower().strip()
    # collapse spaces
    s = re.sub(r"\s+", " ", s)
    return s

def _is_filled(value) -> bool:
    """Return True when the value looks filled (not null/placeholder)."""
    if pd.isna(value):
        return False
    s = _norm(value)
    if s in {"", "na", "n/a", "sn", "s/n", "desconhecido", "xxx", "null", "none"}:
        return False
    return True

def _parse_date(s):
    return pd.to_datetime(s, errors="coerce")

def _safe_str(x):
    return "" if pd.isna(x) else str(x)

# ------------- Rule 4.1: ART nula por inexatidão/erro de preenchimento -------------
def regra_art_nula_erro_preenchimento(df_novas: pd.DataFrame) -> pd.Series:
    """
    Returns a boolean Series (True = COMPLIANT, False = NON-COMPLIANT).
    Partial implementation focusing on:
    - Required fields not empty/placeholder
    - UF with 2 letters
    - CEP with >= 8 digits
    - DT_STATUS_ART not before DT_REGISTRO_ART (when both exist)
    """
    df = df_novas.copy()
    required_cols = [
        "NR_ART","CREASP","TITULO_PRINCIPAL","DT_REGISTRO_ART","TIPO_ART",
        "ATIVIDADES","OBRA_SERV","CONTRATANTE",
        "CIDADE_OBRA","UF_OBRA","CEP_OBRA"
    ]
    ok_required = pd.Series(True, index=df.index)
    for c in required_cols:
        if c not in df.columns:
            # if a required column is missing entirely, mark all as non-compliant
            ok_required &= False
        else:
            ok_required &= df[c].apply(_is_filled)
    
    # UF two letters
    uf_ok = df.get("UF_OBRA").apply(lambda x: bool(re.fullmatch(r"[A-Za-z]{2}", _safe_str(x))) )
    # CEP digits length >= 8 (allows 00000000 etc.)
    cep_ok = df.get("CEP_OBRA").apply(lambda x: bool(re.search(r"\d{8,}", _safe_str(x))) )
    # Dates logic
    dreg = _parse_date(df.get("DT_REGISTRO_ART"))
    dsta = _parse_date(df.get("DT_STATUS_ART"))
    dates_ok = pd.Series(True, index=df.index)
    comp = dreg.notna() & dsta.notna()
    dates_ok[comp] = (dsta[comp] >= dreg[comp])
    
    return ok_required & uf_ok & cep_ok & dates_ok

# ------------- Rule 4.2: ART duplicada -------------
def regra_art_duplicada(df_hist: pd.DataFrame, df_novas: pd.DataFrame, date_tol_days: int = 0) -> pd.Series:
    """
    Detects duplicates across historical + new ARTs.
    Keys (exact match, except date tolerance if >0 days):
      CREASP, CONTRATANTE, ENDERECO_OBRA, CIDADE_OBRA, UF_OBRA, ATIVIDADES, TIPO_ART, DT_REGISTRO_ART(date)
    Returns True = COMPLIANT (not duplicated), False = NON-COMPLIANT (duplicated).
    """
    keys = ["CREASP","CONTRATANTE","ENDERECO_OBRA","CIDADE_OBRA","UF_OBRA","ATIVIDADES","TIPO_ART"]
    for k in keys + ["DT_REGISTRO_ART","NR_ART"]:
        if k not in df_hist.columns:
            df_hist[k] = np.nan
        if k not in df_novas.columns:
            df_novas[k] = np.nan
    
    hist = df_hist.copy()
    novas = df_novas.copy()
    hist["DT_REGISTRO_ART"] = _parse_date(hist["DT_REGISTRO_ART"]).dt.date
    novas["DT_REGISTRO_ART"] = _parse_date(novas["DT_REGISTRO_ART"]).dt.date
    
    # Create a set of tuples for quick membership
    if date_tol_days == 0:
        hist_set = set(tuple(_safe_str(row[k]) for k in keys) + (row["DT_REGISTRO_ART"],) for _, row in hist.iterrows())
        def check_row(row):
            tpl = tuple(_safe_str(row[k]) for k in keys) + (row["DT_REGISTRO_ART"],)
            return tpl not in hist_set
    else:
        # With tolerance, build dictionary keyed by non-date keys -> set of dates
        from collections import defaultdict
        buckets = defaultdict(set)
        for _, r in hist.iterrows():
            buckets[tuple(_safe_str(r[k]) for k in keys)].add(r["DT_REGISTRO_ART"])
        def check_row(row):
            key = tuple(_safe_str(row[k]) for k in keys)
            d = row["DT_REGISTRO_ART"]
            if key not in buckets or pd.isna(d):
                return True
            for hd in buckets[key]:
                if abs(pd.Timestamp(d) - pd.Timestamp(hd)).days <= date_tol_days:
                    return False
            return True
    
    compliant = novas.apply(check_row, axis=1)
    # Also detect duplicates inside df_novas itself (same new file submitted twice)
    dup_keys = keys + ["DT_REGISTRO_ART"]
    dup_mask = novas.duplicated(subset=dup_keys, keep=False)
    compliant &= ~dup_mask
    return compliant

# ------------- Rule 1.5: Empréstimo de Nome / volumetria atípica -------------
def regra_emprestimo_de_nome(df_hist: pd.DataFrame, df_novas: pd.DataFrame,
                             janela_dias: int = 3, max_arts_na_janela: int = 5, min_cidades_distintas: int = 2) -> pd.Series:
    """
    Heuristic: For each new ART, if the same professional (CREASP) has more than
    `max_arts_na_janela` ARTs within +/- `janela_dias` days (hist+novas) and those ARTs span
    at least `min_cidades_distintas` different CIDADE_OBRA -> NON-COMPLIANT (suspect "gavetada").
    Returns True = COMPLIANT, False = NON-COMPLIANT.
    """
    df_all = pd.concat([df_hist.copy(), df_novas.copy()], ignore_index=True)
    df_all["DT_REGISTRO_ART"] = _parse_date(df_all.get("DT_REGISTRO_ART"))
    df_all["CIDADE_OBRA_norm"] = df_all.get("CIDADE_OBRA").apply(_norm)
    
    novas = df_novas.copy()
    novas["DT_REGISTRO_ART"] = _parse_date(novas.get("DT_REGISTRO_ART"))
    
    # Pre-index by professional for speed
    by_prof = {prof: grp.sort_values("DT_REGISTRO_ART") for prof, grp in df_all.groupby("CREASP", dropna=False)}
    
    results = []
    for idx, row in novas.iterrows():
        prof = row.get("CREASP")
        d = row.get("DT_REGISTRO_ART")
        if pd.isna(prof) or pd.isna(d) or prof not in by_prof:
            results.append(True)  # can't evaluate -> treat as compliant
            continue
        grp = by_prof[prof]
        mask = (grp["DT_REGISTRO_ART"] >= d - pd.Timedelta(days=janela_dias)) & (grp["DT_REGISTRO_ART"] <= d + pd.Timedelta(days=janela_dias))
        sub = grp.loc[mask]
        count = len(sub)
        cidades = sub["CIDADE_OBRA_norm"].dropna().unique()
        results.append( not (count > max_arts_na_janela and len(cidades) >= min_cidades_distintas) )
    return pd.Series(results, index=novas.index)

# ------------- Rule 1.6: Empresa atuando como intermediária/executora sem registro (padrão recorrente) -------------
def regra_empresa_intermediaria_sem_registro(df_hist: pd.DataFrame, df_novas: pd.DataFrame,
                                             min_arts: int = 5, min_enderecos: int = 3, min_profissionais: int = 3) -> pd.Series:
    """
    Heuristic: For PJ contratantes (strings starting with 'UsuarioPJ'), when NR_EMP is missing on the ART
    and across hist+novas the same CONTRATANTE appears in >= min_arts ARTs, with >= min_enderecos distinct 
    ENDERECO_OBRA (or CIDADE_OBRA as fallback) and >= min_profissionais distinct CREASP -> NON-COMPLIANT.
    Returns True = COMPLIANT, False = NON-COMPLIANT.
    """
    df_all = pd.concat([df_hist.copy(), df_novas.copy()], ignore_index=True)
    df_all["is_PJ"] = df_all.get("CONTRATANTE").astype(str).str.startswith("UsuarioPJ")
    df_all["END_KEY"] = df_all.get("ENDERECO_OBRA").fillna("") + " | " + df_all.get("CIDADE_OBRA").fillna("")
    
    agg = df_all.groupby("CONTRATANTE").agg(
        total_arts=("NR_ART","count"),
        enderecos=("END_KEY", lambda s: s.dropna().nunique()),
        profissionais=("CREASP", lambda s: s.dropna().nunique()),
        any_pj=("is_PJ","max")
    )
    
    novas = df_novas.copy()
    def is_compliant(row):
        contr = row.get("CONTRATANTE")
        nr_emp = row.get("NR_EMP")
        if pd.isna(contr) or contr not in agg.index:
            return True
        stats = agg.loc[contr]
        # Only consider PJ and ARTs sem NR_EMP
        if not stats["any_pj"]:
            return True
        nr_emp_filled = _is_filled(nr_emp)
        if nr_emp_filled:
            return True
        if (stats["total_arts"] >= min_arts) and (stats["enderecos"] >= min_enderecos) and (stats["profissionais"] >= min_profissionais):
            return False
        return True
    
    return novas.apply(is_compliant, axis=1)

# ------------- Rule 1.8: Contratante/Executor sem registro (instância pontual) -------------
def regra_contratante_sem_registro_pontual(df_hist: pd.DataFrame, df_novas: pd.DataFrame,
                                           max_hist_count: int = 0) -> pd.Series:
    """
    For PJ contratantes (UsuarioPJ...) with missing NR_EMP in the ART,
    if the same CONTRATANTE has <= max_hist_count occurrences in history -> NON-COMPLIANT (new/unregistered instance).
    Returns True = COMPLIANT, False = NON-COMPLIANT.
    """
    hist_counts = df_hist.groupby("CONTRATANTE")["NR_ART"].count()
    novas = df_novas.copy()
    def is_compliant(row):
        contr = row.get("CONTRATANTE")
        nr_emp = row.get("NR_EMP")
        if isinstance(contr, str) and contr.startswith("UsuarioPJ") and not _is_filled(nr_emp):
            count_hist = hist_counts.get(contr, 0)
            return not (count_hist <= max_hist_count)
        return True
    return novas.apply(is_compliant, axis=1)

# ------------- Rule 2.1: Atividade fora das atribuições do título -------------
def regra_atividade_fora_atribuicoes_titulo(df_novas: pd.DataFrame) -> pd.Series:
    """
    Very light heuristic mapping of TITULO_PRINCIPAL -> expected keywords in ATIVIDADES/OBRA_SERV.
    If we can infer an 'area' from TITULO and we find no matching keywords in the activity text -> NON-COMPLIANT.
    Returns True = COMPLIANT, False = NON-COMPLIANT.
    """
    area_map = {
        "civil": ["obra","edific","constr","estrut","paviment","alvenar","funda"],
        "eletric": ["eletric","elétr","cabeament","subestacao","instalacao eletr","painel","quadros"],
        "mecan": ["mecan","hvac","climatiz","ventil","caldeir","tubulacao"],
        "agronom": ["agro","lavour","praga","agric","irrig","solo"],
        "ambient": ["ambient","licenc","eia","rima","residu","efluent"],
        "quim": ["quim","reator","processo quim"],
        "geolog": ["geolog","sondag","geotec","minera"],
        "sanit": ["sanit","hidraul","esgoto","drenag"],
        "comput": ["software","sistema","dados","rede","ti","informatic"],
    }
    def infer_area(title: str):
        t = _norm(title)
        for area in area_map.keys():
            if area in t:
                return area
        return None
    
    novas = df_novas.copy()
    text = (novas.get("ATIVIDADES").fillna("") + " " + novas.get("OBRA_SERV").fillna("")).apply(_norm)
    areas = novas.get("TITULO_PRINCIPAL").apply(infer_area)
    
    def compliant(i):
        area = areas.iloc[i]
        if area is None:
            return True  # unknown title -> do not penalize
        kws = area_map[area]
        return any(kw in text.iloc[i] for kw in kws)
    
    return pd.Series([compliant(i) for i in range(len(novas))], index=novas.index)

# ------------- Aggregator -------------
def avaliar_arts(df_hist: pd.DataFrame, df_novas: pd.DataFrame, params: dict = None) -> pd.DataFrame:
    """
    Parameters (optional override in `params`):
        emprestimo: {janela_dias:int, max_arts_na_janela:int, min_cidades_distintas:int}
        duplicada: {date_tol_days:int}
        empresa_intermediaria: {min_arts:int, min_enderecos:int, min_profissionais:int}
        contratante_pontual: {max_hist_count:int}
    Returns:
        DataFrame with NR_ART and boolean flags per rule (True = cumpre, False = NAO cumpre)
        plus a convenience 'regras_nao_cumpridas' column listing failed rules.
    """
    params = params or {}
    emprest = params.get("emprestimo", {})
    dup = params.get("duplicada", {})
    inter = params.get("empresa_intermediaria", {})
    pont = params.get("contratante_pontual", {})
    
    out = pd.DataFrame(index=df_novas.index)
    out["NR_ART"] = df_novas.get("NR_ART")
    
    out["cumpre_regra_4_1_art_nula_erro_preench"] = regra_art_nula_erro_preenchimento(df_novas)
    out["cumpre_regra_4_2_art_duplicada"] = regra_art_duplicada(df_hist, df_novas, **dup)
    out["cumpre_regra_1_5_emprestimo_de_nome"] = regra_emprestimo_de_nome(df_hist, df_novas, **emprest)
    out["cumpre_regra_1_6_empresa_intermediaria_sem_registro"] = regra_empresa_intermediaria_sem_registro(df_hist, df_novas, **inter)
    out["cumpre_regra_1_8_contratante_sem_registro_pontual"] = regra_contratante_sem_registro_pontual(df_hist, df_novas, **pont)
    out["cumpre_regra_2_1_atividade_fora_atribuicoes_titulo"] = regra_atividade_fora_atribuicoes_titulo(df_novas)
    
    # Build convenience list of failed rules
    rule_cols = [c for c in out.columns if c.startswith("cumpre_regra_")]
    def failed_rules(row):
        fails = [col for col in rule_cols if not bool(row[col])]
        return fails
    
    out["regras_nao_cumpridas"] = out.apply(failed_rules, axis=1)
    return out
