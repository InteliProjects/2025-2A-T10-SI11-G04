import streamlit as st
import pandas as pd
from datetime import datetime
from utils.formatting import format_classification
from services.predict_rule import format_rule_explanation

def results_section():
    """Seção de resultados melhorada que funciona com CSV e input manual."""
    
    if st.session_state.results is None:
        return
        
    results_data = st.session_state.results
    result_type = results_data.get('type', 'unknown')
    
    # Header da seção
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0;">
        <h2 style="color: #1f77b4;">📊 Resultados da Análise</h2>
    </div>
    """, unsafe_allow_html=True)
    
    if result_type == 'manual':
        _display_manual_results(results_data)
    elif result_type == 'csv':
        _display_csv_results(results_data)
    else:
        st.error("⚠️ Tipo de resultado não reconhecido")

def _display_manual_results(results_data):
    """Exibe resultados do input manual de forma elegante."""

    data = results_data['data']
    art_data = results_data.get('art_data', {})
    timestamp = results_data.get('timestamp', 'N/A')

    # Métricas principais
    st.subheader("🎯 Resumo da Análise")
    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4, gap="large")

    with col1:
        prob_value = f"{data['prob_fraude']:.1%}"
        st.metric(
            label="🎲 Probabilidade de Fraude",
            value=prob_value,
            delta=f"Score: {data.get('score_logit', 0):.2f}",
            help="Probabilidade calculada com base no modelo preditivo."
        )

    with col2:
        classificacao = data['classificacao']
        cor_mapping = {
            "BAIXO RISCO": "🟢",
            "MÉDIO RISCO": "🟡", 
            "ALTO RISCO": "🔴"
        }
        emoji = cor_mapping.get(classificacao, "⚪")
        st.metric(
            label="📊 Classificação",
            value=f"{emoji} {classificacao}",
            help="Classificação baseada nas regras de negócio."
        )

    with col3:
        st.metric(
            label="⚠️ Regras Acionadas",
            value=str(data['total_regras_acionadas']),
            delta=f"de {len(data.get('detalhes_regras', {}))}",
            help="Número de regras acionadas durante a análise."
        )

    with col4:
        st.metric(
            label="🕒 Analisado em",
            value=timestamp.split()[1] if ' ' in timestamp else timestamp,
            delta=timestamp.split()[0] if ' ' in timestamp else None,
            help="Data e hora da análise."
        )

    st.markdown("---")

    # Detalhamento das regras
    st.subheader("🔍 Detalhamento das Regras")

    if data.get('regras_acionadas'):
        st.markdown("**⚠️ Regras que indicam possível fraude:**")

        for i, regra in enumerate(data['regras_acionadas'], 1):
            explicacao = format_rule_explanation(regra)

            # Usar cores baseadas no tipo de regra
            if "inconsist" in regra.lower() or "invalid" in regra.lower():
                st.error(f"{i}. **{regra}**: {explicacao}")
            elif "irrisorio" in regra.lower() or "precoce" in regra.lower():
                st.warning(f"{i}. **{regra}**: {explicacao}")
            else:
                st.info(f"{i}. **{regra}**: {explicacao}")
    else:
        st.success("✅ **Nenhuma regra de fraude foi acionada!**")
        st.info("Esta ART parece estar em conformidade com as regras de negócio.")

    st.markdown("---")

    # Dados da ART
    st.subheader("📋 Dados da ART")
    st.write(f"**Obra/Serviço:** {art_data.get('OBRA_SERV', 'N/A')}")
    st.write(f"**Tipo Contratante:** {art_data.get('TIPO_CONTRATANTE', 'N/A')}")
    st.write(f"**Cidade da Obra:** {art_data.get('CIDADE_OBRA', 'N/A')}")
    st.write(f"**UF da Obra:** {art_data.get('UF_OBRA', 'N/A')}")
    if art_data.get('VL_PAGO'):
        st.write(f"**Valor Pago:** R$ {art_data['VL_PAGO']:.2f}")

    st.markdown("---")

    # Botões de ação
    col1, col2, col3 = st.columns([1, 1, 1])

    with col1:
        if st.button("🔄 Nova Análise", use_container_width=True):
            st.session_state.art_step = 1
            st.session_state.art_data = {}
            st.session_state.results = None
            st.rerun()

    with col2:
        # Preparar dados para download
        download_data = {
            "Probabilidade_Fraude": f"{data['prob_fraude'] * 100:.1f}%",
            "Classificacao": data['classificacao'],
            "Score_Logit": data['score_logit'],
            "Regras_Acionadas": len(data['regras_acionadas']),
            "Obra_Servico": art_data.get('OBRA_SERV', ''),
            "Cidade_Obra": art_data.get('CIDADE_OBRA', ''),
            "UF_Obra": art_data.get('UF_OBRA', ''),
            "Valor_Pago": art_data.get('VL_PAGO', 0)
        }

        df_download = pd.DataFrame([download_data])
        csv_data = df_download.to_csv(index=False)

        st.download_button(
            label="📥 Download Resultado",
            data=csv_data,
            file_name=f"analise_art_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col3:
        if st.button("📊 Ver Detalhes JSON", use_container_width=True):
            st.json(data)

def _display_csv_results(results_data):
    """Exibe resultados de análise em lote (CSV)"""
    st.markdown("## 📊 Resultados da Análise em Lote")
    
    # Garantir que os dados sejam um DataFrame
    if isinstance(results_data['data'], dict):
        display_results = pd.DataFrame([results_data['data']])
    else:
        display_results = results_data['data'].copy()
    
    # Verifica se as colunas necessárias existem
    if 'RISCO' in display_results.columns:
        display_results["RISCO_FORMATADO"] = display_results["RISCO"].apply(format_classification)
        
        # Colunas para exibir
        available_cols = display_results.columns.tolist()
        display_cols = []
        
        # Mapear colunas disponíveis
        col_mapping = {
            "NUMERO_DA_ART": "NÚMERO DA ART",
            "CREASP": "CREASP", 
            "CLASSIFICACAO": "CLASSIFICAÇÃO",
            "RISCO_FORMATADO": "NÍVEL DE RISCO"
        }
        
        for col in ["NUMERO_DA_ART", "CREASP", "CLASSIFICACAO", "RISCO_FORMATADO"]:
            if col in available_cols:
                display_cols.append(col)
        
        # Exibir tabela se tiver colunas válidas
        if display_cols:
            st.dataframe(
                display_results[display_cols],
                column_config={k: v for k, v in col_mapping.items() if k in display_cols},
                use_container_width=True,
                hide_index=True
            )
            
            # Métricas
            col1, col2, col3, col4 = st.columns(4)
            
            risk_counts = display_results["RISCO"].value_counts()
            
            with col1:
                st.metric("🔴 Alto Risco", risk_counts.get("HIGH", 0))
            with col2:
                st.metric("🟠 Médio Risco", risk_counts.get("MEDIUM", 0))  
            with col3:
                st.metric("🟡 Baixo Risco", risk_counts.get("LOW", 0))
            with col4:
                st.metric("🟢 Risco Mínimo", risk_counts.get("MINIMAL", 0))
            
            # Download
            csv_data = display_results.to_csv(index=False)
            st.download_button(
                label="📥 Download Resultados CSV",
                data=csv_data,
                file_name=f"analise_fraude_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.error("❌ Formato de dados não reconhecido para exibição.")
    else:
        st.error("❌ Coluna 'RISCO' não encontrada nos dados.")
        st.info("Estrutura dos dados recebidos:")
        st.json(display_results.columns.tolist() if hasattr(display_results, 'columns') else str(type(display_results)))