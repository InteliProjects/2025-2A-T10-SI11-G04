# Inteli - Instituto de Tecnologia e Liderança 

<p align="center">
<a href= "https://www.inteli.edu.br/"><img src="https://res.cloudinary.com/de8ca4say/image/upload/v1733257415/inteli_igd6f6.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
</p>

---

## Modelo Preditivo para identificar inconformidades e possíveis fraudes na emissão de ARTs

### FraudBusters

#### Integrantes 
- [Freddy Harari](https://www.linkedin.com/in/freddy-mester-harari-375860279/)
- [Izadora Luz](https://www.linkedin.com/in/izadoraluz-rsn/)
- [Mateus Marçal](https://www.linkedin.com/in/mateus-macal/)
- [Matheus Mendes](https://www.linkedin.com/in/matheusmeendes/)
- [Pedro Faria](https://www.linkedin.com/in/pedrofariasantos/)
- [Rafaella Cavalcante](https://www.linkedin.com/in/rafaella-bianca-cavalcante/)
- [Ricardo Novaes](https://www.linkedin.com/in/ricardo-novaes-24276b271/)

---

## 📝 Descrição

&emsp;O projeto FraudBusters tem como objetivo desenvolver um modelo preditivo capaz de identificar inconformidades e potenciais fraudes na emissão de Anotações de Responsabilidade Técnica (ARTs), em parceria com o CREA-SP.

&emsp;A solução integra técnicas de ciência de dados, aprendizado de máquina e processamento de linguagem natural (NLP) para analisar dados estruturados e não estruturados relacionados às ARTs. O sistema busca detectar padrões de comportamento que possam indicar inconsistências ou irregularidades, apoiando os auditores do conselho em sua tomada de decisão.

## 📁 Estrutura de Pastas

```
.               
├── assets            
├── src/
│   └── analise_CREA/
│   └── notebooks/      
├── document/
│   └── apresentacoes/    
└── README.md                
```
---

## 🔧 Guia de Instalação e Configuração do Projeto

Este projeto utiliza o algoritmo **XGBoost** para identificar possíveis inconformidades e fraudes em Anotações de Responsabilidade Técnica (ARTs).
O modelo foi treinado com a base `arts_pre_processadas.csv`, que contém dados já tratados e balanceados.
Por motivos de confidencialidade, essa base não é disponibilizada, mas o código foi estruturado para aceitar **qualquer arquivo CSV já pré-processado**, desde que siga o mesmo formato de colunas.

### Pré-requisitos

O projeto foi desenvolvido em **Python 3.10** e requer as seguintes bibliotecas:

```bash
pip install pandas numpy xgboost scikit-learn joblib matplotlib
```

Essas dependências já estão disponíveis por padrão no **Google Colab**, mas também podem ser instaladas manualmente ou a partir de um arquivo `requirements.txt`.

---

### Passo a Passo para Execução

#### 1. Arquivos Necessários

* `Modelo_XGBoost_Aprimorado.ipynb` – notebook principal com todo o pipeline.
* `modelo_xgboost.joblib` – modelo treinado e exportado.
* Base de dados pré-processada (exemplo: `arts_pre_processadas.csv`).

Esses arquivos devem estar no mesmo diretório.

#### 2. Inserir a Base de Dados

O modelo exige que as colunas da base de dados estejam **pré-tratadas**.
Para usar uma base própria, basta colocá-la na pasta `sample_data/` e ajustar o caminho de leitura no notebook:

```python
df = pd.read_csv("sample_data/SEU_ARQUIVO_TRATADO.csv")
```

Bases não tratadas precisarão passar por pré-processamento antes de serem utilizadas.

#### 3. Execução

##### Opção 1 – Google Colab

1. Acesse [Google Colab](https://colab.research.google.com/).
2. Faça o upload do notebook e do arquivo `.joblib`.
3. Envie a base pré-processada para `sample_data/`.
4. Execute as células na ordem em que aparecem.

##### Opção 2 – Ambiente Local

1. Crie e ative um ambiente virtual (opcional):

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```
2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```
3. Execute o notebook no **Jupyter** ou **VS Code**.

---

### Utilização do Modelo Treinado

Após o treinamento, o modelo foi salvo no formato `.joblib`, o que permite sua reutilização diretamente em novas previsões.

```python
import joblib
import pandas as pd
import xgboost as xgb

# Carrega o modelo salvo
modelo = joblib.load("modelo_xgboost.joblib")

# Lê os dados já pré-processados
novos_dados = pd.read_csv("novos_dados_tratados.csv")

# Remove a coluna de destino, se existir
X_novos = novos_dados.drop(columns=["FRAUDE"], errors="ignore")

# Faz a predição
dmat = xgb.DMatrix(X_novos)
preds = modelo.predict(dmat)

# Converte as probabilidades em classes
threshold = 0.18
preds_bin = (preds >= threshold).astype(int)

print(f"Total de registros analisados: {len(preds_bin)}")
print(f"Total previstos como fraude: {preds_bin.sum()}")
```

---

### Interpretação dos Resultados

| Valor | Significado                            |
| ----- | -------------------------------------- |
| **0** | ART legítima (sem indícios de fraude). |
| **1** | ART suspeita (possível fraude).        |

O limiar (*threshold*) pode ser ajustado de acordo com a necessidade:

* Valores menores aumentam o recall (detecta mais fraudes, mas gera mais falsos positivos).
* Valores maiores reduzem falsos positivos, mas podem deixar fraudes passarem.

---

### Exportação do Modelo

Para exportar novamente o modelo após ajustes ou novas execuções:

```python
import joblib
joblib.dump(bst_reg, "modelo_xgboost.joblib")
```

No Google Colab:

```python
from google.colab import files
files.download("modelo_xgboost.joblib")
```

## 🚀 Entregas de Sprint

**Sprint 1:**
 - [Apresentação 1](document/apresentacoes/Apresentação_Sprint1.pdf)
 - [Análise e Preparação dos Dados](document/Doc_Sprint1.md#4-exploracao-e-analise-dos-dados)
 - [Personas e AntiPersonas](document/Doc_Sprint1.md#3-experiência-do-usuário)
 - [Canvas Proposta de Valor e Matriz de Risco](document/Doc_Sprint1.md#2-implicações-de-negócios)


**Sprint 2:**  
- [Apresentação 2](document/apresentacoes/Apresentação_Sprint2.pdf)  
- [Modelo de Rede Neural](document/Doc_Sprint2.md#1-documentação-modelo-inicial)
- [User Stories (Privacy by Design)](document/Doc_Sprint2.md#2-user-stories-e-wireframe) 

**Sprint 3:**  
- [Apresentação 3](document/apresentacoes/Apresentação_Sprint3.pdf)  
- [Avaliação das Métricas (Otimização Primeira Rodada)](document/Doc_Sprint3.md)   
- [Análise PESTEL](document/Doc_Sprint3.md#10-pestel)
- [Business Model Canvas](document/Doc_Sprint3.md#20-business-model-canvas)   

**Sprint 4:**  
- [Apresentação 4](document/apresentacoes/Apresentação_Sprint4.pdf)   
- [Otimização de Modelo (Otimização Segunda Rodada)](document/Doc_Sprint4.#20-aprimoramento-modelo)    
- [Front-End Funcional](src/app/doc/Doc_Front.md)  
- [Análise Financeira do Projeto](document/Doc_Sprint4.md#10-analise-financeira)   

**Sprint 5:**
- Apresentação Final     
- Documentação Final    
- Disponibilização do Modelo  
- Front-End (versão final)  

---

## 🗃 Histórico de Lançamentos

* 0.1.0 -15/08/2025: Análise
    - Apresentação 1
    -  Análise e Preparação dos Dados
    -  Personas e AntiPersonas
    -  Canvas Proposta de Valor e Matriz de Risco
 
* 0.2.0 - 29/08/2025: Modelagem
    - Apresentação 2
    - Modelo de Rede Neural
    - User Stories (Privacy by Design)
   
* 0.3.0 - 12/09/2025: Otimização
    - Apresentação 3
    - Avaliação das Métricas (Otimização Primeira Rodada)
    - Protótipo de Alta Fidelidade
    - Análise PESTEL e Business Model Canvas
  
* 0.4.0 - 26/09/2025: Front-end
    - Apresentação 4
    - Otimização de Modelo (Otimização Segunda Rodada)
    - Front-End Funcional
    - Análise Financeira do Projeto

* 0.5.0 - 10/10/2025: Fechamento
    - Apresentação 5
    - Documentação Final
    - Disponibilização do Modelo
    - Front-End (versão final)

---

## 📋 Licença

<a href="https://github.com/Inteli-College/2025-2A-T10-SI11-G04">Modelo Preditivo para identificar inconformidades e possíveis fraudes na emissão de ARTs</a> © 2025 by <a href="https://github.com/Inteli-College/2025-2A-T10-SI11-G04">INTELI, FREDDY HARARI, IZADORA LUZ, MATEUS MARÇAL, MATHEUS FERREIRA MENDES, PEDRO FARIA SANTOS, RAFAELLA BIANCA CAVALCANTE, RICARDO NOVAES</a> is licensed under <a href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0 International</a><img src="https://mirrors.creativecommons.org/presskit/icons/cc.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;"><img src="https://mirrors.creativecommons.org/presskit/icons/by.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;">

## Referência 

1. CONSELHO REGIONAL DE ENGENHARIA E AGRONOMIA DE SÃO PAULO (CREA-SP). Anotações de Responsabilidade Técnica (ART). Disponível em: https://www.creasp.org.br/servico/anotacao-de-responsabilidade-tecnica-emissao-e-consulta-art. Acesso em: 4 ago. 2025.

2. NIELSEN NORMAN GROUP. Antipersonas: What, How, Who, and Why?. Disponível em: https://www.nngroup.com/articles/antipersonas-what-how. Acesso em: 6 ago. 2025.

3. FIGMA. Template de personas e antipersonas. Disponível em: https://www.figma.com/community/file/881830156311997001/user-persona-template. Acesso em: 8 ago. 2025.

4. THIS PERSON DOES NOT EXIST. Imagem base para personas e antipersonas. Disponível em: https://thispersonnotexist.org. Acesso em: 10 ago. 2025.

5. OPENAI. ChatGPT – Manipulação de imagens para mudar a aparência das personas. Disponível em: https://chatgpt.com/. Acesso em: 13 ago. 2025.

6. NIELSEN NORMAN GROUP. Personas: Why personas fail. Disponível em: https://www.nngroup.com/articles/why-personas-fail. Acesso em: 15 ago. 2025.
