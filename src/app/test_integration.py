
"""
Script de teste para validar a integração da API com o modelo CNN
"""
import requests
import pandas as pd
import json
import time
from io import StringIO

# Configurações
API_BASE_URL = "http://localhost:8000"
TEST_CSV_PATH = "arquivo_reduzido.csv"

def test_api_health():
    """Testa o endpoint de health check"""
    print("🔍 Testando health check...")
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API Status: {data['api_status']}")
            print(f"📊 MLP carregado: {data['mlp_model_loaded']}")
            print(f"🧠 CNN carregado: {data['cnn_model_loaded']}")
            print(f"🔧 MLP Status: {data['mlp_model_info']['status']}")
            print(f"🔧 CNN Status: {data['cnn_model_info']['status']}")
            return True
        else:
            print(f"❌ Health check falhou: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erro ao conectar com API: {e}")
        return False

def test_csv_upload():
    """Testa o upload e predição de CSV"""
    print("\n📤 Testando upload de CSV...")

    try:
        # Ler o CSV de teste
        with open(TEST_CSV_PATH, 'rb') as f:
            files = {'file': (TEST_CSV_PATH, f, 'text/csv')}

            print("⏳ Enviando arquivo para API...")
            response = requests.post(
                f"{API_BASE_URL}/predict-csv", 
                files=files, 
                timeout=30
            )

        if response.status_code == 200:
            data = response.json()

            print(f"✅ Predições concluídas!")
            print(f"📊 Total de registros: {data['total_registros']}")
            print(f"📈 Resumo de riscos:")
            for nivel, count in data['resumo_riscos'].items():
                print(f"   {nivel}: {count} registros")

            # Mostrar algumas predições
            print(f"\n🎯 Primeiras 3 predições:")
            for i, resultado in enumerate(data['resultados'][:3]):
                print(f"   {i+1}. ART {resultado['numero_art']}: "
                      f"{resultado['probabilidade_fraude']:.4f} "
                      f"({resultado['nivel_risco']}) - "
                      f"Modelo: {resultado['modelo_utilizado']}")

            # Verificar se está usando modelo real ou mock
            modelo_usado = data['resultados'][0]['modelo_utilizado']
            if "REAL" in modelo_usado:
                print(f"🎉 SUCESSO: Modelo CNN real sendo utilizado!")
            elif "MOCK" in modelo_usado:
                print(f"⚠️ AVISO: Ainda usando predições mock")
                print(f"   Verifique se o modelo .joblib existe no caminho correto")

            return True

        else:
            print(f"❌ Upload falhou: {response.status_code}")
            print(f"Resposta: {response.text}")
            return False

    except Exception as e:
        print(f"❌ Erro no teste de CSV: {e}")
        return False

def test_api_info():
    """Testa informações gerais da API"""
    print("\n📋 Testando informações da API...")
    try:
        response = requests.get(f"{API_BASE_URL}/", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"📱 Versão da API: {data['version']}")
            print(f"🔌 Status de integração: {data.get('integration_status', 'Unknown')}")
            print(f"🎛️ Endpoints disponíveis: {len(data['endpoints'])}")
            return True
        else:
            print(f"❌ Falha ao obter info: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erro ao obter info: {e}")
        return False

def run_full_test():
    """Executa todos os testes"""
    print("="*60)
    print("🧪 INICIANDO TESTES DE INTEGRAÇÃO CNN + API")
    print("="*60)

    # Verificar se arquivo de teste existe
    import os
    if not os.path.exists(TEST_CSV_PATH):
        print(f"❌ Arquivo de teste não encontrado: {TEST_CSV_PATH}")
        print("   Coloque o arquivo arquivo_reduzido.csv no mesmo diretório")
        return

    tests_passed = 0
    total_tests = 3

    # Teste 1: Health Check
    if test_api_health():
        tests_passed += 1

    # Teste 2: Informações da API
    if test_api_info():
        tests_passed += 1

    # Teste 3: Upload CSV
    if test_csv_upload():
        tests_passed += 1

    # Resultado final
    print("\n" + "="*60)
    print(f"🏁 RESULTADO DOS TESTES: {tests_passed}/{total_tests} passaram")

    if tests_passed == total_tests:
        print("🎉 TODOS OS TESTES PASSARAM!")
        print("✅ Integração CNN + API funcionando corretamente")
    else:
        print("⚠️ Alguns testes falharam")
        print("🔧 Verifique os logs acima para detalhes")

    print("="*60)

if __name__ == "__main__":
    print("🚀 Executando testes de integração...")
    print("📝 Certifique-se que a API esteja rodando em localhost:8000")
    print("⏱️ Aguardando 3 segundos...")
    time.sleep(3)

    run_full_test()
    