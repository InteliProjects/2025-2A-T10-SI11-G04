#!/usr/bin/env python3
"""
Teste rápido para verificar se os erros de categorical foram corrigidos
"""

import pandas as pd
import numpy as np
from data_preprocessor import DataPreprocessor
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)

def teste_categorical_fix():
    """Testa o preprocessor com dados categóricos."""
    
    # Criar dados com categoricals para reproduzir o erro
    data = {
        'DT_REGISTRO_ART': pd.Categorical(['2023-01-01', '2023-02-01', '2023-03-01']),
        'DT_BAIXA': pd.Categorical(['2023-01-15', '2023-02-20', '2023-03-10']),
        'DT_PGTO': pd.Categorical(['2023-01-10', '2023-02-15', '2023-03-05']),
        'DT_STATUS_ART': pd.Categorical(['2023-01-05', '2023-02-10', '2023-03-03']),
        'TIPO_ART': pd.Categorical(['Obra/Serviço', 'Cargo/Função', 'Múltipla Obra/Serviço']),
        'ATIVIDADES': pd.Categorical(['Construção Civil', 'Consultoria', 'Projeto']),
        'OBRA_SERV': pd.Categorical(['Casa residencial', 'Consultoria técnica', 'Projeto estrutural']),
        'UF_OBRA': pd.Categorical(['SP', 'RJ', 'MG']),
        'UF_PROF': pd.Categorical(['SP', 'SP', 'MG']),  # Diferentes categorias
        'CIDADE_OBRA': pd.Categorical(['São Paulo', 'Rio de Janeiro', 'Belo Horizonte']),
        'CIDADE_PROF': pd.Categorical(['São Paulo', 'São Paulo', 'Belo Horizonte']),
        'CONTRATANTE': pd.Categorical(['UsuarioPF123', 'UsuarioPJ456', 'UsuarioPF789']),
        'TITULO_PRINCIPAL': pd.Categorical(['Engenheiro Civil', 'Engenheiro Elétrico', 'Arquiteto'])
    }
    
    df = pd.DataFrame(data)
    print("DataFrame com dados categóricos:")
    print(f"Tipos de dados: {df.dtypes.to_dict()}")
    
    # Testar preprocessor
    preprocessor = DataPreprocessor()
    
    try:
        df_processed = preprocessor.preprocess(df)
        print("\n✅ Pré-processamento bem-sucedido!")
        print(f"Shape final: {df_processed.shape}")
        print(f"Features: {list(df_processed.columns)}")
        
        # Verificar se não há mais dados categóricos
        categorical_cols = df_processed.select_dtypes(include=['category']).columns
        if len(categorical_cols) > 0:
            print(f"⚠️ Ainda há colunas categóricas: {list(categorical_cols)}")
        else:
            print("✅ Nenhuma coluna categórica restante")
            
        return True
        
    except Exception as e:
        print(f"❌ Erro no pré-processamento: {e}")
        return False

if __name__ == "__main__":
    teste_categorical_fix()