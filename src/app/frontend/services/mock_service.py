import numpy as np
import pandas as pd

def mock_prediction(data):
    np.random.seed(42)
    predictions = []
    for i, row in data.iterrows():
        risk_score = np.random.uniform(0, 1)
        if risk_score >= 0.7:
            classification = "HIGH"
            percentage = f"{int(risk_score * 100)}%"
        elif risk_score >= 0.4:
            classification = "MEDIUM"
            percentage = f"{int(risk_score * 100)}%"
        elif risk_score >= 0.1:
            classification = "LOW"
            percentage = f"{int(risk_score * 100)}%"
        else:
            classification = "MINIMAL"
            percentage = f"{int(risk_score * 100)}%"
        predictions.append({
            "NUMERO_DA_ART": f"ART-{str(i+1).zfill(6)}",
            "CREASP": np.random.randint(100, 999),
            "CLASSIFICACAO": percentage,
            "RISCO": classification
        })
    return pd.DataFrame(predictions)
