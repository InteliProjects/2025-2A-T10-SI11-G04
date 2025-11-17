
import requests
import pandas as pd

API_BASE_URL = "http://localhost:8000"

def check_api_health():
    """
    Verifica o status de saúde da API.

    Returns:
        tuple: (disponível, dados_de_saúde)
    """
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=10)
        if response.status_code == 200:
            data = response.json()
            return True, data
        return False, None
    except:
        return False, None

def start_prediction_task(uploaded_file):
    """
    Inicia uma tarefa de predição assíncrona.

    Args:
        uploaded_file: Arquivo CSV ou Parquet enviado pelo usuário

    Returns:
        tuple: (task_id, sucesso, error_message)
    """
    try:
        uploaded_file.seek(0)
        
        # Detectar tipo de arquivo
        file_extension = uploaded_file.name.lower().split('.')[-1]
        content_type = 'text/csv' if file_extension == 'csv' else 'application/octet-stream'
        
        files = {
            'file': (uploaded_file.name, uploaded_file, content_type)
        }

        print(f"🚀 Iniciando tarefa de predição para {uploaded_file.name}")
        
        response = requests.post(
            f"{API_BASE_URL}/predict-csv-start",
            files=files,
            timeout=30  # Timeout curto apenas para iniciar a tarefa
        )

        if response.status_code == 200:
            data = response.json()
            task_id = data.get('task_id')
            message = data.get('message', '')
            print(f"✅ Tarefa iniciada: {task_id} - {message}")
            return task_id, True, None
        else:
            error_msg = f"Erro HTTP {response.status_code}: {response.text}"
            print(f"❌ Erro ao iniciar tarefa: {error_msg}")
            return None, False, error_msg

    except Exception as e:
        error_msg = f"Erro na requisição: {str(e)}"
        print(f"❌ Erro na requisição: {error_msg}")
        return None, False, error_msg

def get_task_status(task_id):
    """
    Consulta o status de uma tarefa.

    Args:
        task_id: ID da tarefa

    Returns:
        dict: Status da tarefa ou None se erro
    """
    try:
        response = requests.get(
            f"{API_BASE_URL}/task-status/{task_id}",
            timeout=10
        )

        if response.status_code == 200:
            return response.json()
        else:
            print(f"❌ Erro ao consultar status: HTTP {response.status_code}")
            return None

    except Exception as e:
        print(f"❌ Erro na consulta de status: {str(e)}")
        return None

def get_all_tasks():
    """
    Busca todas as tarefas.

    Returns:
        dict: Informações de todas as tarefas ou None se erro
    """
    try:
        response = requests.get(f"{API_BASE_URL}/tasks", timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"❌ Erro ao buscar todas as tarefas: {e}")
        return None

def get_tasks_summary():
    """
    Busca resumo das tarefas.

    Returns:
        dict: Resumo das tarefas ou None se erro
    """
    try:
        response = requests.get(f"{API_BASE_URL}/tasks/summary", timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"❌ Erro ao buscar resumo das tarefas: {e}")
        return None

def call_api_predict_csv(uploaded_file):
    """
    Chama a API para fazer predições em um arquivo CSV ou Parquet (modo síncrono para arquivos pequenos).

    Args:
        uploaded_file: Arquivo CSV ou Parquet enviado pelo usuário

    Returns:
        tuple: (dataframe_resultados, resumo_riscos, total_registros, sucesso)
    """
    try:
        uploaded_file.seek(0)
        
        # Detectar tipo de arquivo
        file_extension = uploaded_file.name.lower().split('.')[-1]
        content_type = 'text/csv' if file_extension == 'csv' else 'application/octet-stream'
        
        # Calcular timeout dinâmico baseado no tamanho do arquivo
        file_size_mb = uploaded_file.size / (1024 * 1024)  # Converter para MB
        
        # Timeout baseado no tamanho: 60s base + 30s por MB (mínimo 2min, máximo 15min)
        dynamic_timeout = max(120, min(900, 60 + int(file_size_mb * 30)))
        
        files = {
            'file': (uploaded_file.name, uploaded_file, content_type)
        }

        print(f"📊 Arquivo: {file_size_mb:.1f}MB - Timeout: {dynamic_timeout}s")
        
        response = requests.post(
            f"{API_BASE_URL}/predict-csv",
            files=files,
            timeout=dynamic_timeout
        )

        if response.status_code == 200:
            try:
                api_data = response.json()
                results = []

                for resultado in api_data['resultados']:
                    results.append({
                        "NUMERO_DA_ART": resultado['numero_art'],
                        "CREASP": resultado['creasp'],
                        "CLASSIFICACAO": resultado['classificacao_percentual'],
                        "RISCO": resultado['nivel_risco']
                    })

                return pd.DataFrame(results), api_data.get('resumo_riscos', {}), api_data['total_registros'], True
            except KeyError as e:
                print(f"❌ Erro na estrutura da resposta da API: {e}")
                print(f"Resposta recebida: {api_data.keys() if 'api_data' in locals() else 'Erro no JSON'}")
                return None, {}, 0, False
            except Exception as e:
                print(f"❌ Erro ao processar resposta da API: {e}")
                return None, {}, 0, False
        else:
            print(f"❌ API retornou status {response.status_code}: {response.text[:200]}")
            return None, {}, 0, False

    except requests.exceptions.Timeout:
        print(f"❌ Timeout na requisição à API após {dynamic_timeout}s")
        print("💡 Arquivo muito grande. Considere dividir em partes menores ou aguardar mais tempo.")
        return None, {}, 0, False
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro na requisição à API: {e}")
        return None, {}, 0, False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return None, {}, 0, False
