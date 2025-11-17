import streamlit as st

def set_global_style():
    st.markdown("""
<style>
    .main-header {
        padding: 1rem 2rem;
        margin: -1rem -1rem 2rem -1rem;
        border-radius: 0;
    }
    .header-content {
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .main-title {
        font-size: 2.5rem;
        font-weight: bold;
        margin: 0;
        color: white !important;
    }
    .subtitle {
        font-size: 1rem;
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        color: white !important;
    }
    .deploy-btn {
        background: #ff6b6b;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        font-weight: bold;
    }
    .upload-area {
        border: 2px dashed #ccc;
        border-radius: 10px;
        padding: 3rem;
        text-align: center;
        background: #f8f9fa;
        margin: 2rem 0;
    }
    .upload-icon {
        font-size: 3rem;
        color: #6c757d;
        margin-bottom: 1rem;
    }
    .upload-text {
        color: #6c757d;
        margin: 0.5rem 0;
    }
    .form-section {
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    .section-title {
        color: #495057;
        font-weight: bold;
        margin-bottom: 1rem;
        border-bottom: 2px solid #007bff;
        padding-bottom: 0.5rem;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        border-radius: 5px 5px 0px 0px;
    }
    .stTabs [data-baseweb="tab"]:focus {
        box-shadow: none;
    }
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        border-bottom: none;
        color: #FF4B4B;
    }
</style>
""", unsafe_allow_html=True)