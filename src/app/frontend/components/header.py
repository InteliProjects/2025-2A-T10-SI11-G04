import streamlit as st

def header():
    st.markdown("""
    <div class="main-header">
        <div class="header-content">
            <div>
                <h1 class="main-title">FraudBusters</h1>
                <p class="subtitle">Modelo Preditivo para identificar inconformidades e possíveis fraudes na emissão de ARTs</p>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)