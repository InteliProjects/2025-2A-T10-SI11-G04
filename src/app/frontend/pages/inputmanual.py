import streamlit as st
from datetime import date, datetime
from services.predict_rule import predict_rule_based, format_rule_explanation
import pandas as pd
import time

# ---------------------------
# Helpers e validações
# ---------------------------

def _init_state():
    """Inicializa o estado da sessão com valores padrão otimizados, apenas uma vez."""
    if "art_initialized" not in st.session_state:
        st.session_state.art_step = 1
        st.session_state.art_data = {}
        default_values = {
            "DT_BAIXA": None,
            "DT_REGISTRO_ART": None,
            "DT_STATUS_ART": None,
            "TIPO_ART_Cargo/Função": "",
            "CIDADE_PROF": "",
            "CIDADE_OBRA": "",
            "OBRA_SERV": "",
            "TIPO_CONTRATANTE": "",
            "ATIVIDADES": "",
            "UF_OBRA": "",
            "UF_PROF": "",
            "TIPO_ART_Obra/Serviço": "",
            "OBSERVACAO_ART": "",
            "FORMACAO_PROF": "",
            "CEP_OBRA": "",
            "ENDERECO_OBRA": "",
            "VL_PAGO": None,
            "MOTIVO_BAIXA": ""
        }
        for key, default in default_values.items():
            st.session_state.art_data.setdefault(key, default)
        st.session_state.art_initialized = True

def _sync_form_data():
    """Sincroniza os dados do formulário com o session_state sem rerun."""
    if "art_data" not in st.session_state:
        return
        
    data = st.session_state.art_data
    
    # Sincroniza dados dos widgets com session_state
    widget_mapping = {
        "dt_registro_art": "DT_REGISTRO_ART",
        "dt_baixa_art": "DT_BAIXA", 
        "dt_status_art": "DT_STATUS_ART",
        "tipo_art_cargo": "TIPO_ART_Cargo/Função",
        "formacao_prof": "FORMACAO_PROF",
        "cidade_prof": "CIDADE_PROF",
        "uf_prof": "UF_PROF",
        "cidade_obra": "CIDADE_OBRA",
        "uf_obra": "UF_OBRA",
        "obra_serv": "OBRA_SERV",
        "tipo_contratante": "TIPO_CONTRATANTE",
        "observacao_art": "OBSERVACAO_ART",
        "atividades": "ATIVIDADES",
        "cep_obra": "CEP_OBRA",
        "endereco_obra": "ENDERECO_OBRA",
        "vl_pago": "VL_PAGO"
    }
    
    for widget_key, data_key in widget_mapping.items():
        if widget_key in st.session_state:
            if widget_key == "vl_pago":
                try:
                    val = st.session_state[widget_key]
                    data[data_key] = float(val.replace(",", ".")) if val and val.strip() else None
                except:
                    data[data_key] = None
            else:
                data[data_key] = st.session_state[widget_key]

def _filled(v) -> bool:
    if v is None: return False
    if isinstance(v, str): return bool(v.strip())
    if isinstance(v, (int, float, date)): return True
    return bool(v)

def _validate_dates(dt_registro, dt_baixa, dt_status) -> list[str]:
    errors = []
    hoje = date.today()
    if dt_registro and dt_baixa and dt_baixa < dt_registro:
        errors.append("⚠️ Data de baixa não pode ser anterior à data de registro")
    if dt_registro and dt_status and dt_status < dt_registro:
        errors.append("⚠️ Data de status não pode ser anterior à data de registro")
    if dt_registro and dt_registro > hoje:
        errors.append("⚠️ Data de registro não pode ser futura")
    if dt_baixa and dt_baixa > hoje:
        errors.append("⚠️ Data de baixa não pode ser futura")
    return errors

def _show_completion_progress():
    data = st.session_state.art_data
    required = [
        'DT_REGISTRO_ART','DT_BAIXA','DT_STATUS_ART','TIPO_ART_Cargo/Função',
        'CIDADE_PROF','CIDADE_OBRA','OBRA_SERV','TIPO_CONTRATANTE',
        'ATIVIDADES','UF_OBRA','UF_PROF','TIPO_ART_Obra/Serviço',
        'CEP_OBRA','ENDERECO_OBRA','OBSERVACAO_ART','FORMACAO_PROF'
    ]
    filled = sum(_filled(data.get(f)) for f in required)
    pct = filled/len(required)
    st.sidebar.markdown("### 📋 Progresso do Formulário")
    st.sidebar.progress(pct, text=f"{filled}/{len(required)} campos")
    return pct

def _step_header(total_steps: int = 2):
    st.markdown("### 📝 Cadastro de ART - Análise de Fraude")
    prog = (st.session_state.art_step-1)/(total_steps-1)
    st.progress(prog, text=f"Etapa {st.session_state.art_step} de {total_steps}")
    titles = ["📋 Dados Básicos","👨‍💼 Dados do Profissional"]
    cols = st.columns(total_steps)
    for i,(col,title) in enumerate(zip(cols,titles)):
        with col:
            if i+1<st.session_state.art_step: st.success(f"✅ {title}")
            elif i+1==st.session_state.art_step: st.info(f"🔄 {title}")
            else: st.write(f"⏳ {title}")
    st.markdown("---")

# ---------------------------
# Steps
# ---------------------------

def _step1_dados_basicos():
    data = st.session_state.art_data
    st.subheader("📋 1) Dados Básicos da ART")
    date_errors = []
    cols = st.columns(3)
    with cols[0]:
        st.date_input(
            "Data de registro *", 
            value=data["DT_REGISTRO_ART"] or date.today(), 
            max_value=date.today(),
            key="dt_registro_art"
        )
    with cols[1]:
        min_date = st.session_state.get("dt_registro_art", date.today())
        st.date_input(
            "Data de baixa *", 
            value=data["DT_BAIXA"] or date.today(),
            min_value=min_date, 
            max_value=date.today(),
            key="dt_baixa_art"
        )
    with cols[2]:
        st.date_input(
            "Data de status *", 
            value=data["DT_STATUS_ART"] or date.today(),
            min_value=min_date, 
            max_value=date.today(),
            key="dt_status_art"
        )
    # Sincroniza dados antes da validação
    _sync_form_data()
    
    date_errors = _validate_dates(
        data["DT_REGISTRO_ART"], data["DT_BAIXA"], data["DT_STATUS_ART"]
    )
    if date_errors:
        for err in date_errors: st.error(err)

    st.markdown("#### 👨‍💼 Informações Profissionais")
    col4,col5 = st.columns(2)
    with col4:
        st.selectbox(
            "Cargo/Função *", 
            ["","Arquiteto","Engenheiro Civil","Outros"],
            index=["","Arquiteto","Engenheiro Civil","Outros"].index(data["TIPO_ART_Cargo/Função"]) if data["TIPO_ART_Cargo/Função"] in ["","Arquiteto","Engenheiro Civil","Outros"] else 0,
            key="tipo_art_cargo"
        )
    with col5:
        st.selectbox(
            "Formação *", 
            ["","Arquitetura","Engenharia","Outros"],
            index=["","Arquitetura","Engenharia","Outros"].index(data["FORMACAO_PROF"]) if data["FORMACAO_PROF"] in ["","Arquitetura","Engenharia","Outros"] else 0,
            key="formacao_prof"
        )

    st.markdown("#### 🏗️ Informações de Localização")
    col6,col7 = st.columns(2)
    with col6:
        st.text_input("Cidade do profissional *", value=data["CIDADE_PROF"], key="cidade_prof")
        st.text_input("UF do profissional *", value=data["UF_PROF"], max_chars=2, key="uf_prof")
    with col7:
        st.text_input("Cidade da obra *", value=data["CIDADE_OBRA"], key="cidade_obra")
        st.text_input("UF da obra *", value=data["UF_OBRA"], max_chars=2, key="uf_obra")

    st.markdown("#### 📋 Detalhes do Projeto")
    col8,col9 = st.columns(2)
    with col8:
        st.text_input("Obra/Serviço *", value=data["OBRA_SERV"], key="obra_serv")
    with col9:
        st.selectbox(
            "Tipo Contratante *", 
            ["","Pessoa Física","Jurídica"], 
            index=["","Pessoa Física","Jurídica"].index(data["TIPO_CONTRATANTE"]) if data["TIPO_CONTRATANTE"] in ["","Pessoa Física","Jurídica"] else 0,
            key="tipo_contratante"
        )
    st.text_area("Observações", value=data["OBSERVACAO_ART"], key="observacao_art")

    st.markdown("---")
    nav = st.columns([1,3,1])
    with nav[2]:
        # Sincroniza dados atuais dos widgets
        _sync_form_data()
        
        # Verifica se todos os campos obrigatórios estão preenchidos
        required_fields_filled = all(_filled(data[f]) for f in [
            "DT_REGISTRO_ART","DT_BAIXA","DT_STATUS_ART","TIPO_ART_Cargo/Função",
            "CIDADE_PROF","UF_PROF","CIDADE_OBRA","UF_OBRA",
            "OBRA_SERV","TIPO_CONTRATANTE"
        ])
        
        if st.button("Próximo ➜", 
                    disabled=bool(date_errors) or not required_fields_filled,
                    key="next_step_btn"):
            st.session_state.art_step = 2

def _step2_dados_profissional():
    data = st.session_state.art_data
    st.subheader("👨‍💼 2) Dados do Profissional")
    col1,col2 = st.columns(2)
    with col1:
        st.text_input("Atividades *", value=data["ATIVIDADES"], key="atividades")
        st.text_input("CEP *", value=data["CEP_OBRA"], max_chars=8, key="cep_obra")
    with col2:
        st.text_input("Endereço *", value=data["ENDERECO_OBRA"], key="endereco_obra")
        st.text_input("Valor pago (R$)", value="" if data["VL_PAGO"] is None else str(data["VL_PAGO"]), key="vl_pago")

    nav = st.columns([1,3,1])
    with nav[0]:
        if st.button("⟵ Voltar", key="back_step_btn"):
            st.session_state.art_step = 1
    with nav[2]:
        # Sincroniza dados atuais dos widgets
        _sync_form_data()
        
        # Verifica se todos os campos obrigatórios da etapa 2 estão preenchidos
        step2_fields_filled = all(_filled(data[f]) for f in [
            "ATIVIDADES","CEP_OBRA","ENDERECO_OBRA"
        ])
        
        if st.button("Finalizar ✓", 
                    disabled=not step2_fields_filled,
                    key="finish_btn"):
            try:
                resultado = predict_rule_based(data)
                st.session_state.results = {
                    'type':'manual','data':resultado,'art_data':data.copy(),
                    'timestamp':datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                st.success("✅ Análise concluída!")
                st.info("📊 Veja os resultados abaixo.")
                st.balloons()
            except Exception as e:
                st.error(f"❌ Erro ao processar análise: {str(e)}")

def input_manual():
    _init_state()
    _sync_form_data()  # Sincroniza dados do formulário
    
    st.markdown("<h1 style='text-align:center'>🏗️ FraudBusters</h1>", unsafe_allow_html=True)
    
    # Botão para limpar formulário
    col_clear, col_space = st.columns([1, 4])
    with col_clear:
        if st.button("🗑️ Limpar Formulário", help="Limpa todos os campos e reinicia o formulário"):
            # Limpa session state
            for key in list(st.session_state.keys()):
                if key.startswith(('dt_', 'tipo_', 'formacao_', 'cidade_', 'uf_', 'obra_', 'observacao_', 'atividades', 'cep_', 'endereco_', 'vl_')):
                    del st.session_state[key]
            if "art_initialized" in st.session_state:
                del st.session_state["art_initialized"]
            if "art_data" in st.session_state:
                del st.session_state["art_data"]
            if "art_step" in st.session_state:
                del st.session_state["art_step"]
            st.success("✅ Formulário limpo!")
    
    _step_header()
    if st.session_state.art_step == 1:
        _step1_dados_basicos()
    else:
        _step2_dados_profissional()
