# Frontend - FraudBusters

Esta pasta contém o frontend do projeto **FraudBusters**, uma aplicação Streamlit para análise de ARTs (Anotações de Responsabilidade Técnica) com foco em detecção de fraudes.

## Estrutura

src/frontend/ 
│ 
├── app.py # Arquivo principal da aplicação Streamlit 
├── globalstyle.py # Estilos globais para o Streamlit 
├── requirements.txt # Dependências do frontend 
│ ├── components/ # Componentes reutilizáveis da interface 
│ ├── header.py 
│ └── results.py 
│ ├── pages/ # Páginas da aplicação 
│ ├── csvanal.py # Página de análise por CSV 
│ └── inputmanual.py # Página de cadastro manual de ART 
│ ├── services/ # Serviços de integração (API, mocks) 
│ ├── api_service.py 
│ └── mock_service.py 
│ └── utils/ # Utilitários 
└── formatting.py


## Como funciona

A aplicação é composta por duas principais formas de entrada de dados:

- **Input por CSV:** Permite o upload de um arquivo CSV contendo várias ARTs para análise em lote.
- **Input manual da ART:** Permite o cadastro manual de uma ART, guiando o usuário por etapas.

Após o envio dos dados, os resultados da análise (real ou mock, dependendo da disponibilidade da API) são exibidos na interface.

### Principais arquivos

- **app.py:**  
  Ponto de entrada do frontend. Gerencia as abas, inicializa o estado da sessão, verifica a disponibilidade da API e exibe os resultados.

- **pages/csvanal.py:**  
  Implementa o fluxo de upload e análise de arquivos CSV.

- **pages/inputmanual.py:**  
  Implementa o fluxo de cadastro manual de ART, com etapas e validações de campos.

- **components/header.py:**  
  Exibe o cabeçalho da aplicação.

- **components/results.py:**  
  Exibe a seção de resultados após a análise.

- **services/api_service.py:**  
  Funções para comunicação com a API backend.

- **services/mock_service.py:**  
  Gera resultados mockados caso a API real não esteja disponível.

- **globalstyle.py:**  
  Define estilos globais customizados para a interface Streamlit.

## Como rodar o frontend

1. Instale as dependências:
   `pip install -r requirements.txt`

2. Execute a aplicação:
    `streamlit run app.py`

3. Acesse no navegador o endereço exibido pelo Streamlit:
    Geralmente http://localhost:8501

## Observações

- O frontend depende da API backend para realizar análises reais. Caso a API não esteja disponível, utiliza predições mock.
- O estado da aplicação é gerenciado via st.session_state.
- O código está modularizado para facilitar manutenção e expansão.