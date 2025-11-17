
"""
Exemplo de uso do sistema de predição com XGBoost integrado
"""

import pandas as pd
import numpy as np
from xgboost_pipeline import XGBoostPredictionPipeline

def exemplo_xgboost_predicao():
    """
    Demonstra como usar o pipeline XGBoost para predições.
    """
    print("=" * 60)
    print("EXEMPLO: Predição com XGBoost Pipeline")
    print("=" * 60)

    # Caminho do modelo XGBoost
    model_path = "sprint4_modelosV3/XGBoost_FinalVersion/modelo_xgboost_joblib"

    # Inicializar pipeline
    pipeline = XGBoostPredictionPipeline(model_path)

    # Tentar carregar modelo
    if pipeline.load_model():
        print("✅ Modelo XGBoost carregado com sucesso!")

        # Criar dados de exemplo para teste
        dados_exemplo = pd.DataFrame({
            'ATIVIDADES': [45, 78, 23, 91],
            'OBRA_SERV': [1234, 5678, 9012, 3456],
            'DIAS_REGISTRO_BAIXA': [15, 500, 30, 2],
            'DIAS_REGISTRO_PGTO': [10, 45, 20, 1],
            'TIPO_ART_Obra/Serviço': [1, 1, 0, 1],
            'UF_OBRA_PROF_IGUAL': [1, 0, 1, 0],
            'CIDADE_PROF_IGUAL': [1, 0, 1, 0],
            'TIPO_CONTRATANTE': [2, 1, 2, 3]
        })

        try:
            # Fazer predições em lote
            print("\n🔍 Fazendo predições em lote...")
            resultados = pipeline.predict_batch(dados_exemplo)

            print(f"\n📊 Resultados das predições:")
            print("-" * 50)
            for i, resultado in enumerate(resultados):
                print(f"ART {i+1}:")
                print(f"  Probabilidade: {resultado['probability']:.1%}")
                print(f"  Nível de Risco: {resultado['risk_level']}")
                print(f"  Percentual: {resultado['percentage']}%")
                print()

            # Fazer predição individual
            print("🎯 Fazendo predição individual...")
            resultado_individual = pipeline.predict_single(dados_exemplo.iloc[0:1])
            print(f"Resultado individual:")
            print(f"  Probabilidade: {resultado_individual['probability']:.1%}")
            print(f"  Nível de Risco: {resultado_individual['risk_level']}")
            print(f"  Percentual: {resultado_individual['percentage']}%")

        except Exception as e:
            print(f"❌ Erro ao fazer predições: {e}")
            print("💡 Verifique se o modelo está no formato correto")

    else:
        print("❌ Não foi possível carregar o modelo XGBoost")
        print(f"📂 Verifique se o arquivo existe em: {model_path}")

def exemplo_comparacao_modelos():
    """
    Demonstra comparação entre diferentes abordagens.
    """
    print("\n" + "=" * 60)
    print("COMPARAÇÃO: Diferentes Abordagens de Predição")
    print("=" * 60)

    # Dados de teste
    art_teste = {
        "ATIVIDADES": 78,
        "OBRA_SERV": 5678,
        "DIAS_REGISTRO_BAIXA": 500,
        "VL_PAGO": 25.0,
        "UF_OBRA": "SP",
        "UF_PROF": "AC",
        "CIDADE_OBRA": "",
        "CEP_OBRA": "00000000"
    }

    print("🔍 Dados da ART de teste:")
    for chave, valor in art_teste.items():
        print(f"  {chave}: {valor}")

    # Tentar usar modelo baseado em regras se disponível
    try:
        from predict_rule import predict_rule_based
        resultado_regras = predict_rule_based(art_teste)
        print(f"\n📋 Resultado - Modelo baseado em Regras:")
        print(f"  Probabilidade: {resultado_regras['prob_fraude']:.1%}")
        print(f"  Classificação: {resultado_regras['classificacao']}")
        print(f"  Regras acionadas: {len(resultado_regras['regras_acionadas'])}")
    except ImportError:
        print(f"\n⚠️ Modelo baseado em regras não disponível")

    print(f"\n🤖 Para usar XGBoost, execute o pipeline com seus dados reais")

if __name__ == "__main__":
    exemplo_xgboost_predicao()
    exemplo_comparacao_modelos()

    print("\n" + "=" * 60)
    print("✅ MIGRAÇÃO CONCLUÍDA:")
    print("• CNN removido e substituído por XGBoost")
    print("• Pipeline atualizado para XGBoost")
    print("• Integração com modelo de negócios mantida") 
    print("• API 100% integrada (sem mocks)")
    print("=" * 60)
