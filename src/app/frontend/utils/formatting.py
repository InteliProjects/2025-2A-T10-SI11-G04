def format_classification(classification):
    if classification == "HIGH":
        return "ALTO"
    elif classification == "MEDIUM":
        return "MÉDIO"
    elif classification == "LOW":
        return "BAIXO"
    else:
        return "MÍNIMO"