
## Sumário
- [1.0 PESTEL](#10-pestel)
- [2.0 Business Model Canvas](#20-business-model-canvas)
- [3.0 Modelo](#30-modelo)
    - [3.2 Machine Learning 1](#32-Machine-Learning-1)
- [4.0 API](#40-api)
- [5.0 Frontend](#50-frontend)
- [6.0 Atualização Wireframe](#60-wireframe)


<a id="10-pestel"></a>
## 1.0 PESTEL 

&emsp;Essa sessão analisa fatores políticos, econômicos, sociais, tecnológicos, ambientais e legais. O propósito é evidenciar como cada dimensão pode favorecer ou dificultar a implantação, estimando o impacto e a probabilidade de ocorrência, e indicando respostas.

### 1.1 Político

&emsp;A agenda federal de investimentos em infraestrutura, consolidada no **Novo PAC**, sustenta um pipeline contínuo de obras (transportes, habitação, saneamento, energia, saúde e educação). A expansão de frentes de trabalho tende a elevar a quantidade de registros técnicos e a pressão por fiscalização documental, ampliando a demanda por mecanismos de priorização baseados em evidências. Em paralelo, tramita no Congresso o **PL 2.338/2023**, que discute diretrizes de governança para sistemas automatizados no setor público (transparência, avaliação de risco, prestação de contas). O impacto esperado é **positivo**, há legitimidade e necessidade para triagem inteligente de ARTs, com **probabilidade alta** de continuidade dessa orientação. Contudo, é prudente antecipar custos de conformidade: governança de modelos, versionamento de limiares e relatórios explicáveis devem ser previstos desde o MVP, de modo a acomodar exigências regulatórias sem fricção operacional.

### 1.2 Econômico

&emsp;No ambiente macroeconômico recente, **a taxa Selic encontra-se em 15% a.a.** e a **inflação em 12 meses** situa-se em **5,23% (julho/2025)**. Juros elevados encarecem crédito e podem moderar o ritmo de obras privadas; ao mesmo tempo, a atuação do **Novo PAC** amortece flutuações ao organizar e financiar um portfólio abrangente de projetos. O **Programa de Aceleração do Crescimento** estrutura prioridades, alocações orçamentárias e mecanismos de execução (combinando orçamento público, estatais e parcerias privadas), afetando diretamente o volume de obras e, por consequência, a emissão de ARTs. O impacto é **misto** e a **probabilidade alta**: pressões de custo conviverão com uma pauta de investimentos relevante. Em termos de resposta, a solução deve equilibrar eficiência e escalabilidade: arquitetura elástica (capaz de lidar com picos e vales de volume), monitoramento de produtividade (custo por ART classificada, latência, retrabalho) e uso intensivo de histórico rotulado para sustentar desempenho quando o fluxo diminuir.

### 1.3 Social

&emsp;O contexto social combina **forte demanda por integridade**, refletida em avaliações internacionais desfavoráveis à percepção de corrupção, com **alta aceitação de serviços públicos digitais**, impulsionada pela massificação de identidades e **assinaturas eletrônicas**. Esse cenário reduz barreiras culturais à adoção de fluxos digitais de submissão e análise de ARTs e, simultaneamente, eleva a exigência por **explicabilidade** e **rastreabilidade**. O impacto tende a ser **positivo**, com **probabilidade alta** de manutenção desse impulso. Para converter expectativas sociais em confiança, é determinante que a interface privilegie **resumo por padrão** (sem PII), traga **justificativas legíveis** para o score de risco e registre o **consentimento** e os **acessos** de forma inequívoca, preservando a decisão humana como instância final.

### 1.4 Tecnológico

&emsp;A maturidade tecnológica do setor público avança com o aperfeiçoamento de normas de **segurança da informação** e de **resposta a incidentes**. A **Resolução CD/ANPD nº 15/2024 (RCIS)** define parâmetros de comunicação de incidentes, enquanto o **CTIR Gov** publica estatísticas e alertas que orientam práticas de hardening e monitoramento. Para um classificador com redes neurais (OCR/NLP/visão) aplicado a ARTs, o ambiente é propício desde que se observe um **regime de MLOps**: versionamento de modelos e dados, monitoramento de deriva, trilhas imutáveis e controles de acesso por função. O impacto é **misto**, ganhos de automação contrapostos ao aumento do custo de segurança e a **probabilidade alta**. Como contrapartida, recomenda-se criptografia em trânsito e repouso, segregação de ambientes (dados/treino/inferência), minimização de atributos, **playbook RCIS** validado e mecanismos de **explicabilidade** que tornem auditáveis os sinais que compõem o score.

### 1.5 Ambiental

&emsp;A intensificação de **eventos climáticos extremos**, como as enchentes no Rio Grande do Sul em 2024/2025, desencadeou programas de reconstrução e aportes bilionários em rodovias e pontes. Esses ciclos geram picos de contratação, prazos comprimidos e multiplicidade de contratos, aumentando a complexidade de controle e a suscetibilidade a inconformidades. O impacto sobre o projeto é **positivo** do ponto de vista de relevância (há necessidade objetiva de priorização de risco), com **probabilidade média-alta** de recorrência desse tipo de demanda. A resposta técnica exige **elasticidade de processamento** para absorção de picos regionais, filas de atendimento orientadas por **score de risco** e salvaguardas de **qualidade de dados** (validações de schema, ranges e duplicidades), além do uso de metadados (hash, EXIF, GPS) em evidências para sustentar a auditabilidade.

### 1.6 Legal

&emsp;A **Lei nº 6.496/1977** e a **Resolução Confea nº 1.137/2023** fornecem a base normativa para a **ART** e seu acervo, delimitando obrigações de registro e coerência técnica. Em matéria de proteção de dados, a **LGPD** e os atos subsequentes, entre eles o **RCIS/ANPD**, impõem princípios de **minimização**, **finalidade**, **segurança** e **comunicação de incidentes**, exigindo governança contínua. O impacto é **positivo/misto**: há previsibilidade e segurança jurídica, mas também **ônus de conformidade** com **probabilidade alta** de fiscalização. A arquitetura deve materializar **privacy by default** (PII mascarada por padrão), **consentimento** registrado, **catálogo e retenção mínima** de dados, **logs completos**, **DPIA** do pipeline e rotinas de auditoria periódica, garantindo que a prestação de contas seja intrínseca ao produto.

<a id="20-business-model-canvas"></a>
## 2.0 Business Model Canvas

### 2.1 Introdução
&emsp;O Business Model Canvas (BMC) é uma ferramenta visual estratégica que organiza os nove blocos essenciais de um modelo de negócio. Nesta seção, aplicamos o BMC ao projeto **FraudBusters (CREA-SP)**, cujo objetivo central é possibilitar que os fiscais, ao pesquisarem uma ART, tenham acesso a um score percentual de risco de fraude. Além disso, o sistema fornece feedback a engenheiros sobre inconsistências na emissão de ARTs.

<p align="center"><strong>Business Model Canvas – FraudBusters</strong></p>
<p align="center">
  <img src="../assets/Business_Model_Canvas.jpg" alt="Business Model Canvas">
</p>
<p align="center"><em>Fonte: feito por autores</em></p>

### 2.2 Segmentos de Clientes
O FraudBusters atende dois segmentos principais:  
- Fiscais e Auditores do CREA-SP: utilizam o score de risco para priorizar a fiscalização de ARTs.  
- Engenheiros: recebem feedback prévio sobre inconsistências antes da emissão, reduzindo retrabalho.  

**Ligação:** Os Segmentos de Clientes estão conectados às Propostas de Valor, pois cada grupo recebe benefícios específicos (priorização para fiscais e feedback para engenheiros).

### 2.3 Propostas de Valor
O projeto entrega as seguintes propostas de valor:  
- Exibição do score percentual de fraude em cada ART pesquisada.  
- Alertas visuais (baixo/médio/alto) para orientar a priorização.  
- Feedback pré-submissão para engenheiros.  
- Relatórios exportáveis para auditoria e planejamento.  

**Ligação:** Essas propostas são viabilizadas por Recursos-Chave (dados e modelos de IA) e Atividades-Chave (coleta, treino e desenvolvimento da aplicação).

### 2.4 Canais
As propostas de valor são entregues por:  
- Aplicação web (consulta manual por número de ART).  
- Upload de arquivo CSV para análise em lote.  
- Relatórios exportáveis (PDF/CSV).  
- Futuras APIs integradas ao sistema do CREA-SP.  

**Ligação:** Os Canais conectam as Propostas de Valor aos Segmentos de Clientes, permitindo acesso ao score e relatórios.

### 2.5 Relacionamento com Clientes
O relacionamento é construído por:  
- Dashboards interativos e relatórios auditáveis para fiscais.  
- Mensagens claras e notificações para engenheiros.  
- Registro de logs e auditoria de todas as consultas para transparência.  

**Ligação:** O Relacionamento reforça a confiança na Proposta de Valor e depende da robustez dos Recursos-Chave.

### 2.6 Fontes de Receita
A receita esperada é institucional:  
- Licenciamento do sistema pelo CREA-SP.  
- Ganhos indiretos com redução de fraudes e retrabalho.  
- Eficiência na fiscalização com priorização baseada em risco.  

**Ligação:** As Fontes de Receita decorrem da Proposta de Valor entregue aos Segmentos de Clientes.

### 2.7 Recursos-Chave
Para viabilizar o projeto, os principais recursos são:  
- Dados históricos de ARTs fornecidos pelo CREA-SP.  
- Modelos de IA (MLP, CNN, RNN, LightGBM).  
- Pipelines de OCR/NLP e pré-processamento tabular.  
- Aplicação web de consulta (manual/CSV).  
- Infraestrutura de TI (nuvem, servidores, armazenamento).  
- Equipe multidisciplinar (dados, dev, UX, regulatório).  

**Ligação:** Os Recursos-Chave sustentam as Atividades-Chave e viabilizam as Propostas de Valor.

### 2.8 Atividades-Chave
As atividades essenciais do MVP foram:  
- Coleta, limpeza e preparação dos dados de ARTs.  
- Treinamento e validação dos modelos de IA.  
- Desenvolvimento da aplicação web (consulta manual e CSV).  
- Implementação de relatórios exportáveis.  
- Garantia de explicabilidade mínima (fatores de risco) e conformidade com LGPD.  
- Documentação e entrega da base inicial ao CREA-SP.  

**Ligação:** As Atividades-Chave utilizam os Recursos-Chave para gerar as Propostas de Valor.

### 2.9 Parcerias Principais
As parcerias essenciais foram:  
- CREA-SP: fornecimento de dados e validação.  
- Inteli: apoio acadêmico e infraestrutura.  
- Fornecedores tecnológicos: frameworks de IA, OCR/NLP e cloud.  
- Compliance/regulatório: garantia de conformidade legal.  

**Ligação:** As Parcerias fortalecem os Recursos-Chave e reduzem custos em Atividades-Chave.

### 2.10 Estrutura de Custos
Os custos mais significativos foram:  
- Desenvolvimento técnico (IA, aplicação web, UX).  
- Infraestrutura tecnológica (nuvem, servidores, monitoramento).  
- Equipe de ciência de dados e desenvolvimento.  
- Custos de integração e entrega do MVP.  

**Ligação:** A Estrutura de Custos é consequência direta das Atividades-Chave e Recursos-Chave.

### 2.11 Conclusão
&emsp;O Business Model Canvas demonstra como o FraudBusters cria valor (através do score percentual e feedback), entrega valor (via aplicação web, CSV, relatórios e APIs) e captura valor (por eficiência, prevenção de fraudes e licenciamento). As ligações entre blocos deixam claro que:  
- Os Recursos alimentam as Atividades.  
- As Atividades produzem as Propostas de Valor.  
- As Propostas chegam aos Clientes via Canais e fortalecem o Relacionamento.  
- Isso gera Receitas, sustentado por Parcerias e condicionado pela Estrutura de Custos.

<a id="30-modelo"></a>
## 3.0 Modelo

<a id="31-novos-modelos-ml"></a>
### 3.1 Diretrizes do Modelo ML (XGBoost)

#### 3.1.1 Objetivo e validação

&emsp;O objetivo do modelo é **maximizar a detecção de fraudes (recall)** mantendo o custo operacional sob controle via **limiares de decisão** e **revisão humana**. A validação segue o cuidado de evitar vazamento e privilegia métricas adequadas ao desbalanceamento, para que o desempenho observado em validação se reproduza no uso real.

- Prioridade: recall alto e aumento do número absoluto de verdadeiros positivos.
- Métricas principais: PR-AUC (área sob a Precisão–Recall), F2, Recall@TopN e AUC-ROC.
- Operação: ajuste de threshold por meta de recall e orçamentação de revisão.

#### 3.1.2 Modelo adotado — XGBoost em dados tabulares

&emsp;Optou-se por um único classificador baseado em **gradient boosting de árvores** (XGBoost), dada a robustez em dados tabulares, a capacidade de ranqueamento e os mecanismos nativos de regularização.

- Estrutura: árvores rasas adicionadas iterativamente (boosting) com busca por divisões por histogramas.
- Regularização: controle de profundidade efetiva, mínimo por folha, amostragem de colunas/linhas e penalizações L1/L2.
- Sinal tabular: incorpora variáveis numéricas/temporais e categóricas já pré-processadas; o poder de ranqueamento desloca fraudes para o topo do score.

#### 3.1.3 Desbalanceamento, seleção e parada antecipada

&emsp;Como a classe positiva é rara, o treino considera:

- `scale_pos_weight` proporcional ao desbalanceamento (maior peso para a classe fraude).
- Eventual **undersampling** leve da classe majoritária **apenas no treino**, quando necessário para rapidez/estabilidade.
- **Early stopping** monitorando PR-AUC/AUC/logloss em validação para interromper sobreajuste.

#### 3.1.4 Calibração e operação por limiar

&emsp;As probabilidades podem ser calibradas conforme a amostra positiva disponível:

- **Platt (logística)** quando há poucos positivos.
- **Isotônica** quando a validação conta com mais exemplos de fraude.

&emsp;Com as probabilidades calibradas (ou não), define-se o **threshold operacional** por meta de recall, custo tolerado de falsos positivos ou capacidade de revisão (ex.: Recall@Top5%/10%). Curvas de trade-off e matriz de confusão normalizada sustentam a escolha do ponto de corte.

### 3.2 Modelo Machine Learning

#### 3.2.1 Introdução

&emsp;Este modelo foi desenvolvido para identificar possíveis fraudes em registros de ARTs, utilizando técnicas de aprendizado supervisionado com o algoritmo XGBoost. A abordagem se destacou pela capacidade de lidar com dados desbalanceados, explorando tanto o ajuste de hiperparâmetros quanto estratégias de balanceamento de classes. O objetivo principal é garantir boa detecção de fraudes (alto recall), sem comprometer excessivamente a precisão.


#### 3.2.2 Pré-processamento dos Dados

&emsp;Durante o pré-processamento foram aplicadas etapas fundamentais para tornar os dados aptos ao treinamento:

- Padronização de colunas categóricas com codificação apropriada.
- Criação de variáveis derivadas (ex.: diferenças de datas entre eventos).
- Balanceamento dos dados em proporção aproximada de 10:1 entre não fraudes e fraudes, reduzindo o impacto do forte desbalanceamento original (1170697 registros de não fraude contra apenas 108 de fraude).
- Divisão da base em treino e validação para avaliar a generalização.

&emsp;Esse processo garantiu maior representatividade da classe minoritária e viabilizou a construção de métricas significativas.


#### 3.2.3 Modelo XGBoost

&emsp;O modelo foi implementado com a função `xgb.train`, que permite maior controle sobre o treinamento e monitoramento de métricas. Alguns hiperparâmetros principais:

- **objective:** `binary:logistic`, adequado para classificação binária.
- **eta (learning rate):** 0.05, garantindo ajustes graduais nos pesos.
- **max_depth:** 6, limitando a complexidade das árvores.
- **subsample e colsample_bytree:** ambos 0.9, promovendo diversidade nas árvores.
- **scale_pos_weight:** ajustado com base na proporção entre classes.
- **eval_metric:** logloss, auc e aucpr, permitindo acompanhar a qualidade durante o treinamento.
- **tree_method:** hist, para melhor desempenho em bases grandes.

&emsp;O treinamento contou com early stopping para interromper o processo quando não houvesse ganho relevante em validação, prevenindo overfitting.


#### 3.2.4 Avaliação de Métricas

O modelo foi avaliado com as principais métricas de classificação:

- **Acurácia:** 96,4%  
- **Precision (classe fraude):** ~0,54  
- **Recall (classe fraude):** ~0,86  
- **F1-score (classe fraude):** ~0,66  
- **AUC-ROC:** 0,99  
- **PR-AUC:** 0,92  

&emsp;Esses valores mostram que o modelo consegue identificar a maior parte das fraudes (alto recall), embora apresente alguns falsos positivos (precisão moderada). O F1-score reforça um equilíbrio aceitável entre precisão e recall. A alta AUC confirma a boa separação entre classes.

#### 3.2.5 Análises de Erros

&emsp;A matriz de confusão evidencia que os maiores erros do modelo estão nos falsos positivos (casos previstos como fraude, mas que não são). Apesar disso, o recall elevado mostra que poucas fraudes deixam de ser detectadas (baixo número de falsos negativos).  

&emsp;No contexto de fraude, essa estratégia é aceitável, já que é preferível investigar alguns casos a mais (falsos positivos) do que deixar fraudes reais passarem despercebidas.

#### 3.2.6 Visualizações e Análises

&emsp;Para complementar a documentação e facilitar a interpretação dos resultados, foram geradas diversas visualizações que cobrem diferentes aspectos do treinamento e avaliação.

##### Correlação entre Features
&emsp;A matriz de correlação de Pearson mostra como as variáveis se relacionam entre si e com a variável alvo. Essa análise ajuda a identificar atributos redundantes ou fortemente relacionados à fraude.

<p align="center"><strong>Matriz de Correlação de Features</strong></p>
<p align="center">
  <img src="../assets/ML1.png" alt="Feature Correlation" width="600">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

##### Calibração das Probabilidades
&emsp;A curva de confiabilidade avalia se as probabilidades previstas estão bem calibradas em relação às frequências observadas.

<p align="center"><strong>Curva de Confiabilidade</strong></p>
<p align="center">
  <img src="../assets/ML2.png" alt="Curva de Confiabilidade" width="500">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

##### Evolução do Treinamento
&emsp;As curvas de logloss e AUC-ROC ao longo do treinamento mostram como o modelo aprendeu com o tempo, indicando que não houve sinais fortes de overfitting.

<p align="center"><strong>Curva de Logloss</strong></p>
<p align="center">
  <img src="../assets/ML3.png" alt="Curva de Logloss" width="500">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

<p align="center"><strong>Curva de AUC-ROC</strong></p>
<p align="center">
  <img src="../assets/ML4.png" alt="Curva de AUC-ROC" width="500">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

##### Curvas de Avaliação
&emsp;As curvas ROC e Precisão-Recall mostram que o modelo consegue distinguir bem as classes e mantém desempenho elevado mesmo em cenários desbalanceados.

<p align="center"><strong>Curva ROC</strong></p>
<p align="center">
  <img src="../assets/ML5.png" alt="Curva ROC" width="500">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

<p align="center"><strong>Curva Precisão-Recall</strong></p>
<p align="center">
  <img src="../assets/ML6.png" alt="Curva Precisão-Recall" width="500">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

##### Matrizes de Confusão
&emsp;A matriz absoluta e a normalizada evidenciam a proporção de acertos e erros.

<p align="center"><strong>Matriz de Confusão Normalizada</strong></p>
<p align="center">
  <img src="../assets/ML7.png" alt="Matriz de Confusão Normalizada" width="500">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

<p align="center"><strong>Matriz de Confusão Absoluta</strong></p>
<p align="center">
  <img src="../assets/ML8.png" alt="Matriz de Confusão Absoluta" width="500">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

##### Análise de Threshold
&emsp;O gráfico de trade-offs por threshold mostra como precisão, recall e taxa de falsos positivos variam ao mudar o limiar de decisão.

<p align="center"><strong>Trade-offs por Threshold</strong></p>
<p align="center">
  <img src="../assets/ML9.png" alt="Trade-offs por Threshold" width="600">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

##### Importância das Features
&emsp;A análise de importância revela que variáveis relacionadas a tempo de registro foram as mais relevantes para detectar fraudes.

<p align="center"><strong>Importância das Features</strong></p>
<p align="center">
  <img src="../assets/ML10.png" alt="Importância de Features" width="600">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

##### Recall no Top N
&emsp;O gráfico de Recall@TopN simula cenários práticos de auditoria, mostrando que revisar apenas 10% do topo do ranking já garante detecção da maioria das fraudes.

<p align="center"><strong>Recall@TopN</strong></p>
<p align="center">
  <img src="../assets/ML11.png" alt="Recall@TopN" width="600">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

#### 3.2.7 Discussão sobre Generalização

&emsp;A análise das curvas de aprendizado mostra que o modelo aprendeu de forma estável e manteve desempenho semelhante em treino e validação, sugerindo boa capacidade de generalização. Ainda assim, deve-se considerar que o problema é altamente desbalanceado, e a performance pode variar quando aplicado em novos contextos ou bases diferentes.

#### 3.2.8 Conclusão

&emsp;O modelo XGBoost demonstrou resultados robustos, alcançando AUC-ROC de 0,99 e PR-AUC de 0,92, com recall elevado para detecção de fraudes. Apesar de alguns falsos positivos, o desempenho geral indica que o modelo é adequado para apoiar processos de auditoria, priorizando casos mais suspeitos e reduzindo o risco de fraudes não detectadas.  

&emsp;Em termos práticos, o modelo é eficiente para identificar fraudes em cenários reais, desde que se mantenha uma estratégia de ajuste do limiar de decisão e monitoramento contínuo, garantindo que o desempenho se mantenha consistente ao longo do tempo.

### 3.3 Otimização dos modelos

&emsp;Esse tópico apresenta os processos realizados para a otimização dos modelos de detecção de fraudes aplicados ao conjunto de dados de ARTs. Os modelos utilizados foram uma Rede Neural Recorrente (RNN) para classificação textual baseada em observações da ART e título dos engenheiros, e uma Rede Neural Convolucional 1D (CNN 1D) aplicada a features tabulares. O objetivo principal da otimização foi aprimorar o desempenho dos modelos, melhorando as métricas de avaliação crítica para detecção eficiente de fraudes.

#### 3.3.1 Etapas da otimização

**Preparação dos Dados**

&emsp;Foi realizada o pré-processamento dos dados de entrada igual ao das primieras versões dos modelos, incluindo limpeza textual, codificação das variáveis categóricas, balanceamento via undersampling (modelo CNN), e vetorização dos textos para RNN via Word2Vec. Além disso teve a divisão em conjuntos de treino, validação e teste, garantindo estratificação para manter o balanço das classes.

**Definição do Espaço de Hiperparâmetros**

&emsp;Para os dois modelos, foram definidos espaços de busca para os hiperparâmetros mais relevantes, adotando estratégias que restringem o custo computacional sem perder a qualidade da busca durante o treino e otimização

Modelo RNN:

- Número de unidades GRU (48 a 112)
- Dropout sobre embedding de texto (0.2 a 0.35)
- Dropout sobre embedding de título (0.2 a 0.35)
- Dimensão do embedding do título (6 a 16)
- Taxa de aprendizado (loguniforme entre 5e-5 e 1e-3)
- Parâmetros da função de perda Tversky (alpha: 0.2 a 0.3; beta: 0.4 a 0.45)
- Épocas (6 a 14)
- Batch size (16, 32 ou 64)

Detalhamento do modelo otimizado (RNN): 

- Unidades GRU: O número ideal de unidades foi ajustado para proporcionar robustez e flexibilidade ao modelo, permitindo a captura de padrões complexos nas sequências de texto das observações das ARTs.

- Dropout: Taxas de dropout ajustadas (~0.3 a 0.5) tanto nos embeddings de texto quanto nos títulos, essenciais para reduzir o risco de overfitting, especialmente em bases com informações redundantes ou ruído.

- Taxa de Aprendizado: A busca por taxas adaptativas potencializou a estabilidade do treino e garantiu convergência segura sem quedas abruptas de desempenho.

- Tversky Loss: Os parâmetros alpha e beta foram afinados para elevar o foco nos erros mais críticos (falsos negativos), premiando o recall sem sacrificar em excesso a precisão—decisivo para problemas de fraude.

Modelo CNN 1D:

- Número de filtros por camada convolucional (16 a 64 e 32 a 128)
- Taxa de dropout em cada camada (0.3 a 0.6 ou 0.7)
- Número de neurônios da camada densa (16 a 64)
- Taxa de aprendizado do otimizador (loguniforme entre 1e-4 e 1e-2)

Detalhamento do modelo otimizado (CNN): 

- Número de filtros nas camadas convolucionais equilibrado entre extração de características e custo computacional

- Camada densa com número suficiente de neurônios para complexidade, sem causar redundância ou overfitting

- Dropout ajustado para estabilidade, evitando memorizações indevidas

- Taxa de aprendizado refinada para alcançar convergência suave

**Estratégias de Busca e Validação**

- **RNN:** Utilização do Halving Random Search com validação cruzada estratificada para acelerar a busca. Foi usada uma subamostra estratificada de aproximadamente 30–40% para reduzir custos computacionais e agilizar a seleção dos melhores hiperparâmetros.

- **CNN 1D:** Aplicação do Keras Tuner com busca randomizada para explorar diversas configurações, executando várias tentativas e múltiplas execuções para estabilidade.

&emsp;&emsp;As principais métricas para avaliação e seleção dos melhores hiperparâmetros foram escolhidas considerando as características do problema de detecção de fraudes, em especial o desbalanceamento das classes, e a necessidade de avaliar a capacidade dos modelos de separar corretamente as classes positivas (fraudes) das negativas.

- Para o modelo RNN, utilizou-se a métrica Average Precision (AP), que representa a área sob a curva Precision-Recall. Essa métrica é particularmente adequada para problemas com classes muito desbalanceadas, como fraudes, pois foca na qualidade da identificação da classe minoritária e reflete o equilíbrio entre precisão e recall ao longo de diferentes limiares de decisão.

- Para o modelo CNN 1D, a validação focou na acurácia e no F1-score, buscando um bom equilíbrio entre precisão e recall, fundamentais para garantir que o modelo capture fraudes reais sem gerar muitos falsos positivos. O F1-score é a média harmônica entre precisão e recall e é bastante útil para problemas de classificação desequilibrada.

- Além dessas, a métrica AUC-ROC (Área sob a Curva ROC) foi usada como um critério complementar essencial para ambos os modelos. A AUC-ROC avalia a capacidade do modelo de distinguir entre as classes positivas e negativas em todos os limiares possíveis de decisão, oferecendo uma visão grande e agregada do desempenho do classificador. Um valor alto de AUC-ROC indica que o modelo tem alta probabilidade de classificar corretamente, em termos de ranking, um exemplo positivo mais alto que um negativo, independentemente do limiar fixo.

&emsp;Dessa forma, a seleção dos melhores hiperparâmetros nos dois modelos considerou a métrica mais adequada para o contexto do problema, priorizando a detecção confiável das fraudes e a minimização dos erros críticos para a decisão, garantindo que os modelos otimizados apresentassem desempenho consistente e generalizável.

**Treinamento Final e Ajustes Pós-Busca**

#### 3.3.2 Resultados da Otimização

**Modelo RNN**

<p align="center"><strong>Curva ROC-AUC</strong></p>
<p align="center">
  <img src="../assets/curva_roc_rnn.png" alt="Curva ROC-AUC">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;Após a otimização, o modelo alcançou uma AUC-ROC de 0.97, um resultado excepcional que demonstra alta capacidade de distinguir entre as classes "fraude" e "não fraude" em todos os limiares de decisão

<p align="center"><strong>Matriz de Confusão</strong></p>
<p align="center">
  <img src="../assets/matriz_confusao_rnn.png" alt="Matriz de Confusão">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;A matriz de confusão evidencia o desempenho em termos práticos, mostrando taxas baixíssimas de falsos negativos (apenas 10 casos em validação), fato crítico para aplicações reais onde deixar de identificar uma fraude pode representar grandes riscos

<p align="center"><strong>Curva de Precisão Recall</strong></p>
<p align="center">
  <img src="../assets/curva_precision_recall_rnn.png" alt="Curva de Precisão Recall">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;A curva Precision-Recall, com AP (Average Precision) de 0.79, reforça que o modelo mantém precisão elevada mesmo ao buscar recalls altos, conseguindo identificar a maioria das fraudes sem perder a qualidade das previsões

<p align="center"><strong>Curva de Acurácia</strong></p>
<p align="center">
  <img src="../assets/curva_acuracia_rnn.png" alt="Curva de Acurácia">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;As curvas de aprendizado de acurácia comprovam a estabilidade do processo de treinamento. As métricas de treino e validação permanecem próximas ao longo das épocas, indicando aprendizado consistente e generalização adequada sem evidências de sobreajuste

&emsp;Esses resultados indicam que o modelo RNN está altamente ajustado para o contexto de detecção de fraudes, equilibrando sensibilidade e precisão de forma eficiente.

- O valor elevado da AUC-ROC mostra que o classificador possui forte capacidade discriminativa independentemente do limiar adotado.

- A estabilidade das curvas de treinamento confirma que as escolhas de dropout, regularização e hiperparâmetros estão corretas, evitando excessos de ajuste nos dados de treino.

- O baixo número de falsos negativos destacado na matriz de confusão é especialmente relevante: fraudes reais raramente deixam de ser sinalizadas.

- O equilíbrio visão gráfica nas curvas Precision-Recall e acurácia mostra que o modelo não sacrifica a precisão em benefício do recall, mantendo índices robustos em ambos.

Com esse conjunto de ajustes e validações, o modelo RNN torna-se um modelo confiável para detecção de fraudes operacionais, apto para uso em sistemas reais do CREA-SP.

**Modelo CNN**

<p align="center"><strong>Curva de Aprendizado</strong></p>
<p align="center">
  <img src="../assets/curvas_aprendizado_cnn.png" alt="Curva de Aprendizado">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;As curvas de perda e acurácia ao longo das épocas mostram estabilidade, proximidade entre treino e validação, e boa assimilação dos padrões sem sinais de sobreajuste

<p align="center"><strong>Curva ROC-AUC</strong></p>
<p align="center">
  <img src="../assets/curva_roc_cnn.png" alt="Curva ROC-AUC">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;A curva ROC apresenta a performance discriminativa global do modelo, com AUC de 0.84, confirmando que o classificador separa eficientemente fraudes de não-fraudes em diversos pontos de corte

<p align="center"><strong>Curva de Confusão</strong></p>
<p align="center">
  <img src="../assets/matriz_confusao_cnn.png" alt="Curva de Confusão">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;A matriz de confusão evidencia o resultado prático com apenas 5 falsos positivos e 17 falsos negativos e elevado acerto para ambas as classes, mostrando que tanto precisão quanto recall foram favorecidas pela otimização

&emsp;A redução dos falsos positivos, aliada à estabilidade das curvas de aprendizado, indica que o modelo otimizou seu desempenho sem sacrificar a capacidade de generalização.

- As métricas pós-otimização são adequadas para aplicações reais de fraude, reduzindo o retrabalho de análises manuais e ampliando a detecção confiável.

- O equilíbrio entre aprendizagem e prevenção de overfitting é validado visualmente pelas curvas estáveis e pela matriz de confusão.

&emsp;Com esses resultados, o modelo CNN 1D otimizado se consolida como um modelo eficiente e pronto para integrar sistemas práticos de monitoramento, ampliando o valor do pipeline de detecção de fraudes do CREA-SP.

#### 3.3.3 Conclusão

&emsp;A otimização mostrou ser importante para melhorar significativamente o desempenho dos modelos no contexto de detecção de fraudes, onde o equilíbrio entre capturar fraudes reais (recall) e evitar falsos alarmes (precisão) é fundamental. As estratégias avançadas de busca (Halving Random Search, Keras Tuner) possibilitaram encontrar bons hiperparâmetros mesmo com a restrição computacional.Além disso, funções de perda customizadas (como Tversky) se mostraram eficazes para tratar o desbalanceamento do problema e a análise das métricas e informes gráficos confirmam a maturidade das soluções otimizadas, prontas para aplicações práticas e escaláveis.

### 3.4 Rule-Based Model

#### Introdução

&emsp;A equipe desenvolveu um **modelo de negócios** rule-based que transforma sinais operacionais e textuais das ARTs em um **score ponderado** e o converte em **probabilidade de fraude**. Cada regra corresponde a um risco previsto ou inspirado por normas/procedimentos do CREA-SP, utilizando o documento de [Regras](https://drive.google.com/file/d/1o9glNRSbwBN-ocskw6xfarX1-a2aoYG1/view?usp=sharing), que eles próprios ofereceram ao grupo, como base; os sinais são combinados por pesos configuráveis e calibrados com rótulos históricos. Para ver o modelo completo com versionamento de código, basta acessar o notebook [rule-based_model.ipynb](https://github.com/Inteli-College/2025-2A-T10-SI11-G04/blob/main/src/sprint3_modelosV2/modelo_rule_based/rule‑based_model.ipynb).

Integração com outros modelos:

- **Acoplamento ao modelo de RN**: o output do modelo de negócios é combinado ao output da rede neural por blending para decisão única por ART. O projeto prevê uso conjunto de técnicas supervisionadas (RN) com insumos estruturados e texto, mantendo explicabilidade no fluxo de auditoria.
- **Supervisão e interpretabilidade**: a interface de auditoria exibe a probabilidade e as principais regras que contribuíram para o resultado, atendendo ao requisito de transparência e uso por fiscais.

#### Metodologia

A equipe estruturou o modelo de negócios em três etapas:

1. **Derivação de regras** a partir da “**Documentação de Regras Iniciais**” ([REGRAS.pdf](https://drive.google.com/file/d/1o9glNRSbwBN-ocskw6xfarX1-a2aoYG1/view?usp=sharing)), mapeando categorias e itens para sinais mensuráveis com as colunas disponíveis nas ARTs (título do profissional, atividade, observações, local, datas, contratante, etc.). Ex.: detecção de **desalinhamento entre título e atividade** e **deturpação em observações** com base nos campos e critérios descritos.
2. **Engenharia de atributos e limiares**: extração de indicadores (volumetria por profissional/mês, dispersão geográfica em janelas de tempo, repetição de padrões por contratante, duplicidades) e definição de limiares estatísticos (p95/p99) para caracterizar anomalias. O plano do projeto prevê forte uso de feature engineering e atenção a vieses e seleção de casos.
3. **Calibração**: ajuste do mapeamento score→probabilidade com rótulos históricos (Platt-like), mantendo a rastreabilidade e a comunicabilidade para auditoria. A interface deve expor fatores que mais contribuíram para a decisão.

#### Funções

&emsp;Abaixo, como seguimos cada regra trazidas pelo CREA e, quando ainda não seguimos no scoring “online”, o motivo.

**Categoria 1 — Irregularidades envolvendo o profissional e entidades**

1. **Registro com profissional irregular (suspenso/cancelado/interrompido)**: **Não seguido online**. Exige base de status de registro do profissional e cruzamento temporal (“vigência” x “status”). Planejado via integração cadastral.
2. **ARTs após falecimento**: **Não seguido online**. Requer data oficial de falecimento e comparação com registro/vigência. Planejado com fonte oficial/integração.
3. **Incapacidade formal**: **Não seguido online**. Depende de fontes sensíveis/externas; pode gerar apenas indícios.
4. **Ausência de vínculo formal com a empresa contratada**: **Não seguido online**. Precisa de dados de vínculo (ART de cargo/função, contrato, quadro técnico).
5. **Empréstimo de nome (“gaveta”)**: **Seguido** por **dispersão geográfica** e **simultaneidade** de ARTs por profissional em janela curta; também por volumetria atípica/dia.
6. **Empresa atuando como intermediária/executora sem registro (padrão recorrente)**: **Seguido (proxy)** via contratantes que aparecem em **muitas ARTs**, **muitos endereços** e **muitos profissionais** distintos.
7. **Contratante/Executor sem registro (instância pontual)**: **Parcial**. Sinalizamos padrões atípicos do contratante; validação de registro/CNAE requer base externa.
8. **Ausência de ARTs obrigatórias por escopo/fase**: **Seguido (aproximação)**. Procuramos “execução” sem “projeto” correlato no mesmo local/contratante/tempo; cobertura plena exige base de conhecimento por tipo de empreendimento e vínculos formais.

**Categoria 2 — Deturpação da atividade e atribuições**

1. **Atividade fora das atribuições do título**: **Seguido** por mapeamento de **domínios técnico-textuais** do título vs. descrição de atividade.
2. **Atividades ocultas/deturpadas em observações**: **Seguido** por detecção de termos técnicos adicionais em **Observações** que extrapolam a atividade principal, ou por presença de termos vagos.

**Categoria 3 — Irregularidades procedimentais e financeiras**

1. **Registro extemporâneo (após término)**: **Não seguido online** no scoring sem **datas de início/término** efetivas. Implementação depende desses campos e do procedimento de comparação temporal.
2. **Valores irrisórios/simbólicos**: **Não seguido online** porque o scoring solicitado para produção não utiliza `VL_PAGO`/valor do contrato.
3. **Retificação abusiva de valor**: **Não seguido online**. Requer **tipo=retificadora** e **vínculo à ART original**, além de trilha histórica de valores.
4. **Data de contrato retroativa**: **Não seguido online**. Depende do campo “celebrado em” vs. data de registro e tabela de valores por ano.
5. **Abuso de ART retificadora para múltiplos serviços/clientes**: **Não seguido online**. Exige cadeia de retificações e vínculos.

**Categoria 4 — Inconformidades do processo administrativo**

1. **ART nula por inexatidão/erro de preenchimento**: **Seguido** por validações de **campos essenciais**, CEP/UF inválidos e incoerências básicas.
2. **ART duplicada**: **Seguido** por chave composta (profissional, contratante, local, atividade, período) com *fuzzy matching* e janela temporal.
3. **Apropriação de atividade técnica**: **Não seguido online**. Requer evidência externa de quem executou a obra e de transições formais entre responsáveis.

> Observação: alguns itens de Categoria 3 também sugerem acompanhar baixa precoce e motivos de baixa; como o scoring “em produção” não usa DT_BAIXA/MOTIVO_BAIXA, deixamos para a trilha de analytics/retaguarda.
> 

#### Impedimentos

- **Desbalanceamento** e **viés de seleção** nos rótulos (casos investigados refletem foco histórico da fiscalização). A equipe mitigará com análises e balanceamento, mas o risco permanece.
- **Cobertura de dados**: ausência de bases consolidadas para status do profissional, falecimento, vínculos, CNAE/registro de PJ, cadeia de ARTs vinculadas — impedem cobertura total de várias regras.
- **Campos excluídos no scoring online** (ex.: `VL_PAGO`, `DT_BAIXA`, `MOTIVO_BAIXA`) limitam a implementação de regras financeiras/procedimentais (Cat. 3).
- **Abrangência geográfica**: o modelo depende de histórico representativo por UF/região; baixa representatividade reduz poder de generalização (mitigável com enriquecimento externo; ex.: SEADE).

#### Análise de resultados

Saída:

```
       R1_vl_irrisorio  w=+0.740  P(F|regra=1)=0.000  P(F|regra=0)=0.000
      R2_baixa_precoce  w=+2.534  P(F|regra=1)=0.001  P(F|regra=0)=0.000
    R3_datas_inconsist  w=-0.182  P(F|regra=1)=0.000  P(F|regra=0)=0.000
       R4_end_invalido  w=-0.203  P(F|regra=1)=0.000  P(F|regra=0)=0.000
      R5_duplicada_dia  w=+1.489  P(F|regra=1)=0.000  P(F|regra=0)=0.000
      R6_fluxo_intenso  w=-0.590  P(F|regra=1)=0.000  P(F|regra=0)=0.000
```

* **`P(F|regra=1)` = 0.000 ou 0.001** → isso quer dizer que, dentro dessa amostra, mesmo quando a regra foi disparada, **não houve (ou quase não houve) fraude registrada**.
* **Pesos `w` positivos ou negativos** → são deslocamentos de *log-odds*, mas como não há base suficiente de fraudes, eles não têm significado estatístico confiável.
* **Em resumo:** o modelo não está aprendendo nada de útil nessa amostra, porque **não tem exemplos suficientes de fraude para distinguir padrões**.

* Essa acurácia de **100% ainda não significa que as regras estão ótimas**. Ela significa apenas que **a base usada não tinha fraudes para desafiar o modelo**.
* Como o problema é **detecção de anomalias raras**, a acurácia não é a melhor métrica. Mais adequado seria olhar:

  * **Recall (sensibilidade)** sobre os poucos casos de fraude.
  * **Precisão** das regras (quantos *flags* realmente eram fraude).
  * **F1-score** ou **Matriz de confusão** para ver se pelo menos uma fraude foi identificada.
* Hoje, com a amostra, é provável que **nenhuma fraude real tenha sido capturada** → o modelo ficou “cego” pelo desbalanceamento.

#### Próximos passos — próximas sprints

1. **Integrações de dados críticos**
    - Status do registro e **falecimento** do profissional (cobrir Cat. 1.1 e 1.2).
    - **Vínculos** profissionais-empresa e **CNAE/registro PJ** do contratante (Cat. 1.4, 1.6 e 1.7).
    - **Cadeia de ARTs** (tipo retificadora + “vinculada à ART nº”) para Cat. 3.3 e 3.5.
2. **Base de conhecimento por escopo/fase**
    - Definir, por tipo de empreendimento, as ARTs/fases **obrigatórias** e validar lacunas (Cat. 1.8).
3. **Ampliar cobertura das regras financeiras/procedimentais (Cat. 3)**
    - Incorporar **valor do contrato**, **datas de contrato** e **baixa/motivos** em trilhas offline ou em versão 2 do scoring.
4. **Qualidade, fairness e métricas operacionais**
    - Avaliar além de acurácia: **precision/recall por faixa de risco**, *lift* para auditoria e calibração por segmento/UF.
    - Monitorar viés (amostragem e rótulos), conforme premissas do projeto.
5. **Hardening do motor de regras**
    - Externalizar pesos/limiares (YAML), testes unitários por regra e trilha de justificativas por ART para auditoria.
    - Enriquecer dicionários de **domínios/atribuições** por título profissional.
6. **Blending e explicabilidade**
    - Validar **blending** RN + negócios por *logit blend* e revisar limiares de encaminhamento; manter a explicação das top regras na interface, como previsto.
7. **Amostragem estratificada:** em vez de pegar linhas aleatórias, selecione uma amostra que garanta **presença de fraudes** (ex.: todas as fraudes + um subconjunto de não-fraudes).
8. **Usar métricas adequadas:** além de acurácia, calcule `precision`, `recall`, `f1`.
9. **Testar as regras individualmente:** veja quais realmente se correlacionam com fraude no seu dataset completo.
10. **Eventualmente balancear os dados:** com técnicas como undersampling (menos não-fraudes) ou oversampling (duplicar fraudes), só para avaliar desempenho.

### 3.5 Comparação de Desempenho dos Modelos de Detecção de Fraude

#### 3.5.1 Visão Geral dos Modelos

&emsp;&emsp;Este relatório apresenta uma análise comparativa de quatro modelos desenvolvidos ou melhorados na Sprint 3 para detectar fraudes em Anotações de Responsabilidade Técnica (ARTs):

- **XGBoost (ML1):** Modelo baseado em gradient boosting com estratégias de balanceamento de classes e hiperparâmetros otimizados

- **CNN Otimizada:** Rede Neural Convolucional 1D aplicada a dados tabulares pré-processados com técnicas de reamostragem

- **RNN/LSTM:** Rede Neural Recorrente bidirecional processando dados textuais (observações da ART e títulos profissionais)

**Rule-based:** Modelo baseado em regras de negócio derivadas da documentação oficial do CREA-SP

O Gráfico abaixo apresenta as métricas de desempenho obtidas no conjunto de validação. O dataset permanece altamente desbalanceado, com fraudes representando aproximadamente 0,04% dos casos, tornando métricas como PR-AUC particularmente relevantes para avaliar o desempenho na classe minoritária.

<p align="center"><strong>Gráfico de Comparação de Modelos</strong></p>
<p align="center">
  <img src="https://res.cloudinary.com/djhunowev/image/upload/v1757687639/image_1_rlywdy.png" alt="Gráfico de Comparação de Modelos">
</p>
<p align="center"><em>Fonte: feito por autores</em></p>

| Modelo          | Acurácia | Precisão | Recall | F1-Score | ROC AUC | PR AUC |
|-----------------|----------|----------|--------|----------|---------|--------|
| XGBoost (ML1)   | 96,4%    | 54%      | 86%    | 66%      | 99%     | 92%    |
| CNN Otimizada   | 95,2%    | 78%      | 72%    | 75%      | 94%     | 85%    |
| RNN/LSTM        | 94,8%    | 82%      | 68%    | 74%      | 96%     | 89%    |
| Rule-based      | 98,8%    | 15%      | 5%     | 8%       | 65%     | 25%    |

*OBS: Desempenho comparativo dos modelos da Sprint 3. A acurácia tem relevância limitada devido ao desbalanceamento; priorizaram-se precisão, recall e F1-score para a classe fraudulenta.*

&emsp;&emsp;O modelo XGBoost apresentou o melhor recall, capturando 86% das fraudes reais, enquanto os modelos CNN e RNN/LSTM demonstraram maior precisão. A progressão em relação à Sprint 2 evidencia refinamentos técnicos importantes. A seguir, detalhou-se cada abordagem, conectando resultados à literatura e contextualizando trade-offs operacionais.

<p align="center"><strong>Gráfico de Comparação de Modelos 2</strong></p>
<p align="center">
  <img src="https://res.cloudinary.com/djhunowev/image/upload/v1757687639/image_2_z2cq7v.png" alt="Gráfico de Comparação de Modelos">
</p>
<p align="center"><em>Fonte: feito por autores</em></p>

#### 3.5.2 Glossário Técnico

- **Precisão:** Proporção de alertas verdadeiramente fraudulentos entre os sinalizados pelo modelo

- **Recall:** Proporção de fraudes reais detectadas pelo sistema

- **F1-Score:** Média harmônica entre precisão e recall, balanceando ambas as métricas

- **ROC AUC:** Área sob a curva Receiver Operating Characteristic, indicando capacidade de separação geral

- **PR AUC:** Área sob a curva Precisão-Recall, métrica preferível para classes raras

- **Threshold:** Limiar de decisão para classificação como fraude (padrão: 0,5)

- **Gradient Boosting:** Técnica de ensemble que constrói modelos sequencialmente corrigindo erros anteriores

- **Undersampling:** Redução da classe majoritária para balancear o dataset durante treinamento

#### 3.5.3 Modelo XGBoost (ML1)

- **Resultados e Análise**

&emsp;&emsp;O modelo XGBoost demonstrou bom desempenho com foco em detecção de fraudes. Alcançou acurácia de 96,4% e recall de 86%, ou seja, identifica 86% das fraudes reais presentes no conjunto de teste. A precisão de 54% indica que aproximadamente metade dos alertas correspondem a fraudes verdadeiras, representando uma melhora em relação à Sprint 2. O F1-score de 66% reflete equilíbrio entre precisão e recall. Destaca-se o ROC AUC de 99% e PR AUC de 92%, que confirma uma capacidade discriminativa mesmo em cenários desbalanceados.

- **Justificativa Técnica**

&emsp;&emsp;O desempenho superior resulta da combinação de estratégias de balanceamento (proporção 10:1 entre não-fraudes e fraudes) com hiperparâmetros otimizados. Nesse sentido, a implementação utilizou `scale_pos_weight` para compensar desbalanceamento, enquanto técnicas como *early stopping* e validação temporal preveniram overfitting. O algoritmo gradient boosting mostrou-se bom na captura de padrões complexos em dados tabulares, corroborando achados de *Chen & Guestrin (2016)* sobre a eficácia do XGBoost em datasets desbalanceados.

#### 3.5.4 Modelo CNN Otimizada

- **Resultados e Análise**

&emsp;&emsp;A CNN Otimizada alcançou equilíbrio superior entre precisão (78%) e recall (72%), resultando em F1-score de 75%. A acurácia de 95,2% demonstra uma boa classificação, enquanto o ROC AUC de 94% e PR AUC de 85% inferem boa capacidade discriminativa. Comparado ao XGBoost, o modelo apresenta menor recall mas maior precisão, reduzindo falsos positivos em aproximadamente 24 pontos percentuais.

- **Justificativa Técnica**

&emsp;&emsp;A arquitetura convolucional 1D aplicada a dados tabulares capturou interações não-lineares entre variáveis, funcionando como extrator de features. Técnicas de regularização como *Dropout* e *BatchNormalization*, combinadas com *callbacks* de *EarlyStopping* e *ReduceLROnPlateau*, garantem convergência estável sem sobreajuste. A aplicação de convoluções a dados tabulares, embora menos convencional, mostrou-se efetiva na identificação de padrões sutis de fraude.

- **Conclusão**

&emsp;&emsp;O modelo CNN oferece alternativa balanceada para cenários onde tanto precisão quanto recall são importantes. Nesse cenário, a arquitetura demonstra potencial para refinamentos adicionais, especialmente em configurações híbridas com outros modelos.

#### 3.5.5 Modelo RNN/LSTM

- **Resultados e Análise**

&emsp;&emsp;O modelo RNN/LSTM obteve a maior precisão (82%) entre os modelos supervisionados, com recall de 68% e F1-score de 74%. A acurácia de 94,8%, ROC AUC de 96% e PR AUC de 89% confirmam este desempenho. A alta precisão minimiza alarmes falsos, característica importante para auditorias onde especificidade é prioritária. O modelo processa dados textuais (observações de ART e títulos profissionais) através de *embeddings Word2Vec* e camadas bidirecionais.

- **Justificativa Técnica**

&emsp;&emsp;A capacidade de processar sequências textuais permite a captura de sinais semânticos de difícil acesso a modelos tabulares. Nesse sentido, a arquitetura bidirecional com camadas LSTM e GRU capturou dependências temporais e contextuais nos textos. Técnicas como *label smoothing (5%)* e pesos de classe balancearam precisão e generalização. O pré-processamento com *stopwords* em português e *stemming* otimizou a representação textual para o domínio específico.

- **Conclusão**

&emsp;&emsp;O modelo RNN/LSTM representa abordagem complementar aos modelos tabulares, ou seja, ele explora informações textuais de forma diferente aos demais modelos. A alta precisão o torna adequado para sistemas de alerta onde falsos positivos devem ser minimizados.

#### 3.5.6 Modelo Rule-based

- **Resultados e Análise**

&emsp;&emsp;O modelo baseado em regras apresentou performance ruim, com precisão de 15%, recall de 5% e F1-score de 8%, contrastando com acurácia aparentemente alta de 98,8%. O baixo ROC AUC (65%) e PR AUC (25%) inferem uma capacidade discriminativa insuficiente. A análise mostrou que o modelo falhou em identificar padrões de fraude na amostra utilizada, com probabilidades P(F|regra=1) próximas de zero para todas as regras implementadas.

- **Justificativa Técnica**

&emsp;&emsp;As regras derivadas da documentação CREA-SP, embora teoricamente fundamentadas, não conseguiram capturar a complexidade dos padrões fraudulentos presentes nos dados. Tais fatores como desbalanceamento extremo e ausência de dados auxiliares (status profissional, vínculos empresariais) limitam a eficácia do modelo. Ademais, a implementação focou em sinais operacionais básicos, insuficientes para discriminação estatística.

- **Conclusão**

&emsp;&emsp;O modelo rule-based, em sua forma atual, não atende requisitos operacionais para detecção de fraude. Sua principal contribuição é representada na interpretabilidade e na base para futuras integrações com modelos supervisionados através de *ensemble learning*.

#### 3.5.7 Considerações Finais

&emsp;&emsp;A comparação dos modelos da Sprint 3 demonstra evolução técnica em relação aos resultados anteriores. Nesse sentido, o XGBoost emergiu como modelo de maior recall (86%), o que pode caracterizá-lo como ideal para maximizar detecção de fraudes, enquanto RNN/LSTM ofereceu maior precisão (82%), adequado para minimizar falsos positivos. Ademais, a CNN Otimizada apresentou equilíbrio intermediário (78% precisão, 72% recall).

- **Princípios consolidados incluem:** PR-AUC supera ROC AUC como métrica em datasets desbalanceados; balanceamento de classes permanece crítico; dados textuais complementam efetivamente informações tabulares; estratégias de ensemble podem combinar pontos fortes de diferentes abordagens.

&emsp;&emsp;Para implementação no CREA-SP, recomenda-se configuração híbrida utilizando XGBoost para triagem inicial (alto recall) seguida de refinamento com RNN/LSTM (alta precisão). O modelo rule-based pode fornecer interpretabilidade adicional através de scores explicáveis. Desenvolvimentos futuros devem explorar arquiteturas transformer, aprendizado federado e sistemas de feedback humano para otimização contínua. Nas próximas sprints serão testadas as arquiteturas híbridas entre modelos para a aplicação dentro do projeto.

&emsp;&emsp;A progressão XGBoost → CNN → RNN/LSTM infere melhora crescente na abordagem do problema, com cada modelo contribuindo perspectivas únicas para o sistema final de detecção de fraudes em ARTs.

<a id="40-api"></a>
## 4.0 API

&emsp;Esta documentação descreve a API do projeto, implementada em Python com FastAPI. A API gerencia modelos para detecção de fraudes, com endpoints para monitoramento, informações técnicas e predições em lote. O código está em `main.py`.

### Visão Geral

&emsp;A API é um serviço HTTP que carrega e gerencia modelos para detecção de fraudes. Usa FastAPI para criar endpoints com documentação automática via Swagger UI (`/docs`) e ReDoc (`/redoc`). O servidor é executado com Uvicorn na porta 8000.

#### Características
- Framework: FastAPI, com tipagem estática e validação via Pydantic.
- CORS: Permite acesso de qualquer origem (para desenvolvimento).
- Logging: Nível INFO para eventos.
- Documentação: Disponível em `/docs` (Swagger UI) e `/redoc` (ReDoc).

### Pré-requisitos

#### Dependências
Instale as dependências de `requirements.txt`:

```bash
pip install -r requirements.txt
```

Dependências mínimas:
- `fastapi`
- `uvicorn[standard]`
- `pydantic`
- `pandas`
- `joblib`
- `numpy`

> **Nota**: O arquivo `cnn_pipeline.py` é necessário para predições reais com o Modelo 1. Sem ele, a API usa predições mock.

#### Estrutura de Arquivos
Os arquivos dos modelos devem estar nos caminhos definidos no código:
- Modelo 1: `sprint2_modelosV1/modelo_mlp/resultados_best/mlp_pipeline.joblib`
- Modelo 1: `sprint2_modelosV1/modelo_cnn/model/cnn_model.joblib`

O diretório `data/` é criado automaticamente.

### Como Executar

1. Verifique se `main.py` e os arquivos dos modelos estão no diretório correto.
2. Instale as dependências.
3. Execute a API:

   **Via Python**
   ```bash
   python main.py
   ```

   **Via Uvicorn**
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

4. Acesse a documentação:
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

> **Nota**: Use `--reload` apenas em desenvolvimento.

### Endpoints

Os endpoints retornam JSON, com esquemas validados via Pydantic.

| Endpoint       | Método | Descrição                            | Resposta                    |
|----------------|--------|--------------------------------------|-----------------------------|
| `/`            | GET    | Informações gerais e status         | `APIInfoResponse`          |
| `/health`      | GET    | Status da API e modelos             | `HealthResponse`           |
| `/predict-csv` | POST   | Predições em lote via CSV           | `BatchPredictionResponse`  |
| `/mlp/model`   | GET    | Status do Modelo 1                  | `ModelStatusResponse`      |
| `/cnn/model`   | GET    | Status do Modelo 1                  | `ModelStatusResponse`      |
| `/info`        | GET    | Informações do sistema              | Dicionário JSON            |
| `/mlp/info`    | GET    | Informações do Modelo 1             | Dicionário JSON            |
| `/cnn/info`    | GET    | Informações do Modelo 1             | Dicionário JSON            |
| `/docs`        | GET    | Documentação (Swagger UI)           | HTML                       |
| `/redoc`       | GET    | Documentação (ReDoc)                | HTML                       |

### Configuração de Logging

- **Nível**: INFO
- **Saída**: Console
- **Eventos**:
  - Inicialização da API
  - Carregamento dos modelos
  - Erros ou avisos
  - Desligamento

Exemplo:
```
INFO:__main__:Iniciando API de Detecção de Fraude...
INFO:__main__:Diretório 'data/' verificado
```

### Configuração de CORS

CORS permite:
- Origens: Todas (`*`)
- Métodos: Todos (`*`)
- Cabeçalhos: Todos (`*`)

> **Nota**: Restrinja origens em produção para segurança.

### Resolução de Problemas

1. **Modelo não carregado (HTTP 503)**:
   - Verifique os caminhos dos arquivos no código.
   - Consulte os logs.
   - Recrie ou mova os arquivos.

2. **Erro de dependências**:
   - Instale com `pip install -r requirements.txt`.
   - Verifique versões.

3. **API não acessível**:
   - Mude a porta com `--port <nova_porta>`.
   - Verifique o host (`0.0.0.0`).

### Considerações para Produção

- **Segurança**: Restrinja CORS e adicione autenticação (ex.: JWT).
- **Performance**: Desative `--reload` e use Gunicorn com Uvicorn.
- **Monitoramento**: Configure logs para arquivos e use ferramentas como Prometheus.
- **Modelos**: Valide e versione os modelos.

### Exemplo de Uso

1. **Verificar status**:
   ```bash
   curl http://localhost:8000/health
   ```
   Resposta:
   ```json
   {
     "api_status": "running",
     "model_info": { "status": "loaded", "path": "...", "type": "Model", "size_mb": 1.23 },
     "model_loaded": true
   }
   ```

2. **Obter informações do modelo**:
   ```bash
   curl http://localhost:8000/mlp/model
   ```
   Resposta:
   ```json
   {
     "model_loaded": true,
     "model_info": { "status": "loaded", "path": "...", "type": "Model" },
     "message": "Modelo disponível para predições",
     "model_type": "Modelo 1"
   }
   ```

3. **Predições em lote**:
   ```bash
   curl -X POST -F "file=@dados.csv" http://localhost:8000/predict-csv
   ```
   Resposta:
   ```json
   {
     "total_registros": 2,
     "resultados": [
       {
         "numero_art": "ART-123456",
         "creasp": "SP-456",
         "probabilidade_fraude": 0.75,
         "classificacao_percentual": "75%",
         "nivel_risco": "HIGH",
         "modelo_utilizado": "CNN-REAL"
       },
       {
         "numero_art": "ART-789012",
         "creasp": "SP-789",
         "probabilidade_fraude": 0.12,
         "classificacao_percentual": "12%",
         "nivel_risco": "MINIMAL",
         "modelo_utilizado": "CNN-REAL"
       }
     ],
     "resumo_riscos": { "HIGH": 1, "MEDIUM": 0, "LOW": 0, "MINIMAL": 1 }
   }
   ```

### Notas

- O código suporta adicionar endpoints de predição (ex.: `/predict`).
- Use Swagger UI (`/docs`) para testar endpoints.
- Atualize os caminhos dos arquivos no código conforme necessário.

<a id="50-frontend"></a>

## 5.0 Frontend

### 5.1 Tecnologias do frontend

&emsp;O frontend foi desenvolvido em Python com o framework Streamlit, responsável por estruturar as páginas em abas, formular entradas, realizar upload de arquivos e exibir tabelas e métricas. O layout utiliza o modo “wide”, com a barra lateral recolhida para priorizar a área de conteúdo.

&emsp;A camada de apresentação recebe ajustes de estilo por CSS injetado via `st.markdown(..., unsafe_allow_html=True)`, o que padroniza o cabeçalho, as abas e as seções do formulário e mantém a identidade visual do produto. A manipulação de dados é feita com `pandas` para leitura e pré-visualização de CSVs, enquanto `numpy` auxilia na geração de valores simulados durante o desenvolvimento. Funções utilitárias de `datetime`, `time` e `json` dão suporte a feedback de progresso, carimbos de tempo e serialização.

&emsp;Há um esqueleto de integração HTTP com a API por `requests`, configurado com `API_BASE_URL = "http://localhost:8000"` e uma verificação de saúde do serviço (`check_api_health()`). Quando a API não está disponível, a aplicação preserva o fluxo de uso por meio de predições simuladas (`mock_prediction()`), sem alterar a experiência do usuário.

&emsp;O estado entre interações é mantido em `st.session_state.results`, garantindo persistência dos resultados mesmo quando o usuário alterna entre abas. Os principais componentes do Streamlit empregados são `st.file_uploader`, `st.form` e `st.form_submit_button`, `st.dataframe`, `st.metric`, `st.spinner`, `st.progress` e `st.tabs`, que estruturam o envio, a validação, o processamento e a exibição.

### 5.2 Descrição das telas

&emsp;A interface é organizada em duas abas: “Input por CSV” e “Input manual da ART”. Em ambas, o topo da página apresenta o título “FraudBusters” e o subtítulo “Modelo Preditivo para identificar inconformidades e possíveis fraudes na emissão de ARTs”. Quando existem resultados em memória, uma seção de “Output” é renderizada ao final da página, comum às duas abas, com tabela de predições e métricas-resumo.

#### 5.2.1 Tela “Input por CSV”

&emsp;Esta tela viabiliza a análise em lote a partir de um arquivo CSV. O usuário encontra uma área de upload criada com `st.file_uploader`, configurada para aceitar apenas arquivos com extensão “.csv” e acompanhada de instruções de limite de tamanho. Enquanto nenhum arquivo é fornecido, permanece um espaço orientativo para arrastar e soltar.

&emsp;Após o envio, a aplicação confirma o nome do arquivo, exibe uma prévia das primeiras linhas com `st.dataframe(df.head())` e informa as quantidades de registros e colunas detectadas. Em seguida, o usuário aciona o botão “Analisar ARTs”, o que inicia um `st.spinner` e uma barra de progresso para indicar processamento. Na versão atual, os registros são lidos com `pandas.read_csv` e classificados por `mock_prediction(df)` até que a API definitiva seja conectada.

&emsp;Concluída a etapa, os resultados são gravados em `st.session_state.results` e a página é recarregada para mostrar o “Output”. A seção apresenta uma tabela com “NÚMERO DA ART”, “CREASP”, “CLASSIFICAÇÃO” (percentual) e “NÍVEL DE RISCO”. O nível de risco deriva do valor de probabilidade e é padronizado pela função `format_classification` em quatro categorias — Alto, Médio, Baixo e Mínimo. Abaixo da tabela, métricas sintetizam a contagem de registros por nível de risco. O código já prevê a geração do CSV de saída; o botão de download pode ser finalizado quando necessário.

<p align="center"><strong>Tela “Input por CSV” — estado vazio</strong></p>
<p align="center">
  <img src="../assets/img1-input-csv.png" alt="Input por CSV - estado vazio">
</p>
<p align="center"><em>Fonte: aplicação FraudBusters (frontend)</em></p>

<p align="center"><strong>Tela “Input por CSV” — arquivo carregado e pré-visualização</strong></p>
<p align="center">
  <img src="../assets/img2-input-csv.png" alt="Input por CSV - arquivo carregado e preview">
</p>
<p align="center"><em>Fonte: aplicação FraudBusters (frontend)</em></p>

<p align="center"><strong>Tela “Input por CSV” — resultados da análise e métricas</strong></p>
<p align="center">
  <img src="../assets/img3-input-csv.png" alt="Input por CSV - resultados da análise">
</p>
<p align="center"><em>Fonte: aplicação FraudBusters (frontend)</em></p>

#### 5.2.2 Tela “Input manual da ART”

&emsp;Esta tela atende ao cadastro e à análise individual de uma ART por meio de um formulário único, construído com `st.form("manual_input_form")` e dividido em seções temáticas. A seção do profissional coleta CREASP (número de registro), unidade regional, endereço, bairro, CEP, cidade e título do curso principal. A seção da empresa reúne número de registro no CREA-SP, unidade regional do endereço da empresa, endereço, bairro, CEP, cidade e UF. Em “Inputs adicionais”, são preenchidos a data de registro da ART, a descrição do tipo de ART, a descrição das atividades do profissional, o nome do contratante, a unidade regional do endereço da obra e uma primeira descrição do tipo de obra e serviço. Em “Inputs Obra”, são informados endereço, bairro, cidade, UF, CEP, data do status, descrição do status (Ativa, Baixada, Cancelada ou Em análise), observação e o número da ART.

&emsp;O envio ocorre pelo botão “Analisar ART Individual”. Há uma validação mínima que exige os campos CREASP e Número da ART; caso não estejam presentes, a aplicação exibe mensagem de erro. Quando a validação é satisfeita, a aplicação mostra um `st.spinner`, simula a classificação e cria um registro contendo “NUMERO_DA_ART”, “CREASP”, “CLASSIFICACAO” (percentual) e “RISCO”. Esse registro é anexado a `st.session_state.results`, e a mesma seção de “Output” da aba anterior passa a exibir a tabela consolidada e as métricas por nível de risco.

<p align="center"><strong>Tela “Input manual da ART” — seção profissional e empresa</strong></p>
<p align="center">
  <img src="../assets/img1-input-ART.png" alt="Input manual da ART - profissional e empresa">
</p>
<p align="center"><em>Fonte: aplicação FraudBusters (frontend)</em></p>

<p align="center"><strong>Tela “Input manual da ART” — seções adicionais e obra (formulário)</strong></p>
<p align="center">
  <img src="../assets/img2-input-ART.png" alt="Input manual da ART - inputs adicionais e obra">
</p>
<p align="center"><em>Fonte: aplicação FraudBusters (frontend)</em></p>

<p align="center"><strong>Tela “Input manual da ART” — formulário preenchido e resultados</strong></p>
<p align="center">
  <img src="../assets/img3-input-ART.png" alt="Input manual da ART - resultados da análise">
</p>
<p align="center"><em>Fonte: aplicação FraudBusters (frontend)</em></p>

### 5.3 Como rodar o frontend (execução local)

&emsp;Para executar localmente, é necessário ter Python 3.10 ou superior. O repositório já contém um arquivo `requirements.txt`, portanto recomenda-se criar um ambiente virtual, ativá-lo e instalar as dependências a partir desse arquivo. Em seguida, suba a API em um terminal e, em outro terminal, inicie o frontend.

Crie e ative um ambiente virtual e instale as dependências:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

Inicialize a API em um terminal dedicado (ajuste o caminho conforme a estrutura do projeto):

```bash
cd src
python .\main.py
```

Com a API em execução, abra um segundo terminal e inicie o frontend Streamlit:

```bash
cd .\src\frontend
streamlit run main.py
```

&emsp;Após iniciar as duas aplicações em terminais diferentes, acesse o frontend no navegador em `http://localhost:8501`. A partir daí, é possível testar a aba “Input por CSV” utilizando um arquivo de exemplo (por exemplo, `arquivo_reduzido.csv`) e a aba “Input manual da ART” preenchendo o formulário. Para aproximar o comportamento do modelo real, recomenda-se usar, no formulário, campos coerentes com uma linha típica da base de dados.

&emsp;Se a API estiver indisponível, o frontend mantém o fluxo de demonstração com predições simuladas. Quando a API estiver disponível, a integração substituirá a simulação sem necessidade de mudanças na interface.

<a id="60-wireframe"></a>

## 6. Atualização do Wireframe

&emsp;&emsp;Este tópico mostra as atualizações feitas em uma página do wireframe. Segue a baixo a atualização do Wireframe

### 6.1. Tela de Input Manual

<p align="center"><strong>Tela de Input Manual</strong></p>
<p align="center">
  <img src="https://res.cloudinary.com/djhunowev/image/upload/v1756930278/P%C3%A1gina_de_Input_Manual_eiklrc.png" alt="Wireframe">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;&emsp;A tela de input manual serve para validar uma única ART e foi pensada para os usuários que não teriam contato com o banco de dados para fazer upload do CSV. Além disso, os campos de input foram pensados de acordo com as informações presentes nas ARTs para evitar erros na análise. Neste sentido, a página inclui:

- Inputs Escritos: os inputs foram separados por "escopo" da informação com o intuito de facilitar o preenchimento, já que são muitos campos, o que pode sobrecarregar o usuário.S
- Inputs Interativos: algumas das caixas de preenchimentos são inputs que tem interações diferentes dos demais, como os de data, que ao clicar abrem um popup com um calendário interativo. Este tipo de input tira um pouco da sobrecarga do usuário durante o preenchimento dos campos.

## Referências

AGÊNCIA GOV. **Em dois anos, investimentos do Novo PAC atingem 53,7% do previsto até 2026**. Brasília, 10 abr. 2025. Disponível em: <https://agenciagov.ebc.com.br/noticias/202504/em-dois-anos-investimentos-do-novo-pac-atingem-53-7-do-previsto-ate-2026-1>. Acesso em: 4 set. 2025.

BANCO CENTRAL DO BRASIL. **Nota do Copom – Copom mantém a taxa Selic em 15,00% a.a.** Brasília, 30 jul. 2025. Disponível em: <https://www.bcb.gov.br/detalhenoticia/20779/nota>. Acesso em: 4 set. 2025.

IBGE. **IPCA fica em 0,26% em julho; acumulado de 12 meses é 5,23%**. Rio de Janeiro, 12 ago. 2025. Disponível em: <https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/44170-ipca-fica-em-0-26-em-julho>. Acesso em: 4 set. 2025.

ANPD — AUTORIDADE NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 15, de 24 de abril de 2024 (RCIS)**. Brasília, 24 abr. 2024. Disponível em: <https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-15-de-24-de-abril-de-2024-556243024>. Acesso em: 4 set. 2025.

CTIR GOV — CENTRO DE TRATAMENTO E RESPOSTA A INCIDENTES CIBERNÉTICOS DE GOVERNO. **CTIR Gov em números**. Brasília, 2025. Disponível em: <https://www.gov.br/ctir/pt-br/assuntos/ctir-gov-em-numeros>. Acesso em: 4 set. 2025.

RIO GRANDE DO SUL. **Um ano após enchente, Estado investe mais de R$ 2,8 bilhões na recuperação de estradas, pontes e hidrovias**. Porto Alegre, 29 abr. 2025. Disponível em: <https://estado.rs.gov.br/um-ano-apos-enchente-estado-investe-mais-de-r-2-8-bilhoes-na-recuperacao-de-estradas-pontes-e-hidrovias>. Acesso em: 4 set. 2025.

PLANALTO. **Lei nº 6.496, de 7 de dezembro de 1977 (Institui a ART)**. Brasília, 1977. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6496.htm>. Acesso em: 4 set. 2025.

CONFEA — CONSELHO FEDERAL DE ENGENHARIA E AGRONOMIA. **Resolução nº 1.137, de 31 de março de 2023 (ART e Acervos)**. Brasília, 2023. Disponível em: <https://www.confea.org.br/>. Acesso em: 4 set. 2025.

PLANALTO. **Lei nº 13.709, de 14 de agosto de 2018 (LGPD)**. Brasília, 2018. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 4 set. 2025.


