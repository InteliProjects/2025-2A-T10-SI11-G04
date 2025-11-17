import streamlit as st
from services.api_service import check_api_health, call_api_predict_csv
from utils.formatting import format_classification
import pandas as pd
import numpy as np
import time
from datetime import datetime
from globalstyle import set_global_style
from components.header import header
from pages.csvanal import csv_analysis
from pages.inputmanual import input_manual
from pages.taskmanager import task_manager
from components.results import results_section

# Configuração da página
st.set_page_config(
    page_title="FraudBusters",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

set_global_style()
header()

# Inicializar session state
if 'results' not in st.session_state:
    st.session_state.results = None

# CORREÇÃO: Função para verificar status da API dinamicamente
@st.cache_data(ttl=10)  # Cache por 10 segundos para não sobrecarregar
def get_api_status():
    """
    Verifica o status da API e retorna informações detalhadas.

    Returns:
        tuple: (api_disponivel, status_detalhado, mensagem)
    """
    try:
        api_available, api_health = check_api_health()

        if api_available and api_health:
            xgboost_loaded = api_health.get('xgboost_model_loaded', False)
            mlp_loaded = api_health.get('mlp_model_loaded', False)

            if xgboost_loaded:
                return True, "xgboost_ok", "🚀 API conectada - Modelo XGBoost real disponível!"
            elif mlp_loaded:
                return True, "mlp_ok", "⚠️ API conectada - Apenas modelo MLP disponível"
            else:
                return True, "no_models", "⚠️ API conectada mas nenhum modelo carregado"
        else:
            return False, "api_down", "❌ API não disponível - Verifique se está rodando"

    except Exception as e:
        return False, "error", f"❌ Erro ao verificar API: {str(e)}"

# Verificar status da API
api_available, status_code, status_message = get_api_status()

# Mostrar status da API de forma consistente
if status_code == "xgboost_ok":
    st.success(status_message)
elif status_code == "mlp_ok":
    st.info(status_message)
elif status_code in ["no_models", "api_down", "error"]:
    if status_code == "no_models":
        st.warning(status_message)
    else:
        st.error(status_message)

# Adicionar informação de debug (removível em produção)
with st.expander("🔧 Debug - Status da API", expanded=False):
    st.write(f"**Status Code:** {status_code}")
    st.write(f"**API Disponível:** {api_available}")
    if st.button("🔄 Atualizar Status", help="Força atualização do status da API"):
        st.cache_data.clear()
        st.rerun()

# Tabs principais
tab1, tab2, tab3 = st.tabs(["📤 Input por CSV", "✍️ Input manual da ART", "📊 Gerenciar Tarefas"])

# TAB 1: Input por CSV
with tab1:
    try:
        csv_analysis(api_available)
    except Exception as e:
        st.error(f"❌ Erro na análise CSV: {str(e)}")
        st.markdown("**Possíveis soluções:**")
        st.markdown("- Verifique se a API está rodando (python main.py)")
        st.markdown("- Verifique se o arquivo CSV está no formato correto")
        st.markdown("- Tente recarregar a página")

# TAB 2: Input Manual
with tab2:
    try:
        input_manual()
    except Exception as e:
        st.error(f"❌ Erro no input manual: {str(e)}")

# TAB 3: Gerenciar Tarefas
with tab3:
    try:
        task_manager(api_available)
    except Exception as e:
        st.error(f"❌ Erro no gerenciador de tarefas: {str(e)}")
        st.markdown("**Possíveis soluções:**")
        st.markdown("- Verifique se a API está rodando")
        st.markdown("- Verifique a conexão de rede")

# Seção de Resultados com tratamento de erro
if st.session_state.results is not None:
    try:
        results_section()
    except Exception as e:
        st.error(f"❌ Erro ao exibir resultados: {str(e)}")
        if st.button("🗑️ Limpar Resultados"):
            st.session_state.results = None
            st.rerun()
