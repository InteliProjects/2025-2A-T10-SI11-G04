#!/usr/bin/env python3
"""
Teste rápido do preprocessor integrado ao pipeline XGBoost
"""

import pandas as pd
import numpy as np
from data_preprocessor import DataPreprocessor
from xgboost_pipeline import XGBoostPredictionPipeline
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)

def teste_preprocessor():
    """Testa o preprocessor com dados de exemplo."""
    
    # Criar dados de exemplo simulando estrutura de ART
    data = {
        'DT_REGISTRO_ART': ['2023-01-01', '2023-02-01', '2023-03-01'],
        'DT_BAIXA': ['2023-01-15', '2023-02-20', '2023-03-10'],
        'DT_PGTO': ['2023-01-10', '2023-02-15', '2023-03-05'],
        'DT_STATUS_ART': ['2023-01-05', '2023-02-10', '2023-03-03'],
        'TIPO_ART': ['Obra/Serviço', 'Cargo/Função', 'Múltipla Obra/Serviço'],
        'ATIVIDADES': ['Construção Civil', 'Consultoria', 'Projeto'],
        'OBRA_SERV': ['Casa residencial', 'Consultoria técnica', 'Projeto estrutural'],
        'UF_OBRA': ['SP', 'RJ', 'MG'],
        'UF_PROF': ['SP', 'SP', 'MG'],
        'CIDADE_OBRA': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte'],
        'CIDADE_PROF': ['São Paulo', 'São Paulo', 'Belo Horizonte'],
        'CONTRATANTE': ['UsuarioPF123', 'UsuarioPJ456', 'UsuarioPF789'],
        'TITULO_PRINCIPAL': ['Engenheiro Civil', 'Engenheiro Elétrico', 'Arquiteto']
    }
    
    df = pd.DataFrame(data)
    print("DataFrame original:")
    print(df.head())
    print(f"Colunas: {list(df.columns)}")
    
    # Testar preprocessor
    preprocessor = DataPreprocessor()
    df_processed = preprocessor.preprocess(df)
    
    print("\nDataFrame após processamento:")
    print(df_processed.head())
    print(f"Colunas: {list(df_processed.columns)}")
    print(f"Shape: {df_processed.shape}")
    
    # Verificar se as features esperadas existem
    expected_features = [
        "Unnamed: 0", "ATIVIDADES", "OBRA_SERV", "DIAS_REGISTRO_BAIXA", 
        "DIAS_REGISTRO_PGTO", "DIAS_REGISTRO_STATUS", "TIPO_ART_Cargo/Função", 
        "TIPO_ART_Múltipla Obra/Serviço", "TIPO_ART_Múltipla Receituário Agronômico", 
        "TIPO_ART_Obra/Serviço", "UF_OBRA_PROF_IGUAL", "CIDADE_PROF_IGUAL", "TIPO_CONTRATANTE"
    ]
    
    missing_features = [f for f in expected_features if f not in df_processed.columns]
    if missing_features:
        print(f"\n⚠️ Features faltantes: {missing_features}")
    else:
        print("\n✅ Todas as features esperadas estão presentes!")
    
    return df_processed

if __name__ == "__main__":
    teste_preprocessor()