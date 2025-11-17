import streamlit as st
import pandas as pd
import time
import requests
from services.api_service import call_api_predict_csv, start_prediction_task, get_task_status
from services.mock_service import mock_prediction

def csv_analysis(api_available):
    """Função para análise de CSV com interface do usuário."""
    st.markdown("### Upload de Arquivo CSV/Parquet")

    uploaded_file = st.file_uploader(
        "Selecione um arquivo CSV ou Parquet",
        type=["csv", "parquet"],
        help="Selecione um arquivo CSV ou Parquet (máximo 200MB)",
        label_visibility="collapsed"
    )
    if uploaded_file is None:
        st.markdown("""
        📋 **Como usar:**
        1. Clique no botão acima para fazer upload de um arquivo CSV ou Parquet
        2. Aguarde o processamento e visualize os resultados
        """)
        return

    st.write(f"📄 **Arquivo:** {uploaded_file.name}")
    st.write(f"📊 **Tamanho:** {uploaded_file.size / 1024:.1f} KB")

    try:
        # Detectar tipo de arquivo e ler adequadamente
        file_extension = uploaded_file.name.lower().split('.')[-1]
        
        if file_extension == 'parquet':
            df = pd.read_parquet(uploaded_file)
        elif file_extension == 'csv':
            df = pd.read_csv(uploaded_file)
        else:
            st.error("❌ Formato de arquivo não suportado. Use CSV ou Parquet.")
            return
            
        if df.empty:
            st.error(f"❌ Arquivo {file_extension.upper()} está vazio")
            return

        st.write(f"📈 **Registros:** {len(df)}")
        st.write(f"🏛️ **Colunas:** {len(df.columns)}")

        with st.expander("👀 Preview dos dados (primeiras 5 linhas)"):
            st.dataframe(df.head(), width="stretch")

        col1, col2 = st.columns([1, 3])
        with col1:
            analyze_button = st.button("🚀 Analisar dados", type="primary")
        with col2:
            if not api_available:
                st.info("ℹ️ API não disponível - será usada análise simulada")

        if analyze_button:
            if api_available:
                # Escolher entre processamento síncrono ou assíncrono baseado no tamanho
                file_size_mb = uploaded_file.size / (1024 * 1024)
                
                if len(df) > 10000:  # Usar processamento assíncrono para arquivos grandes
                    st.info(f"📤 Iniciando processamento assíncrono para {len(df):,} registros ({file_size_mb:.1f}MB)")
                    
                    # Iniciar tarefa
                    uploaded_file.seek(0)
                    task_id, success, error = start_prediction_task(uploaded_file)
                    
                    if success and task_id:
                        st.success(f"🚀 Tarefa iniciada: {task_id}")
                        
                        # Criar containers para o progresso
                        status_container = st.container()
                        progress_container = st.container()
                        
                        with progress_container:
                            progress_bar = st.progress(0)
                            status_text = st.empty()
                        
                        # Polling do status da tarefa
                        max_wait_time = 900  # 15 minutos máximo
                        start_time = time.time()
                        
                        while time.time() - start_time < max_wait_time:
                            task_status = get_task_status(task_id)
                            
                            if task_status:
                                progress = task_status.get('progress', 0)
                                current_step = task_status.get('current_step', 'Processando...')
                                status = task_status.get('status', 'processing')
                                
                                # Atualizar interface
                                progress_bar.progress(progress / 100)
                                status_text.text(f"📊 {progress}% - {current_step}")
                                
                                if status == 'completed':
                                    result = task_status.get('result')
                                    if result:
                                        # Converter resultado para DataFrame
                                        results_data = []
                                        for item in result['resultados']:
                                            results_data.append({
                                                'Número ART': item['numero_art'],
                                                'CREA/SP': item['creasp'],
                                                'Probabilidade Fraude': item['probabilidade_fraude'],
                                                'Classificação %': item['classificacao_percentual'],
                                                'Nível de Risco': item['nivel_risco'],
                                                'Modelo': item['modelo_utilizado']
                                            })
                                        
                                        results_df = pd.DataFrame(results_data)
                                        
                                        st.success("✅ Processamento concluído!")
                                        st.session_state.results = {
                                            "type": "csv",
                                            "data": results_df,
                                            "summary": result['resumo_riscos'],
                                            "total": result['total_registros'],
                                            "source": "api_async",
                                        }
                                        break
                                    
                                elif status == 'failed':
                                    error_msg = task_status.get('error', 'Erro desconhecido')
                                    st.error(f"❌ Processamento falhou: {error_msg}")
                                    st.warning("🔄 Usando análise simulada...")
                                    mock_results = mock_prediction(df)
                                    st.session_state.results = {
                                        "type": "csv",
                                        "data": mock_results,
                                        "summary": {},
                                        "total": len(mock_results),
                                        "source": "mock_fallback",
                                    }
                                    break
                                
                                time.sleep(2)  # Aguardar 2 segundos antes da próxima consulta
                            else:
                                st.error("❌ Erro ao consultar status da tarefa")
                                break
                        else:
                            st.error("⏱️ Timeout - processamento demorou mais que o esperado")
                    
                    else:
                        st.error(f"❌ Erro ao iniciar processamento: {error}")
                        st.warning("🔄 Usando análise simulada...")
                        mock_results = mock_prediction(df)
                        st.session_state.results = {
                            "type": "csv",
                            "data": mock_results,
                            "summary": {},
                            "total": len(mock_results),
                            "source": "mock_fallback",
                        }
                
                else:  # Processamento síncrono para arquivos pequenos
                    with st.spinner("Processando análise..."):
                        st.info(f"📤 Processamento síncrono para {len(df):,} registros")
                        uploaded_file.seek(0)
                        results_df, summary, total, success = call_api_predict_csv(uploaded_file)

                        if success and results_df is not None:
                            st.success(f"✅ Análise concluída! {total} registros processados com modelo real.")
                            st.session_state.results = {
                                "type": "csv",
                                "data": results_df,
                                "summary": summary,
                                "total": total,
                                "source": "api_sync",
                            }
                        else:
                            st.error("❌ Erro ao processar arquivo via API")
                            st.warning("🔄 Usando análise simulada...")
                            mock_results = mock_prediction(df)
                            st.session_state.results = {
                                "type": "csv",
                                "data": mock_results,
                                "summary": {},
                                "total": len(mock_results),
                                "source": "mock_fallback",
                            }
            else:
                with st.spinner("Gerando análise simulada..."):
                    st.info("🔄 Usando análise simulada...")
                    mock_results = mock_prediction(df)
                    st.session_state.results = {
                        "type": "csv",
                        "data": mock_results,
                        "summary": {},
                        "total": len(mock_results),
                        "source": "mock_no_api",
                    }
                    st.success(f"✅ Análise simulada concluída! {len(mock_results)} registros processados.")
                    st.info("ℹ️ Para usar modelo real, certifique-se que a API está rodando")

    except pd.errors.EmptyDataError:
        st.error("❌ Arquivo está vazio ou corrompido")
    except Exception as e:
        st.error(f"❌ Erro ao processar arquivo: {str(e)}")
        with st.expander("🔧 Detalhes Técnicos"):
            st.code(str(e))
