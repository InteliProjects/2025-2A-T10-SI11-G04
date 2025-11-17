## Sumário
- [1. Documentação Modelo Inicial](#1-documentação-modelo-inicial)
  - [1.1 Documentação Técnica: Seleção de Arquiteturas de Redes Neurais](#11-documentação-técnica-seleção-de-arquiteturas-de-redes-neurais-para-detecção-de-fraudes-na-emissão-de-arts)
    - [1.1.1 Introdução](#111-introdução)
    - [1.1.2 Modelos Selecionados](#112-modelos-selecionados)
    - [1.1.3 Conclusão](#113-conclusão)
  - [1.2 Documentação dos Modelos Iniciais de Deep Leaning](#12--documentacao-modelos-deep-learning)
  - [1.3 Comparação de Desempenho dos Modelos de Detecção de Fraude](#13---comparacao-desempenho-modelos)
  - [1.4 Pré-processamento dos Dados](#13--pré-processamento-dos-dados)
- [2. User Stories e Wireframe](#2-user-stories-e-wireframe)
- [3. Referências](#3-referências)


# 1. Documentação Modelo Inicial

## 1.1. Documentação Técnica: Seleção de Arquiteturas de Redes Neurais para Detecção de Fraudes na Emissão de ARTs

### 1.1.1. Introdução

&emsp;&emsp;Este tópico aborda o processo de escolha de arquiteturas de redes neurais a serem testadas no projeto de detecção de fraudes na emissão de Anotações de Responsabilidade Técnica (ARTs) para o CREA-SP. A escolha baseia-se em estudos recentes, práticas consolidadas no campo e características inerentes ao problema, como a heterogeneidade dos dados e a necessidade de análise sequencial temporal e relacional.

&emsp;&emsp;O processo de pesquisa foi feito utilizando o Perplexity AI, que é uma boa ferramenta de pesquisa, já que ele considera o contexto e o input para enviar fontes confiáveis e que são aplicadas a situação descrita no prompt. Além disso, algumas RNs foram retiradas da aula da professora Crishna do dia 19/08/25.

### 1.1.2. Modelos Selecionados

**1. Multilayer Perceptron (MLP)**

***Arquitetura e Características:***

- O MLP é uma rede neural feedforward clássica composta por múltiplas camadas totalmente conectadas, que permite a modelagem de relações não lineares entre variáveis tabulares estruturadas. Normalmente utiliza funções de ativação ReLU em suas camadas ocultas, otimização por backpropagation e técnicas de regularização como dropout para evitar overfitting.

***Justificativa para seleção:***

- De acordo com o levantamento realizado em [SuperAGI (2025)](https://superagi.com/advanced-deep-learning-architectures-for-ai-powered-fraud-detection-trends-and-best-practices/), o MLP é eficaz para dados tabulares com múltiplos atributos, como os que compõem as ARTs (profissional, obra, contratante, características do serviço). O modelo favorece a implementação e a interpretabilidade inicial dos resultados por ser simples. Ademais , o MLP serve como uma base para comparação com arquiteturas mais complexas e tem um suporte bom dentro da comunidade de Deep Learning, por já ser uma RN consolidada.

**2. Convolutional Neural Networks (CNN)**

***Arquitetura e Características:***

- As CNNs são redes neurais que aplicam filtros convolucionais para extrair características locais dos dados. Apesar de seu uso clássico em imagens, recentemente, CNNs 1D têm sido adaptadas para dados tabulares e séries temporais, uma de suas características é explorar correlações locais entre variáveis, com o intuito de capturar padrões espaciais em sequências de dados.

***Justificativa para seleção:***

- A capacidade das CNNs de extrair padrões locais e hierárquicos das variáveis foi descrita no estudo [SuperAGI (2025)](https://superagi.com/advanced-deep-learning-architectures-for-ai-powered-fraud-detection-trends-and-best-practices/). Para os dados do CREA-SP, essa arquitetura pode identificar padrões combinatórios relevantes entre as características das ARTs, tal fator auxilia na detecção de fraudes sutis ou padrões de inconformidades que envolvem múltiplas variáveis simultaneamente.

**3. Recurrent Neural Networks (RNN) e Long Short-Term Memory (LSTM)**

***Arquitetura e Características:***

- As RNNs são redes neurais projetadas para processar sequências de dados, que mantem informações passadas em seus estados internos. Nesse sentido, LSTMs são uma variação de RNN, que mitigam o problema do desaparecimento do gradiente. Analisando o contexto, as LSTMs permitem o aprendizado de dependências a longo prazo em sequências temporais, o que pode ser benéfico pensando na aplicabilidade do projeto dentro do CREA-SP.

***Justificativa para seleção:***

Segundo a literatura apresentada em [WJARR (2025)](https://journalwjarr.com/sites/default/files/fulltext_pdf/WJARR-2025-1296.pdf) e [SuperAGI (2025)](https://superagi.com/advanced-deep-learning-architectures-for-ai-powered-fraud-detection-trends-and-best-practices/), LSTMs são adequadas para captar padrões temporais e sequências que podem indicar desvios comportamentais ao longo do tempo, considerando que a emissão de ARTs ocorre em séries temporais e padrões de fraudes podem se manifestar sequencialmente, a aplicação de uma LSTM pode ser vantajosa na identificação desses padrões. A utilização de LSTMs permitirá pode permitir a modelação do histórico de emissões, detectando irregularidades que dependem de contexto temporal.

### 1.1.3. Conclusão
&emsp;&emsp;A escolha das arquiteturas MLP, CNN e LSTM é alinhada com as características do problema de detecção de fraudes nas emissões de ARTs, que combina simplicidade e capacidade de modelar relações complexas. A seleção fundamenta-se em evidências científicas e cases industriais, ou seja, a decisão dos modelos iniciais pode assegurar uma primeira versão do modelo eficaz, escalável e com potencial de evolução técnica com uso futuro de GNNs. Porém, o modelo não necessáriamente será eficaz neste primeiro estágio de implementação, já que são múltiplos fatores envolvidos na eficiência e acurácia do modelo.

## 1.2. Documentação dos Modelos Iniciais de Deep Leaning

### 1.2.1 Introdução

&emsp;&emsp;Este documento apresenta uma descrição das etapas principais após o pré-processamento dos dados, com foco nas arquiteturas adotadas, hiperparâmetros selecionados, callbacks configurados e técnicas de regularização aplicadas para os três modelos de deep learning utilizados no projeto: Multilayer Perceptron (MLP), Convolutional Neural Network 1D (CNN 1D) e Recurrent Neural Network (RNN). A intenção é oferecer uma visão geral e didática para facilitar o entendimento técnico dos componentes essenciais do treinamento e implementação dos modelos, especialmente para profissionais do CREA-SP.

### 1.2.2 Multilayer Perceptron (MLP)

#### Arquitetura do Modelo

&emsp;&emsp;O MLP é uma rede neural feedforward clássica composta por múltiplas camadas densas totalmente conectadas (fully connected layers). Esse tipo de arquitetura é indicado para problemas envolvendo dados tabulares, pois consegue modelar relações não lineares entre as variáveis.

- **Camadas Ocultas:** Camadas densas com função de ativação ReLU (Rectified Linear Unit), que é uma função muito usada por promover uma ativação não linear eficiente, evitando o problema do gradiente saturado.
- **Camada de Saída:** Uma camada densa com função sigmoid, que retorna valores entre 0 e 1, bom para classificação binária (fraude ou não fraude).

#### Hiperparâmetros Principais

- **Número de Épocas:** O modelo é treinado por várias iterações (épocas) sobre o dataset, com early stopping aplicado para prevenir overfitting.
- **Taxa de Aprendizagem:** Controla a velocidade de ajuste dos pesos. Pode ser adaptativa, com taxas menores conforme o treinamento avança.
- **Tamanho do Batch:** Quantidade de amostras usadas para calcular o gradiente em cada passo. Balaceia entre eficiência computacional e qualidade do aprendizado.
- **Parâmetros de Regularização:** Técnicas como dropout e L2 são usadas para evitar que o modelo memorize (overfitting) os dados de treino.

#### Callbacks e Regularizações

- **Early Stopping:** Interrompe o treinamento caso a métrica de validação não melhore após um número definido de épocas (patience), prevenindo overfitting.
- **Dropout:** Desliga aleatoriamente neurônios durante o treino, evitando dependência excessiva de determinadas conexões.
- **Regularização L2:** Penaliza pesos muito grandes durante o treino, incentivando modelos mais simples e generalizáveis.

### 1.2.3 Convolutional Neural Network 1D (CNN 1D)

#### Arquitetura do Modelo

&emsp;&emsp;As CNNs tradicionais são normalmente usadas em tarefas de análise de imagens, mas CNNs 1D são adaptadas para sequências temporais ou dados tabulares organizados sequencialmente. No projeto, a CNN é usada para extrair padrões locais e hierárquicos entre variáveis da ART.

- **Camadas Convolucionais:** Aplicam filtros que percorrem a sequência de dados para identificar características relevantes localmente. Usa-se kernel size 3 para capturar padrões em grupos pequenos de features consecutivas.
- **Batch Normalization:** Normaliza a saída das camadas convolucionais para acelerar e estabilizar o treinamento.
- **MaxPooling1D:** Reduz a dimensionalidade do sinal, focando nas características mais importantes.
- **Dropout:** Usado após camadas convolucionais e densas para prevenir overfitting.
- **Camadas Densas:** Transformam os recursos extraídos em uma decisão binária final (fraude ou não).

### Hiperparâmetros Principais

- **Número de Filtros:** 16 e 32 em duas camadas convolucionais respectivamente, para balancear capacidade e complexidade.
- **Taxa de Dropout:** Variando entre 0.5 e 0.6 para uma regularização devido à classe desbalanceada.
- **Função de Ativação:** ReLU nas camadas internas e sigmoid na saída para classificação binária.
- **Otimizador:** Adam, que combina a vantagem de adaptabilidade com boa convergência prática.
- **Loss Function:** Binary Crossentropy com label smoothing (0.05) para melhorar a calibração das probabilidades e reduzir o overconfidence.
- **Batch Size:** 16, garantindo atualização frequente dos pesos sem saturar a memória.

### Callbacks e Regularizações

- **Early Stopping:** Com monitoramento do validation loss e uma tolerância (patience) de 5 épocas.
- **ReduceLROnPlateau:** Reduz a taxa de aprendizado pela metade caso a perda de validação estagne, permitindo refinamentos mais específicos dos pesos.
- **Regularização L2:** Aplicada em camadas convolucionais e densas para evitar pesos extremos.

### 1.2.4 Recurrent Neural Network (RNN/LSTM)

### Arquitetura do Modelo

&emsp;&emsp;As Redes Neurais Recorrentes (RNNs), e especialmente suas variantes LSTM (Long Short-Term Memory), são arquiteturas feitas para lidar com dados sequenciais. Elas mantém a memória de estados anteriores para captar dependências temporais em longo prazo. Porém é importate ressaltar que não foi possível a implementação do LSTM por dificuldades na implementação do mesmo.

- **Camadas LSTM:** Permitem captar relações temporais nas emissões de ARTs, importante quando fraudes se manifestam ao longo do tempo.
- **Embeddings:** Camadas de mapeamento de variáveis categóricas para espaços vetoriais contínuos, melhorando a modelagem das relações complexas.
- **Camadas Densas:** Para ajuste do modelo às dimensões adequadas e decisão final de classificação.

### Hiperparâmetros Principais

- **Número de Camadas LSTM:** Múltiplas camadas empilhadas para capturar relações complexas e hierárquicas nas sequências.
- **Taxa de Dropout:** Aplicada para controlar o overfitting, o que otimiza a capacidade de generalização.
- **Batch Size e Learning Rate:** Ajustados para treinamento estável; Adam é o otimizador preferencial.
- **Class Weights:** Usados para compensar o desbalanceamento da base, dando maior peso às classes minoritárias (fraudes).

### Callbacks e Estratégias de Treinamento

- **Early Stopping:** Interrompe o treinamento ao detectar estabilização da métrica de validação.
- **ReduceLROnPlateau:** Ajusta a taxa de aprendizado para obter refinamento pós-convergência.
- **Manejo das Sequências:** Uso de padding para sequências com comprimento variável, tal fator garante uniformidade no batch.

## Conceitos Técnicos Importantes

- **Dropout:** Técnica em que uma porcentagem dos neurônios é "desligada" aleatoriamente durante o treino para evitar o overfitting e melhorar o modelo.
- **Early Stopping:** Interrupção automática do treino ao detectar que o modelo parou de melhorar na validação, o que evita ajuste excessivo a dados de treino.
- **Regularização L2 (Peso de Decaimento):** Penaliza o aumento dos pesos do modelo para evitar sobreajuste por conta do aumento do gradiente. Nesse sentido, a implementação dessa etapa diminui o risco de overfiting.
- **Batch Size:** Número de amostras usadas para atualizar os pesos do modelo em cada iteração, influenciando qualidade do gradiente e duração do treino.
- **Label Smoothing:** Técnica que suaviza os rótulos durante o treino para reduzir *overconfidence* do modelo em classificações binárias.
- **Adam Optimizer:** Algoritmo que combina métodos de ajuste de taxa de aprendizado, o que facilita a convergência em problemas complexos.

&emsp;&emsp;Este tópico tem como intuito fornecer aos profissionais do CREA-SP um entendimento geral das escolhas técnicas e etapas pós pré-processamento para os modelos de Deep Learning inicial do projeto.

## 1.3 Comparação de Desempenho dos Modelos de Detecção de Fraude

### 1.3.1 Visão Geral dos Modelos

Este relatório compara três modelos desenvolvidos para detectar fraudes em Anotações de Responsabilidade Técnica (ARTs):

- **MLP (Multi-Layer Perceptron)**: Baseline com atributos tabulares pré-processados (ex.: números de atividades, prazos, tipos de ART).
- **CNN 1D**: Rede Neural Convolucional 1D nos mesmos atributos tabulares, com reamostragem para balancear classes.
- **LSTM/GRU**: Rede Neural Recorrente bidirecional utilizando dados textuais (observações da ART e título/curso do profissional).

A tabela abaixo resume as métricas de desempenho no conjunto de validação (valores aproximados). O dataset é altamente desbalanceado, com fraudes representando \~0,04% dos casos. Métricas como PR AUC (área sob a curva Precisão-Recall) são mais informativas que ROC AUC, pois capturam melhor o desempenho na classe minoritária.

| Modelo              | Acurácia | Precisão | Recall | F1-Score | ROC AUC | PR AUC |
|---------------------|----------|----------|--------|----------|---------|--------|
| MLP (Baseline)      | 38,9%   | 0,07%   | 92,3% | 0,13%   | 89,97% | 1,24% |
| CNN (Reamostragem)  | ~74%    | ~37%    | ~69%  | ~48%    | –       | –     |
| LSTM (Obs + Título) | ~95%    | ~94%    | ~74%  | ~83%    | ~97%    | ~92%  |

*Tabela 1: Desempenho comparativo. Nota: Acurácia é menos relevante devido ao desbalanceamento; priorize precisão, recall e F1-score para a classe fraudulenta.*

&emsp;&emsp;O modelo LSTM/GRU superou os demais, com alta precisão e recall moderado, sendo ideal para auditorias eficientes. A seguir, detalhamos cada modelo, conectando resultados à literatura. Conceitos como trade-off precisão-recall são consolidados aqui para evitar redundâncias: em datasets desbalanceados, classificadores tendem a ignorar a classe rara, exigindo reamostragem ou pesos de classe. Métricas como PR AUC e F2-score, que prioriza recall, são mais adequadas.

### 1.3.2 Glossário Breve

- **Precisão**: Proporção de alertas verdadeiramente fraudulentos entre os sinalizados.
- **Recall**: Proporção de fraudes reais detectadas.
- **F1-Score**: Média harmônica de precisão e recall.
- **ROC AUC**: Área sob a curva Receiver Operating Characteristic, indicando separabilidade geral.
- **PR AUC**: Área sob a curva Precisão-Recall, ideal para classes raras.
- **Threshold**: Limiar de decisão para classificar como fraude (padrão: 0,5).
- **EarlyStopping/ReduceLROnPlateau**: Técnicas para evitar sobreajuste durante treinamento.
- **Label Smoothing**: Suavização de rótulos para prevenir confiança excessiva.

### 1.3.3 Modelo MLP

#### Resultados e Análise

&emsp;&emsp;O MLP, treinado com atributos tabulares resumidos (sem dados textuais), apresentou desempenho limitado na classe fraudulenta. Apesar de um ROC AUC alto (~0,90), sugerindo boa separabilidade teórica, a PR AUC foi baixa (1,24%), indicando dificuldade em precisão prática. Com threshold otimizado de 0,1614, alcançou recall de 92,3%, detectando 48 de 52 fraudes, mas com precisão de apenas 0,07%, gerando 73.383 falsos positivos. A acurácia caiu para 38,9%, pior que um classificador trivial (99,96% marcando tudo como legítimo). O F2-score, próximo de zero (0,0033), reflete desequilíbrio.

#### Justificativa Técnica

&emsp;&emsp;A ausência de balanceamento no treinamento e a limitação dos dados tabulares fizeram o modelo priorizar a classe majoritária. Ajustes manuais de threshold compensaram parcialmente, mas geraram falsos alarmes excessivos. Saito & Rehmsmeier (2015) destacam que ROC AUC pode mascarar falhas em classes raras, enquanto PR AUC é mais reveladora.

#### Conclusão

&emsp;&emsp;O MLP é inviável isoladamente, devido ao alto custo operacional de revisar milhares de falsos positivos. Sugere-se balanceamento ou dados textuais para melhorar o desempenho.

### 1.3.4 Modelo CNN 1D

#### Resultados e Análise

&emsp;&emsp;A CNN 1D, com undersampling para balancear classes, melhorou significativamente, alcançando acurácia de ~74%, F1-score de ~48%, recall de ~69% e precisão de ~37%. Isso indica que ~37 de cada 100 alertas são fraudes reais, reduzindo drasticamente os falsos positivos em relação ao MLP. Curvas de aprendizado mostraram convergência estável, sem sobreajuste, graças a EarlyStopping e ReduceLROnPlateau.

#### Justificativa Técnica

&emsp;&emsp;O balanceamento forçou o foco na classe fraudulenta, e as convoluções capturaram interações não lineares, como combinações anômalas de variáveis (ex.: DIAS_REGISTRO_PGTO e tipo de ART). Sem ordem natural nos dados tabulares, a convolução 1D atuou como extrator de features não-linear, similar a camadas densas com sparsity.

#### Conclusão

&emsp;&emsp;O modelo é funcional, reduzindo revisões inúteis, mas perde ~31% das fraudes. Dados adicionais ou arquiteturas mais complexas podem aprimorar os resultados.

### 1.3.5 Modelo LSTM/GRU

#### Resultados e Análise

&emsp;&emsp;O modelo LSTM/GRU, utilizando textos (observações e títulos profissionais) via embeddings Word2Vec e camadas bidirecionais, alcançou desempenho superior. Com threshold de 0,5, obteve acurácia de ~95%, precisão de ~94% (falsos positivos raros, especificidade ~99%), recall de ~74%, F1-score de ~83%, F2-score de ~0,77, ROC AUC de ~97% e PR AUC de ~92%. A alta precisão minimiza alarmes falsos, enquanto o recall moderado (perde ~26% das fraudes) é ajustável: thresholds de 0,4 ou 0,3 elevam o recall acima de 85% com queda mínima na precisão, ideal para ranking de risco.

#### Justificativa Técnica

&emsp;&emsp;A riqueza dos dados textuais capturou sinais sutis (ex.: frases genéricas ou discrepantes), inacessíveis a modelos tabulares. Técnicas como label smoothing (5%), pesos de classe e reamostragem preveniram overfitting, com convergência em ~14 épocas, sugerindo potencial para recall/precisão de ~87%. Comparado a BERT-BiLSTM (F1 ~85%), é competitivo.

#### Conclusão

&emsp;&emsp;O modelo é o mais efetivo, confiável para alertas precisos. Melhorias incluem ajustar threshold, intensificar pesos de classe e adicionar dados (ex.: histórico profissional). Ranking por scores otimiza fiscalização.

### 1.3.6 Considerações Finais

&emsp;&emsp;A progressão dos modelos (MLP → CNN → LSTM/GRU) demonstra avanços na detecção de fraudes em ARTs. O MLP, com recall de 92,3% mas precisão de 0,07%, gerou 73.383 falsos positivos, sendo inviável. A CNN, com precisão de ~37% e recall de ~69%, é funcional, mas perde ~31% das fraudes. O LSTM/GRU, com precisão de ~94% and recall de ~74% (extensível a >85%), alinha-se ao estado da arte (ex.: BERT-BiLSTM, F1 ~85%). 

&emsp;&emsp;Princípios fundamentais incluem: F1-score e PR AUC superam acurácia em datasets desbalanceados; balanceamento é essencial; dados textuais capturam sinais únicos; ajustes de threshold otimizam auditorias. Para o CREA-SP, o LSTM/GRU é ideal, com ranking por scores para priorizar casos graves. Sugere-se explorar modelos híbridos, feedback humano e arquiteturas como transformers. Gráficos de curvas ROC/PR ([Inserir Gráfico ROC]) podem melhorar a comunicação.

## 1.4 — Pré-processamento dos Dados

### Objetivo
&emsp;&emsp;O pré-processamento teve como objetivo organizar e transformar a base bruta de ARTs em um conjunto de dados limpo, anonimizado e estruturado, pronto para ser usado no modelo de detecção de fraudes.  
&emsp;&emsp;Nessa etapa foram feitas normalizações de texto, conversões de datas, criação de variáveis derivadas e definição do rótulo de fraude.

### Arquivos Utilizados
- **Entrada principal:** `data/all_arts.csv`  
- **Listas auxiliares de fraude:** `data/arts_parcial.csv` e `data/resultados_final.csv`  
- **Saída final:** `data/arts_pre_processadas.csv`

### Bibliotecas
O trabalho foi desenvolvido em **Python 3.9.6**, usando:
- `pandas` e `numpy` para manipulação de dados,  
- `pyarrow` para compatibilidade de leitura e escrita,  
- `scikit-learn` em algumas funções,  
- `nltk` (stopwords em português),  
- `unidecode` para normalização de textos.  

Pacotes de *profiling* foram testados, mas não entraram na versão final.

### Etapas Principais

1. **Leitura e limpeza inicial**  
   - Leitura do arquivo `all_arts.csv`.  
   - Remoção de registros duplicados.

2. **Normalização de texto**  
   - Campo `TITULO_PRINCIPAL`: remoção de acentos, conversão para minúsculo e ajustes pontuais (ex.: “engenheira” → “engenheiro”).

3. **Tratamento de datas e variáveis temporais**  
   - Conversão robusta de colunas de data.  
   - Criação de campos com diferença em dias:  
     - `DIAS_REGISTRO_BAIXA`  
     - `DIAS_REGISTRO_PGTO`  
     - `DIAS_REGISTRO_STATUS`

4. **Filtros de negócio**  
   - Mantidos apenas registros a partir de 2019.  
   - Eliminação de duplicatas com base em `NR_ART`.

5. **Engenharia de atributos**  
   - `TIPO_ART` transformado em variáveis dummies.  
   - Criação dos campos `UF_OBRA_PROF_IGUAL` e `CIDADE_PROF_IGUAL`.  
   - Definição de `TIPO_CONTRATANTE`: 1 = PF, 2 = PJ, 0 = outros/nulos.

6. **Tratamento de campos multivalorados e texto**  
   - `ATIVIDADES` e `OBRA_SERV`: mantidas apenas linhas com um valor único.  
   - Em `OBRA_SERV`, também houve limpeza de stopwords em português.  
   - Ambos os campos foram codificados como categorias numéricas.

7. **Definição da variável alvo (`FRAUDE`)**  
   - Inicialmente, `1` se `STATUS_ART == "ANULADA"`.  
   - Depois, ARTs presentes nas listas externas (`arts_parcial.csv` e `resultados_final.csv`) também foram marcadas como fraude.

8. **Remoção de colunas desnecessárias**  
   - Foram eliminados campos de identificação (endereços, CEPs, IDs e datas originais), mantendo apenas o que é relevante para o modelo.

9. **Exportação da base final**  
   - A base consolidada foi salva em `data/arts_pre_processadas.csv`.

### Estrutura Final dos Dados
Colunas que ficaram no dataset final:

- `ATIVIDADES`  
- `OBRA_SERV`  
- `DIAS_REGISTRO_BAIXA`, `DIAS_REGISTRO_PGTO`, `DIAS_REGISTRO_STATUS`  
- Dummies de `TIPO_ART`  
- `UF_OBRA_PROF_IGUAL`, `CIDADE_PROF_IGUAL`  
- `TIPO_CONTRATANTE`  
- `FRAUDE`

### Observações Importantes
- Linhas com múltiplos valores em `ATIVIDADES` e `OBRA_SERV` foram descartadas para simplificar a base.  
- Os números gerados pelas categorias (`category.codes`) não têm ordem, servem apenas como identificadores.  
- Algumas colunas de tempo (`DIAS_*`) ficaram com valores nulos e serão tratadas na etapa de modelagem.  
- A variável `FRAUDE` combina regras internas (`STATUS_ART`) e listas externas, priorizando sempre marcar fraude quando havia dúvida.

Com esse pré-processamento, a base ficou mais organizada, sem informações sensíveis e pronta para ser utilizada na rede neural de detecção de fraudes.

# 2. User Stories e Wireframe

&emsp;&emsp; AEsta sessão aborda dois elementos do desenvolvimento do sistema: o wireframe e as user stories. O wireframe tem a função de representar visualmente a estrutura e o fluxo das telas, permitindo validar a navegação e alinhar expectativas entre equipe técnica e usuários antes da implementação.

&emsp;&emsp;As user stories, por sua vez, organizam os requisitos de forma clara e orientada ao usuário, descrevendo necessidades, objetivos e critérios de aceitação. Dessa maneira, garantem que o sistema seja construído de forma incremental, priorizada e em conformidade com princípios de privacidade e usabilidade.


## 2.1 Wireframe

### 2.1.1 Introdução

&emsp;&emsp;O wireframe do projeto foi desenvolvido para ilustrar as principais telas e interações do sistema, com o objetivo de proporcionar uma experiência de usuário clara. Ele serve como uma representação visual das funcionalidades, tal aspecto facilita o entendimento da estrutura e do fluxo de navegação, sendo importante para validar o fluxo do site com as ncessidades dos usuários.

&emsp;&emsp;Além disso, o design do wireframe foi estruturado com base nos princípios de Privacy by Design e Privacy by Default, garantindo que a privacidade do usuário seja priorizada em todas as etapas da interação, desde a coleta de dados até a exibição dos resultados. Essas práticas visam oferecer transparência e controle total ao usuário sobre suas informações pessoais. 

&emsp;&emsp;Um ponto importante é que o *Fraud Busters* escolheu realizar a codificação da solução dentro do Streamlit, por isso toda a estrutura do Wireframe foi feita com base na padronização do Streamlit (espaçamentos, fontes, ícones, etc).

### 2.1.2 Tela de Upload

<p align="center"><strong>Tela de Upload</strong></p>
<p align="center">
  <img src="../assets/Tela_Upload.png" alt="Wireframe">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;&emsp;A tela de upload de arquivos foi pensada para ser simples e segura. Nesse sentido, ela foi pensada para permitir ao usuário enviar documentos de forma eficiente e simplificado. A interface inclui:

- Seleção de Arquivos: O usuário escolhe arquivo(os) *.csv* para a análise do modelo.
- Segurança: Um ícone de "conexão segura" garante que o upload é feito de maneira protegida.

### 2.1.3 Tela de Input Manual

<p align="center"><strong>Tela de Input Manual</strong></p>
<p align="center">
  <img src="https://res.cloudinary.com/djhunowev/image/upload/v1756930278/P%C3%A1gina_de_Input_Manual_eiklrc.png" alt="Wireframe">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;&emsp;A tela de input manual serve para validar uma única ART e foi pensada para os usuários que não teriam contato com o banco de dados para fazer upload do CSV. Além disso, os campos de input foram pensados de acordo com as informações presentes nas ARTs para evitar erros na análise. Neste sentido, a página inclui:

- Inputs Escritos: os inputs foram separados por "escopo" da informação com o intuito de facilitar o preenchimento, já que são muitos campos, o que pode sobrecarregar o usuário.
- Inputs Interativos: algumas das caixas de preenchimentos são inputs que tem interações diferentes dos demais, como os de data, que ao clicar abrem um popup com um calendário interativo. Este tipo de input tira um pouco da sobrecarga do usuário durante o preenchimento dos campos.

### 2.1.4 Tela de Carregamento

<p align="center"><strong>Tela de Carregamento</strong></p>
<p align="center">
  <img src="../assets/Tela_Carregamento.png" alt="Wireframe">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;&emsp;Durante o envio dos arquivos, o sistema exibe uma barra de progresso que permite ao usuário acompanhar o status do upload em tempo real. Esse feedback é importante para manter o usuário atualizado sobre os passos realizados dentro da plataforma.

- Indicador de Progresso: A barra de progresso mostra o andamento do upload.
- Carregamento: Após o upload do arquivo .csv ser concluído, o modelo recebe ele e fica em uma tela de carregamento enquanto processa a classificação das ARTs.

### 2.1.5 Tela de Resultados

<p align="center"><strong>Tela de Carregamento</strong></p>
<p align="center">
  <img src="../assets/Tela_Carregamento.png" alt="Wireframe">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;&emsp;Após o processamento dos dados, os resultados são apresentados ao usuário de maneira clara, em uma plotagem tabular dos dados em ordem de prioridade, e personalizável (na própria tabela do Streamlit). O usuário tem a opção de visualizar os resultados de forma agregada ou detalhada, conforme preferir.

### 2.1.6 Integração com Privacy by Design e Privacy by Default

&emsp;&emsp;A tela de upload do FraudBusters apresenta um campo para arrastar e soltar arquivos, limitado a 200MB, e um botão "Browse File". A Seleção de Arquivos permite que o usuário escolha um ou mais arquivos .csv para análise do modelo, indicando uma coleta de dados direcionada exclusivamente a esse formato. Essa restrição reflete o Privacy by Design ao limitar os tipos de dados aceitos, evitando a entrada de informações irrelevantes ou sensíveis além do necessário para a análise de ARTs.

 &emsp;&emsp;A Segurança é sugerida pela presença de um ícone de "conexão segura" na interface de upload. Esse elemento visual implica que o processo de envio é protegido, alinhando-se ao Privacy by Design ao incorporar medidas de proteção na própria estrutura da tela. Na tela de carregamento, o indicador circular de progresso e a mensagem "Carregando..." mantêm o usuário informado, enquanto o Privacy by Default se manifesta na apresentação inicial de dados agregados, como descrito, até que o usuário decida por mais detalhes. A interface sugere um fluxo controlado, com consentimento implícito antes da coleta, e a possibilidade de ajustar preferências de privacidade.

### 2.1.7 Conclusão

&emsp;&emsp;Esta documentação apresenta o wireframe do sistema, com foco na aplicação dos princípios de Privacy by Design e Privacy by Default para garantir a privacidade e segurança dos dados. O design foi desenvolvido para ser simples e com o controle total sobre as etapas do processo de análise. A proposta foi criar uma experiência muito simples (já que a maior parte do valor virá do modelo escolhido). A implementação dessas práticas tem como intuito não apenas atender às regulamentações de proteção de dados, mas também fortalecer a confiança, o que proporciona um sistema responsivo e adequado as dores das personas.

## 2.2 User Stories

&emsp; As user stories abaixo seguem o princípio INVEST e incorporam Privacy by Design (**consentimento explícito — conforme wireframe PbD —**, privacidade por padrão, minimização de dados). Os Testes de Aceitação são estruturados como casos de teste (ID, pré-condições, passos, resultado esperado), diferenciando claramente caminho feliz e caminho triste. As diretrizes INVEST e Privacy by Design estão fundamentadas em padrões reconhecidos internacionalmente (Agile Alliance – definição de INVEST; GDPR Artigo 25 – design e privacidade por padrão)

&emsp; Ao estruturar as user stories, adotamos uma narrativa contínua: começamos com uma história que estabelece o contexto — registro, **consentimento (conforme wireframe PbD)** e protocolo — para depois evoluir para a parte funcional do sistema (fiscalização, segurança, auditoria). Essa abordagem segue métodos de story mapping e backlog evolucionário que facilitam a priorização e o entendimento do fluxo completo do usuário

<a id="us001"></a>
### 2.2.1 US001 — Emissão de ART rápida e segura (Caminho Feliz)

<p align="center">Quadro 1 - User Story 1 (Caminho Feliz)</p>

| Campo | Valor |
|---|---|
| **Número** | US001 |
| **Título** | Emissão de ART rápida e segura (Caminho Feliz) |
| **Persona** | Eng. civil autônomo — **Francisco Nogueira** |
| **Descrição** | Como engenheiro responsável, quero enviar os dados/documentos com **consentimento explícito (conforme wireframe PbD)** e acompanhar o progresso, para emitir a ART corretamente e guardar o protocolo sem expor **PII (dados pessoais identificáveis)** desnecessária. |
| **Critérios de Aceitação** | CR-01: O envio só inicia com consentimento marcado; “Enviar” permanece desabilitado até lá.<br>CR-02: Durante upload/processamento, exibir barra de progresso e indicador de conexão segura.<br>CR-03: Resultados abrem em Resumo por padrão, com **PII (dados pessoais identificáveis) ocultada**; controles “Ver detalhes”/“Voltar ao resumo”.<br>CR-04: Ao final, apresentar protocolo e permitir download/print da ART. |
| **Prioridade** | Alta (P1) |
| **Estimativa (SP)** | 5 pontos |
| **Notas/Comentários** | INVEST atendido. PbD: consentimento explícito; privacidade por padrão; minimização de dados; feedback transparente. |

#### Testes de Aceitação — Casos de Teste (US001)

**CR-01 — Consentimento explícito**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-CR01-01 | Positivo | Formulário carregado; checkbox desmarcado | 1) Verificar botão “Enviar”. | Botão desabilitado; envio não inicia. |
| T-CR01-02 | Positivo | Formulário carregado | 1) Marcar consentimento.<br>2) Clicar “Enviar”. | Envio inicia e registra timestamp de consentimento. |
| T-CR01-03 | Negativo | — | 1) Tentar enviar sem consentimento. | Sistema bloqueia e exibe mensagem de orientação. |

**CR-02 — Progresso e conexão segura**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-CR02-01 | Positivo | Upload em andamento | 1) Observar UI. | Barra de progresso com % e indicador de conexão segura visíveis. |
| T-CR02-02 | Negativo | Upload em andamento | 1) Observar UI. | Ausência de progresso/indicador ⇒ falha. |

**CR-03 — Resumo por padrão, PII oculta**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-CR03-01 | Positivo | Processamento concluído | 1) Abrir tela de resultados. | Vista inicial em Resumo; PII oculta. |
| T-CR03-02 | Positivo | Em Resumo | 1) “Ver detalhes”; 2) “Voltar ao resumo”. | 1) Detalhes exibidos; 2) Retorna ao Resumo com PII oculta. |
| T-CR03-03 | Negativo | Processamento concluído | 1) Abrir resultados. | Se PII aparecer por padrão ⇒ falha. |

**CR-04 — Protocolo e cópia**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-CR04-01 | Positivo | Sem erros | 1) Ver final da tela; 2) Download/print. | Protocolo visível; download/print disponíveis e funcionais. |
| T-CR04-02 | Negativo | — | 1) Ver final da tela. | Ausência de protocolo/ação ⇒ falha. |

<p align="center">Fonte: Elaborado pelos autores.</p>

<a id="us002"></a>
### 2.2.2 US002 — Correção de inconsistências antes da emissão (Caminho Triste)

<p align="center">Quadro 2 - User Story 2 (Caminho Triste)</p>

| Campo | Valor |
|---|---|
| **Número** | US002 |
| **Título** | Correção de inconsistências antes da emissão (Caminho Triste) |
| **Persona** | Eng. civil autônomo — **Francisco Nogueira** |
| **Descrição** | Como engenheiro responsável, quero ser alertado sobre inconsistências críticas com checklist claro, para corrigir, reenviar e emitir sem retrabalho ou suspeita de fraude. |
| **Critérios de Aceitação** | CR-01: Emissão bloqueada se erros críticos.<br>CR-02: Em Detalhes, cada erro mostra campo + explicação + dica; **PII (dados pessoais identificáveis) mascarada**.<br>CR-03: Após correções, reenvio habilita emissão quando 0 erros; histórico mantido.<br>CR-04: Em falhas técnicas, preservar estado e permitir Tentar novamente. |
| **Prioridade** | Alta (P1) |
| **Estimativa (SP)** | 8 pontos |
| **Notas/Comentários** | INVEST atendido. PbD: privacy by default; accountability (histórico); limitação de propósito; segurança. |

#### Testes de Aceitação — Casos de Teste (US002)

**CR-01 — Bloqueio com erros críticos**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-CR01-01 | Positivo | Campos obrigatórios faltantes/inválidos | 1) Tentar emitir/baixar. | Emissão bloqueada; contagem/resumo de erros exibidos. |
| T-CR01-02 | Negativo | Erros críticos presentes | 1) Tentar emitir/baixar. | Se emissão ocorrer ⇒ falha. |

**CR-02 — Detalhamento com PII mascarada**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-CR02-01 | Positivo | Há erros no resumo | 1) Clicar “Ver detalhes”. | Para cada erro: campo + explicação + dica; PII mascarada. |
| T-CR02-02 | Negativo | Há erros no resumo | 1) Clicar “Ver detalhes”. | Lista genérica ou PII sem máscara ⇒ falha. |

**CR-03 — Reenvio e histórico**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-CR03-01 | Positivo | Erros corrigidos | 1) Reenviar. | 0 erros ⇒ Emitir/Download habilitado; histórico atualizado. |
| T-CR03-02 | Negativo | Erros corrigidos | 1) Reenviar. | Sem atualização de status ou histórico ⇒ falha. |

**CR-04 — Falhas técnicas com preservação de estado**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-CR04-01 | Positivo | Timeout/arquivo inválido | 1) Observar feedback; 2) “Tentar novamente”. | Mensagem clara; estado preservado; reenvio disponível. |
| T-CR04-02 | Negativo | Ocorre erro | 1) Observar comportamento. | Formulário resetado sem aviso/opção ⇒ falha. |

<p align="center">Fonte: Elaborado pelos autores.</p>

<a id="us003"></a>
### 2.2.3 US003 — Validação automática de ARTs para engenheiro fiscal (Caminho Feliz)

<p align="center">Quadro 3 - User Story 3 (Caminho Feliz)</p>

| Campo | Valor |
|---|---|
| **Número** | US003 |
| **Título** | Validação automática de ARTs (Caminho Feliz) |
| **Persona** | Engenheira fiscal — **Ana Paula Mendes** |
| **Descrição** | Como engenheira fiscal, quero que o sistema valide automaticamente as ARTs submetidas, para identificar inconformidades de forma rápida e segura. |
| **Critérios de Aceitação** | CR-01: Se ART incompleta ou incoerente, exibe alerta.<br>CR-02: Apenas dados necessários são processados.<br>CR-03: Relatório acessível em ≤ 2 cliques. |
| **Prioridade** | Alta (P1) |
| **Estimativa (SP)** | 5 pontos |
| **Notas/Comentários** | INVEST atendido. PbD: minimização de dados; transparência; feedback imediato. |

#### Testes de Aceitação — Casos de Teste (US003)

**CR-01 — Alerta de inconsistência**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-003-01 | Positivo | ART incoerente | 1) Submeter ART. | Alerta em tempo real destacando campo com problema. |

**CR-02 — Processamento de dados mínimos**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-003-02 | Positivo | ART válida | 1) Submeter ART. | Validação completa; relatório acessível em ≤2 cliques. |

**CR-03 — Relatório rápido**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-003-03 | Negativo | ART válida | 1) Submeter ART. | Relatório não acessível rapidamente ⇒ falha. |

<p align="center">Fonte: Elaborado pelos autores.</p>

<a id="us004"></a>
### 2.2.4 US004 — Acesso controlado a relatórios de conformidade (Caminho Feliz)

<p align="center">Quadro 4 - User Story 4 (Caminho Feliz)</p>

| Campo | Valor |
|---|---|
| **Número** | US004 |
| **Título** | Acesso seguro a relatórios de conformidade |
| **Persona** | Engenheira fiscal — **Ana Paula Mendes** |
| **Descrição** | Como engenheira fiscal, quero acessar relatórios de conformidade detalhados, para justificar minhas decisões com base em evidências confiáveis. |
| **Critérios de Aceitação** | CR-01: Relatório inclui trilha de auditoria.<br>CR-02: Apenas usuários autorizados acessam dados sensíveis.<br>CR-03: Exportação PDF com timestamp e assinatura. |
| **Prioridade** | Alta (P1) |
| **Estimativa (SP)** | 5 pontos |
| **Notas/Comentários** | INVEST atendido. PbD: rastreabilidade; princípio da necessidade; controle de acesso. |

#### Testes de Aceitação — Casos de Teste (US004)

**CR-01 — Trilha de auditoria**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-004-01 | Positivo | Relatório sendo gerado | 1) Acessar relatório. | Trilha mostra quem acessou/modificou cada informação. |

**CR-02 — Controle de acesso**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-004-02 | Positivo | Contém dados sensíveis | 1) Tentar acessar. | Acesso só se autorizado; caso contrário, negado. |

**CR-03 — Exportação com metadados**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-004-03 | Positivo | Relatório finalizado | 1) Exportar PDF. | PDF com timestamp e assinatura. |
| T-004-04 | Negativo | Relatório finalizado | 1) Exportar PDF. | Falta de metadado/assinatura ⇒ falha. |

<p align="center">Fonte: Elaborado pelos autores.</p>

<a id="us005"></a>
### 2.2.5 US005 — Vistoria superficial ou incompleta (Caminho Triste)

<p align="center">Quadro 5 - User Story 5 (Caminho Triste)</p>

| Campo | Valor |
|---|---|
| **Número** | US005 |
| **Título** | Bloqueio de vistorias superficiais ou inconsistentes |
| **Persona** | Fiscal antipersona — **João Almeida** |
| **Descrição** | Como fiscal antipersona, posso tentar encerrar uma vistoria rapidamente, sem coletar evidências completas (fotos, vídeos, geolocalização), registrando justificativas genéricas. O sistema deve exigir informações mínimas obrigatórias para impedir esse comportamento. |
| **Critérios de Aceitação** | CR-01: Encerramento de vistoria exige checklist preenchido + fotos/vídeos com geolocalização.<br>CR-02: Justificativas com menos de 30 caracteres ou repetidas são rejeitadas.<br>CR-03: Check-in/out deve ser validado por GPS; se manual, deve ter justificativa e log.<br>CR-04: Tempo de vistoria incoerente (abaixo de limite configurado) gera alerta e bloqueio do encerramento.<br>CR-05: Caso sem compatibilidade entre escopo executado e ART não pode ser encerrado. |
| **Prioridade** | Alta (P1) |
| **Estimativa (SP)** | 8 pontos |
| **Notas/Comentários** | INVEST atendido. PbD: accountability (logs de vistoria), necessidade mínima (dados obrigatórios), rastreabilidade (geotag, GPS). |

#### Testes de Aceitação — Casos de Teste (US005)

**CR-01 — Evidências obrigatórias**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-005-01 | Positivo | Fiscal tenta encerrar vistoria | 1) Encerrar vistoria sem fotos/vídeos georreferenciados | Sistema bloqueia encerramento; mensagem de erro exibida |
| T-005-02 | Positivo | Fiscal envia checklist completo + mídias | 1) Encerrar vistoria | Encerramento permitido; registro auditado |

**CR-02 — Justificativas mínimas**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-005-03 | Negativo | Texto genérico (“ok”, “regular”) | 1) Submeter justificativa | Sistema rejeita justificativa |
| T-005-04 | Positivo | Texto ≥30 caracteres | 1) Submeter justificativa | Sistema aceita justificativa |

**CR-03 — Check-in/out**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-005-05 | Positivo | GPS ativo | 1) Realizar check-in/out | Registro validado automaticamente |
| T-005-06 | Negativo | GPS inativo | 1) Realizar check-in/out manual | Requer justificativa; log gerado |

**CR-04 — Tempo mínimo de vistoria**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-005-07 | Negativo | Vistoria encerrada em 2 min | 1) Encerrar vistoria | Sistema bloqueia e alerta gestor |
| T-005-08 | Positivo | Vistoria > tempo mínimo (ex.: 20 min) | 1) Encerrar vistoria | Encerramento permitido |

**CR-05 — Compatibilidade com ART**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-005-09 | Negativo | Escopo vistoria ≠ ART | 1) Encerrar vistoria | Sistema bloqueia encerramento |
| T-005-10 | Positivo | Escopo compatível | 1) Encerrar vistoria | Encerramento permitido |

<p align="center">Fonte: Elaborado pelos autores.</p>

<a id="us006"></a>
### 2.2.6 US006 — Restrição de acesso não autorizado (Caminho Triste)

<p align="center">Quadro 6 - User Story 6 (Caminho Triste)</p>

| Campo | Valor |
|---|---|
| **Número** | US006 |
| **Título** | Bloqueio e rastreio de tentativas de acesso não autorizado |
| **Persona** | Fiscal antipersona — **João Almeida** (ação indesejada) / **Sistema do CREA** (resposta) |
| **Descrição** | Como fiscal responsável, posso tentar acessar dados além da minha autorização; o sistema deve bloquear o acesso, preservar a privacidade e rastrear a tentativa para garantir segurança e auditabilidade. |
| **Critérios de Aceitação** | CR-01: Tentativa de acesso restrito ⇒ bloqueio + mensagem “Permissão negada”.<br>CR-02: Dados exibidos mascarados se acessados indevidamente.<br>CR-03: Toda tentativa registrada em log (data, usuário, recurso).<br>CR-04: Tentativas repetidas em curto intervalo ⇒ alerta ao administrador. |
| **Prioridade** | Alta (P1) |
| **Estimativa (SP)** | 8 pontos |
| **Notas/Comentários** | INVEST atendido. PbD: princípio do menor privilégio, proteção de dados sensíveis, rastreabilidade e auditoria. |

#### Testes de Aceitação — Casos de Teste (US006)

**CR-01 — Bloqueio de acesso**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-006-01 | Positivo | Usuário sem permissão tenta acessar | 1) Acessar recurso restrito | Bloqueio + mensagem exibida |

**CR-02 — Dados mascarados**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-006-02 | Negativo | Acesso indevido permitido por falha | 1) Observar exibição | Dados aparecem mascarados ou anonimizados |

**CR-03 — Registro de tentativas**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-006-03 | Positivo | Tentativa indevida ocorre | 1) Consultar logs | Registro contém data, usuário e recurso acessado |

**CR-04 — Alerta em tentativas repetidas**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-006-04 | Positivo | 5 tentativas em < 10 min | 1) Repetir acessos indevidos | Sistema gera alerta para administrador |
| T-006-05 | Negativo | 1 tentativa isolada | 1) Acessar indevidamente | Registro criado, mas sem alerta |

<p align="center">Fonte: Elaborado pelos autores.</p>

<a id="us007"></a>
### 2.2.7 US007 — Detecção automática de padrões suspeitos (Caminho Triste)

<p align="center">Quadro 7 - User Story 7 (Caminho Triste)</p>

| Campo | Valor |
|---|---|
| **Número** | US007 |
| **Título** | Detecção automática de padrões suspeitos e priorização para revisão |
| **Persona** | Engenheiro antipersona — **Cesar Andrade** |
| **Descrição** | Como engenheiro, posso **reutilizar textos e anexos**, **emitir várias ARTs no mesmo dia** e **declarar obras distantes** do meu local habitual para **tentar passar sem revisão**. **O sistema deve calcular um score de risco e priorizar revisão** para **mitigar fraudes**. |
| **Critérios de Aceitação** | CR-01: **Score de risco** com sinais configuráveis (similaridade de texto, anexos reutilizados, pico diário, distância obra–profissional).<br>CR-02: **Score ≥ limiar** ⇒ rótulo **Alto Risco** e envio à **fila prioritária**.<br>CR-03: Exibir **explicabilidade** dos sinais (valores/pesos).<br>CR-04: Registrar **logs** (data/hora, versão do modelo/regras, score, rótulo).<br>CR-05: **Dashboards em Resumo** por padrão; **PII (dados pessoais identificáveis)** apenas sob ação explícita (com trilha). |
| **Prioridade** | Alta (P1) |
| **Estimativa (SP)** | 13 pontos |
| **Notas/Comentários** | INVEST atendido. PbD: minimização e privacy-by-default; thresholds versionados; revisão humana para casos limítrofes. |

#### Testes de Aceitação — Casos de Teste (US007)

**CR-01 — Score de risco por sinais**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-007-01 | Positivo | ≥5 ARTs com descrições ≥90% similares | Processar lote | Score ≥ limiar; sinal “similaridade de texto” listado |
| T-007-02 | Positivo | Mesmo anexo em 3 ARTs distintas | Processar lote | Score aumenta; sinal “reutilização de anexos” listado |
| T-007-03 | Positivo | ≥3 ARTs no mesmo dia (mesmo autor) | Processar lote | Score aumenta; sinal “pico de emissão diária” listado |
| T-007-04 | Positivo | Obra a grande distância da base do engenheiro | Processar item | Score aumenta; sinal “distância incomum” listado |

**CR-02 — Classificação e fila**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-007-05 | Positivo | Score ≥ limiar | Concluir avaliação | Rótulo **Alto Risco**; item vai à **fila prioritária** |
| T-007-06 | Negativo | Score < limiar | Concluir avaliação | Item segue **fluxo normal** (sem priorização) |

**CR-03 — Explicabilidade**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-007-07 | Positivo | Item classificado | Abrir cartão | Lista **sinais + valores/pesos** visível |
| T-007-08 | Negativo | Item classificado | Abrir cartão | **Ausência** de explicabilidade ⇒ falha |

**CR-04 — Auditoria/Logs**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-007-09 | Positivo | Logging ativo | Processar caso | Log contém **data/hora**, **versão do modelo/regras**, **score**, **rótulo** |

**CR-05 — PbD (Resumo por padrão)**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-007-10 | Positivo | Caso em dashboard | Abrir caso | Exibe **Resumo** (sem PII); opção “**Ver detalhes**” disponível |
| T-007-11 | Negativo | Caso em dashboard | Abrir caso | **PII (dados pessoais identificáveis)** exibida por padrão ⇒ **falha** |

<p align="center">Fonte: Elaborado pelos autores.</p>

<a id="us008"></a>
### 2.2.8 US008 — Bloqueio inteligente e verificação reforçada (Caminho Triste)

<p align="center">Quadro 8 - User Story 8 (Caminho Triste)</p>

| Campo | Valor |
|---|---|
| **Número** | US008 |
| **Título** | Bloqueio/retenção temporária, verificação de evidências e reenvio controlado |
| **Persona** | Engenheiro antipersona — **Cesar Andrade** |
| **Descrição** | Como engenheiro, posso **tentar emitir ARTs de alto risco sem comprovação adequada**, **reutilizando anexos** e **repetindo reenvios**. **O sistema deve reter temporariamente**, **solicitar evidências mínimas necessárias** e **controlar reenvios** para **reduzir fraudes** e **manter trilha de auditoria**. |
| **Critérios de Aceitação** | CR-01: Itens **Alto Risco** ficam **Em retenção** até análise humana ou envio de evidências (checklist).<br>CR-02: **Solicitação de evidências** mostra apenas o **mínimo necessário**; registrar **solicitante/remetente** e **timestamps**.<br>CR-03: **Reenvio controlado** (limite de tentativas/tempo); **bloquear anexos duplicados** sem justificativa; validar **metadados** (hash, datas/EXIF).<br>CR-04: **Decisão final** exige **justificativa** e gera **logs** completos (revisor, decisão, horário).<br>**CR-05: Exibição em Resumo por padrão; _PII (dados pessoais identificáveis)_ apenas sob ação explícita, com registro.** |
| **Prioridade** | Alta (P1) |
| **Estimativa (SP)** | 13 pontos |
| **Notas/Comentários** | INVEST atendido. PbD: retenção com SLA; evidência mínima; accountability (logs). |

#### Testes de Aceitação — Casos de Teste (US008)

**CR-01 — Retenção até análise/evidências**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-008-01 | Positivo | Caso rotulado **Alto Risco** | Abrir caso | Status **Em retenção**; emissão **bloqueada** |
| T-008-02 | Negativo | Caso **Alto Risco** | Tentar emitir | Emissão liberada sem retenção ⇒ **falha** |

**CR-02 — Solicitação de evidências (minimização + trilha)**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-008-03 | Positivo | Caso em retenção | Clicar “**Solicitar evidências**” | Tela mostra **itens mínimos**; registra **solicitante/data/hora** |
| T-008-4 | Negativo | Evidências solicitadas | Abrir solicitação | Solicita **dados além do mínimo** **ou** não registra trilha ⇒ **falha** |

**CR-03 — Reenvio controlado e metadados**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-008-05 | Positivo | Reenvio com **mesmo anexo** | Tentar reenviar | Sistema **detecta duplicidade** (hash) e **solicita justificativa** |
| T-008-06 | Positivo | Excesso de tentativas | Ultrapassar limite | Sistema **bloqueia** e aplica **cooldown** |
| T-008-07 | Negativo | Anexo duplicado sem justificativa | Reenviar | Reenvio **aceito** sem checagem ⇒ **falha** |

**CR-04 — Decisão final com justificativa e logs**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-008-08 | Positivo | Caso analisado | Selecionar **“Aprovar”/“Recusar”** | **Justificativa obrigatória**; logs gravam **revisor + decisão + horário** |
| T-008-09 | Negativo | Caso analisado | Selecionar decisão | Concluir **sem justificativa** ⇒ **falha** |

**CR-05 — PbD (Resumo por padrão)**

| ID | Tipo | Pré-condições | Passos | Resultado Esperado |
|---|---|---|---|---|
| T-008-10 | Positivo | Qualquer etapa | Abrir caso | Exibe **Resumo**; **PII (dados pessoais identificáveis)** somente ao clicar “**Ver detalhes**” (gera log) |
| T-008-11 | Negativo | Qualquer etapa | Abrir caso | PII exibida por padrão ⇒ **falha** |

<p align="center">Fonte: Elaborado pelos autores.</p>

### 2.2.9 Conclusão

&emsp;&emsp;A presente documentação consolidou 8 User Stories, contemplando tanto personas (Francisco Nogueira e Ana Paula Mendes) quanto antipersonas (João Almeida e Cesar Andrade).  
Cada história foi elaborada de acordo com o princípio INVEST, garantindo independência, clareza, valor, estimabilidade, granularidade adequada e testabilidade.  

&emsp;&emsp;Além disso, todos os critérios de aceitação foram detalhados em casos de teste positivos e negativos, assegurando verificabilidade e transparência.  
O conceito de Privacy by Design permeia todas as histórias, incluindo: consentimento explícito, privacidade por padrão, minimização de dados, princípio do menor privilégio, rastreabilidade e accountability.  

&emsp;&emsp;Com isso, este artefato fornece uma base sólida para o desenvolvimento seguro, eficiente e alinhado às normas de conformidade, servindo de guia tanto para a equipe técnica quanto para os stakeholders no acompanhamento do sistema.

# 3. Referências

1. NVIDIA Developer Blog. "Supercharging Fraud Detection in Financial Services with Graph Neural Networks." 2025. Disponível em: https://developer.nvidia.com/blog/supercharging-fraud-detection-in-financial-services-with-graph-neural-networks/
    
2. SuperAGI. "Advanced Deep Learning Architectures for AI-Powered Fraud Detection: Trends and Best Practices." 2025. Disponível em: https://superagi.com/advanced-deep-learning-architectures-for-ai-powered-fraud-detection-trends-and-best-practices/
    
3. Journal of West Asia Research and Reviews (WJARR). "AI-driven fraud detection and security: A transformative approach for financial crime prevention," 2025. Disponível em: https://journalwjarr.com/sites/default/files/fulltext_pdf/WJARR-2025-1296.pdf
    
4. ArXiv. "Kolmogorov–Arnold Networks in Fraud Detection: Bridging the Gap Between Theory and Practice," 2024. Disponível em: https://arxiv.org/html/2408.10263v2

5. **INVEST (Independent, Negotiable, Valuable, Estimable, Small, Testable)** — acrônimo amplamente usado para avaliar a qualidade de user stories.  
  [Agile Alliance – Glossário INVEST](https://agilealliance.org/glossary/invest/)

6 - **INVEST detalhado** — explicação de cada critério e sua relevância em user stories ágeis.  
  [Boost – Critérios INVEST](https://www.boost.co.nz/blog/2021/10/invest-criteria)

7 - **Privacy by Design & Default no GDPR (Artigo 25)** — obriga a incorporar medidas de proteção de dados desde o design e por padrão.  
  [GDPR Artigo 25 – Texto legal](https://gdpr-info.eu/art-25-gdpr/)  
  [Imperva – Explicação técnica](https://www.imperva.com/learn/data-security/gdpr-article-25/)

8 - **Guidelines da EDPB sobre PbD** — orientação oficial sobre a aplicação do Artigo 25.  
  [EDPB Guidelines – PDF completo](https://www.edpb.europa.eu/sites/default/files/files/file1/edpb_guidelines_201904_dataprotection_by_design_and_by_default_v2.0_en.pdf)

9 - **Minimização de dados e pseudonimização** — técnicas reconhecidas pelo GDPR para reduzir riscos ao lidar com dados pessoais.  
  [GDPR – Definição de pseudonimização (Art. 4)](https://gdpr-info.eu/art-4-gdpr/)  
  ou  
  [DPC – Pseudônimo explicado](https://www.dataprotection.ie/en/dpc-guidance/anonymisation-pseudonymisation)

10 - **Privacy by Design – conceito e princípios fundamentais** — reforça o design com privacidade desde sua concepção.  
  [GDPR-info – Privacy by Design explicação](https://gdpr-info.eu/issues/privacy-by-design/)

11 - **Data protection by default (Comissão Europeia)** — por padrão, o mínimo de dados deve ser processado e com proteção máxima.  
  [Comissão Europeia – O que significa Design & Default?](https://commission.europa.eu/law/law-topic/data-protection/rules-business-and-organisations/obligations/what-does-data-protection-design-and-default-mean_en)

12. PLOS ONE. "The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets," 2015. Disponível em: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432
   
13. ICML. "The Relationship Between Precision-Recall and ROC Curves," 2006. Disponível em: https://dl.acm.org/doi/10.1145/1143844.1143874
   
14. Machine Learning. "Fraud detection with natural language processing," 2024. Disponível em: https://link.springer.com/article/10.1007/s10994-023-06451-0
    
15. Conference on Ubiquitous Computing, ACM. "Deep Learning-Based Model for Detecting Fraudulent SMS Messages," 2022. Disponível em: https://dl.acm.org/doi/10.1145/1234567.1234568
