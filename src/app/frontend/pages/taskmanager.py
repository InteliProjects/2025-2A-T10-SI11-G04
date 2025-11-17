import streamlit as st
import pandas as pd
import time
import requests
from datetime import datetime
from services.api_service import get_task_status
import json

def task_manager(api_available):
    """Página para gerenciar e acompanhar tarefas."""
    st.markdown("### 📊 Gerenciador de Tarefas")
    
    if not api_available:
        st.error("❌ API não disponível - não é possível acompanhar tarefas")
        return
    
    # URLs da API
    API_BASE_URL = "http://localhost:8000"
    
    # Função para buscar todas as tarefas
    def get_all_tasks():
        try:
            response = requests.get(f"{API_BASE_URL}/tasks/summary", timeout=10)
            if response.status_code == 200:
                return response.json()
            return None
        except:
            return None
    
    # Função para buscar detalhes de todas as tarefas
    def get_tasks_details():
        try:
            response = requests.get(f"{API_BASE_URL}/tasks", timeout=10)
            if response.status_code == 200:
                return response.json()
            return None
        except:
            return None
    
    # Função para cancelar tarefa
    def cancel_task(task_id):
        try:
            response = requests.delete(f"{API_BASE_URL}/task/{task_id}", timeout=10)
            return response.status_code == 200, response.text
        except Exception as e:
            return False, str(e)
    
    # Função para limpar tarefas concluídas
    def cleanup_completed():
        try:
            response = requests.delete(f"{API_BASE_URL}/tasks/cleanup", timeout=10)
            if response.status_code == 200:
                return True, response.json()
            return False, response.text
        except Exception as e:
            return False, str(e)
    
    # Header com botões de ação
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        auto_refresh = st.checkbox("🔄 Atualização automática (5s)", value=False)
    
    with col2:
        if st.button("🧹 Limpar Concluídas"):
            success, result = cleanup_completed()
            if success:
                st.success(f"✅ {result['message']}")
                st.rerun()
            else:
                st.error(f"❌ Erro: {result}")
    
    with col3:
        if st.button("♻️ Atualizar"):
            st.rerun()
    
    # Buscar dados das tarefas
    summary = get_all_tasks()
    tasks_details = get_tasks_details()
    
    if not summary:
        st.error("❌ Não foi possível conectar à API")
        return
    
    # Estatísticas gerais
    st.markdown("#### 📈 Resumo Geral")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("📊 Total", summary.get('total', 0))
    
    with col2:
        active_count = summary.get('by_status', {}).get('processing', 0) + \
                      summary.get('by_status', {}).get('started', 0)
        st.metric("🔄 Ativas", active_count)
    
    with col3:
        st.metric("✅ Concluídas", summary.get('by_status', {}).get('completed', 0))
    
    with col4:
        st.metric("❌ Falharam", summary.get('by_status', {}).get('failed', 0))
    
    with col5:
        st.metric("🕐 Última Atualização", datetime.now().strftime("%H:%M:%S"))
    
    # Separar em abas
    tab1, tab2, tab3 = st.tabs(["🔄 Tarefas Ativas", "✅ Concluídas", "📋 Todas as Tarefas"])
    
    # Aba 1: Tarefas Ativas
    with tab1:
        active_tasks = summary.get('active_tasks', [])
        
        if not active_tasks:
            st.info("📭 Nenhuma tarefa ativa no momento")
        else:
            st.markdown(f"**🔄 {len(active_tasks)} tarefa(s) em execução:**")
            
            for task in active_tasks:
                task_id = task['id']
                task_short = task_id[:12] + "..."
                progress = task['progress']
                current_step = task['current_step']
                
                # Container para cada tarefa ativa
                with st.container():
                    col1, col2, col3 = st.columns([3, 1, 1])
                    
                    with col1:
                        st.markdown(f"**🔸 {task_short}**")
                        st.progress(progress / 100, text=f"{progress}% - {current_step}")
                        
                        # Mostrar detalhes expandíveis
                        with st.expander("Ver detalhes"):
                            st.code(f"ID completo: {task_id}")
                            st.write(f"**Status:** {task.get('status', 'Desconhecido')}")
                            st.write(f"**Progresso:** {progress}%")
                            st.write(f"**Passo atual:** {current_step}")
                    
                    with col2:
                        if st.button("👁️ Detalhes", key=f"detail_{task_id}"):
                            # Buscar detalhes da tarefa
                            task_detail = get_task_status(task_id)
                            if task_detail:
                                st.session_state[f"task_detail_{task_id}"] = task_detail
                                st.rerun()
                    
                    with col3:
                        if st.button("🛑 Cancelar", key=f"cancel_{task_id}", type="secondary"):
                            success, message = cancel_task(task_id)
                            if success:
                                st.success("✅ Tarefa cancelada")
                                st.rerun()
                            else:
                                st.error(f"❌ Erro: {message}")
                    
                    # Mostrar detalhes se solicitado
                    if f"task_detail_{task_id}" in st.session_state:
                        detail = st.session_state[f"task_detail_{task_id}"]
                        st.json(detail)
                    
                    st.divider()
    
    # Aba 2: Tarefas Concluídas
    with tab2:
        completed_tasks = summary.get('recent_completed', [])
        
        if not completed_tasks:
            st.info("📭 Nenhuma tarefa concluída")
        else:
            st.markdown(f"**✅ {len(completed_tasks)} tarefa(s) concluída(s) recentemente:**")
            
            for task in completed_tasks:
                task_id = task['id']
                task_short = task_id[:12] + "..."
                completed_time = datetime.fromtimestamp(task['completed_at']).strftime('%d/%m/%Y %H:%M:%S')
                
                # Container para cada tarefa concluída
                with st.container():
                    col1, col2, col3 = st.columns([3, 1, 1])
                    
                    with col1:
                        st.markdown(f"**🔸 {task_short}**")
                        st.write(f"⏰ Concluída em: {completed_time}")
                        
                        with st.expander("Ver detalhes"):
                            st.code(f"ID completo: {task_id}")
                    
                    with col2:
                        if st.button("👁️ Ver Resultado", key=f"result_{task_id}"):
                            # Buscar resultados da tarefa
                            task_detail = get_task_status(task_id)
                            if task_detail and task_detail.get('result'):
                                st.session_state[f"task_result_{task_id}"] = task_detail['result']
                                st.rerun()
                    
                    with col3:
                        if st.button("💾 Baixar", key=f"download_{task_id}"):
                            # Preparar dados para download
                            task_detail = get_task_status(task_id)
                            if task_detail and task_detail.get('result'):
                                result = task_detail['result']
                                
                                if 'resultados' in result:
                                    # Converter para DataFrame
                                    results_data = []
                                    for item in result['resultados']:
                                        results_data.append({
                                            'Número ART': item.get('numero_art', ''),
                                            'CREA/SP': item.get('creasp', ''),
                                            'Probabilidade Fraude': item.get('probabilidade_fraude', 0),
                                            'Classificação %': item.get('classificacao_percentual', ''),
                                            'Nível de Risco': item.get('nivel_risco', ''),
                                            'Modelo': item.get('modelo_utilizado', '')
                                        })
                                    
                                    df_result = pd.DataFrame(results_data)
                                    csv_data = df_result.to_csv(index=False)
                                    
                                    st.download_button(
                                        label="⬇️ Baixar CSV",
                                        data=csv_data,
                                        file_name=f"resultados_{task_short}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                                        mime="text/csv",
                                        key=f"download_btn_{task_id}"
                                    )
                    
                    # Mostrar resultados se solicitado
                    if f"task_result_{task_id}" in st.session_state:
                        result = st.session_state[f"task_result_{task_id}"]
                        
                        st.markdown("**📊 Resultados:**")
                        
                        # Métricas do resultado
                        col_a, col_b, col_c, col_d = st.columns(4)
                        
                        with col_a:
                            st.metric("📝 Total", result.get('total_registros', 0))
                        
                        resumo = result.get('resumo_riscos', {})
                        with col_b:
                            st.metric("🔴 Alto Risco", resumo.get('HIGH', 0))
                        with col_c:
                            st.metric("🟡 Médio Risco", resumo.get('MEDIUM', 0))
                        with col_d:
                            st.metric("🟢 Baixo Risco", resumo.get('LOW', 0))
                        
                        # Gráfico de distribuição de riscos
                        if resumo:
                            risk_df = pd.DataFrame([
                                {'Nível': 'Alto', 'Quantidade': resumo.get('HIGH', 0)},
                                {'Nível': 'Médio', 'Quantidade': resumo.get('MEDIUM', 0)},
                                {'Nível': 'Baixo', 'Quantidade': resumo.get('LOW', 0)},
                                {'Nível': 'Mínimo', 'Quantidade': resumo.get('MINIMAL', 0)}
                            ])
                            
                            st.bar_chart(risk_df.set_index('Nível'))
                    
                    st.divider()
    
    # Aba 3: Todas as Tarefas
    with tab3:
        if tasks_details and tasks_details.get('tasks'):
            all_tasks = tasks_details['tasks']
            
            st.markdown(f"**📋 Todas as {len(all_tasks)} tarefa(s):**")
            
            # Criar DataFrame para exibição
            task_list = []
            for task_id, task_info in all_tasks.items():
                task_list.append({
                    'ID (parcial)': task_id[:12] + "...",
                    'ID Completo': task_id,
                    'Status': task_info.get('status', 'Desconhecido'),
                    'Progresso': f"{task_info.get('progress', 0)}%",
                    'Passo Atual': task_info.get('current_step', 'N/A'),
                    'Início': datetime.fromtimestamp(task_info.get('start_time', 0)).strftime('%d/%m %H:%M') if task_info.get('start_time') else 'N/A'
                })
            
            if task_list:
                df_tasks = pd.DataFrame(task_list)
                
                # Filtros
                col_f1, col_f2 = st.columns(2)
                
                with col_f1:
                    status_filter = st.selectbox(
                        "Filtrar por Status:",
                        ["Todos"] + list(df_tasks['Status'].unique())
                    )
                
                with col_f2:
                    search_term = st.text_input("Buscar por ID:", placeholder="Digite parte do ID...")
                
                # Aplicar filtros
                filtered_df = df_tasks.copy()
                
                if status_filter != "Todos":
                    filtered_df = filtered_df[filtered_df['Status'] == status_filter]
                
                if search_term:
                    filtered_df = filtered_df[
                        filtered_df['ID Completo'].str.contains(search_term, case=False)
                    ]
                
                # Exibir tabela
                st.dataframe(
                    filtered_df.drop('ID Completo', axis=1),  # Não mostrar ID completo na tabela
                    use_container_width=True,
                    hide_index=True
                )
                
                # Seleção de tarefa para ações
                if len(filtered_df) > 0:
                    selected_row = st.selectbox(
                        "Selecionar tarefa para ações:",
                        range(len(filtered_df)),
                        format_func=lambda x: f"{filtered_df.iloc[x]['ID (parcial)']} - {filtered_df.iloc[x]['Status']}"
                    )
                    
                    if selected_row is not None:
                        selected_task_id = filtered_df.iloc[selected_row]['ID Completo']
                        
                        col_a1, col_a2, col_a3 = st.columns(3)
                        
                        with col_a1:
                            if st.button("👁️ Ver Detalhes", key="detail_all"):
                                task_detail = get_task_status(selected_task_id)
                                if task_detail:
                                    st.json(task_detail)
                        
                        with col_a2:
                            if st.button("🛑 Cancelar", key="cancel_all") and filtered_df.iloc[selected_row]['Status'] in ['started', 'processing']:
                                success, message = cancel_task(selected_task_id)
                                if success:
                                    st.success("✅ Tarefa cancelada")
                                    st.rerun()
                                else:
                                    st.error(f"❌ Erro: {message}")
                        
                        with col_a3:
                            if st.button("💾 Baixar Resultado", key="download_all") and filtered_df.iloc[selected_row]['Status'] == 'completed':
                                task_detail = get_task_status(selected_task_id)
                                if task_detail and task_detail.get('result'):
                                    result = task_detail['result']
                                    if 'resultados' in result:
                                        results_data = []
                                        for item in result['resultados']:
                                            results_data.append({
                                                'Número ART': item.get('numero_art', ''),
                                                'CREA/SP': item.get('creasp', ''),
                                                'Probabilidade Fraude': item.get('probabilidade_fraude', 0),
                                                'Classificação %': item.get('classificacao_percentual', ''),
                                                'Nível de Risco': item.get('nivel_risco', ''),
                                                'Modelo': item.get('modelo_utilizado', '')
                                            })
                                        
                                        df_download = pd.DataFrame(results_data)
                                        csv_data = df_download.to_csv(index=False)
                                        
                                        st.download_button(
                                            label="⬇️ Baixar CSV",
                                            data=csv_data,
                                            file_name=f"resultados_{selected_task_id[:8]}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                                            mime="text/csv"
                                        )
        else:
            st.info("📭 Nenhuma tarefa encontrada")
    
    # Auto-refresh
    if auto_refresh:
        time.sleep(5)
        st.rerun()