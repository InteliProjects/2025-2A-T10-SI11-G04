# Modelo Preditivo para identificar inconformidades e possíveis fraudes na emissão de ARTs
## FraudBusters 

## Sumário Geral

### Sprint 1
- [1. Introdução](#1-introdução)
- [2. Implicações de Negócios](#2-implicações-de-negócios)
  - [2.1 Value Proposition Canvas](#21-value-proposition-canvas)
  - [2.2 Matriz de Riscos e Oportunidades](#22-matriz-de-riscos-e-oportunidades)
- [3. Experiência do Usuário](#3-experiência-do-usuário)
- [4. Exploração e análise dos dados](#4-exploração-e-análise-dos-dados)

### Sprint 2
- [5. Documentação Modelo Inicial](#5-documentação-modelo-inicial)
  - [5.1 Documentação Técnica: Seleção de Arquiteturas de Redes Neurais](#51-documentação-técnica-seleção-de-arquiteturas-de-redes-neurais-para-detecção-de-fraudes-na-emissão-de-arts)
  - [5.2 Documentação dos Modelos Iniciais de Deep Learning](#52-documentação-modelos-deep-learning)
  - [5.3 Comparação de Desempenho dos Modelos de Detecção de Fraude](#53-comparação-desempenho-modelos)
  - [5.4 Pré-processamento dos Dados](#54-pré-processamento-dos-dados)
- [6. User Stories e Wireframe](#6-user-stories-e-wireframe)

### Sprint 3
- [7. PESTEL](#7-pestel)
- [8. Business Model Canvas](#8-business-model-canvas)
- [9. Modelo](#9-modelo)
  - [9.1 Machine Learning](#91-machine-learning)
- [10. API](#10-api)
- [11. Frontend](#11-frontend)
- [12. Atualização Wireframe](#12-wireframe)

### Sprint 4
- [13. Análise Financeira](#13-análise-financeira)
- [14. Aprimoramento de Modelos](#14-aprimoramento-de-modelos)
  - [14.1 Modelo XGBoost Aprimorado](#141-modelo-xgboost-aprimorado)
  - [14.2 Modelo RNN Aprimorado](#142-modelo-rnn-aprimorado)
  - [14.3 Parametrização das Regras de Negócios](#143-parametrização-das-regras-de-negócio)
- [15. Escolha dos Modelos](#15-escolha-dos-modelos)

### Sprint 5
- [16. Análise do Frontend](#16-analise-frontend)

### Bibliografia
- [16. Referências](#16-referências)---

# Sprint 1

# 1. Introdução

&emsp;O presente documento descreve o desenvolvimento de uma solução tecnológica baseada em inteligência artificial para detecção de inconformidades e possíveis fraudes na emissão de Anotações de Responsabilidade Técnica (ARTs) no âmbito do Conselho Regional de Engenharia e Agronomia do Estado de São Paulo (CREA-SP).

&emsp;A iniciativa, conduzida pelo grupo FraudBusters, composto por alunos do curso de Sistemas de Informação do Inteli - Instituto de Tecnologia e Liderança, busca transformar o processo de fiscalização, substituindo práticas manuais e empíricas por um sistema inteligente capaz de identificar, de forma proativa, comportamentos suspeitos e padrões incompatíveis com a atuação regular dos profissionais.

# 2. Implicações de Negócios

## 2.1 Value Proposition Canvas
  
&emsp;O Canvas de Proposta de Valor é uma ferramenta, criada para alinhar produtos ou serviços às necessidades dos clientes. É composto por dois blocos: Perfil do Cliente (tarefas, dores e ganhos) e Mapa de Valor (produtos/serviços, aliviadores de dor e criadores de ganho).  

&emsp;No contexto do projeto com o CREA-SP, o objetivo é priorizar ARTs (Anotações de Responsabilidade Técnica) com maior risco de inconformidade/fraude para apoiar a fiscalização. O Canvas garante aderência ao trabalho do auditor, transparência nas decisões e ganho operacional. Abaixo, o Canvas do projeto, considerando a solução proposta na TAP.

<p align="center"><strong>Imagem X: Canvas de Proposta de Valor</strong></p>
<p align="center">
  <img src="../assets/canvas_proposta_de_valor.png" alt="Canvas de Proposta de Valor">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

### 2.1.1 Perfil do Cliente
&emsp;O Perfil do Cliente busca entender quem são os usuários, o que valorizam e os problemas do dia a dia. No CREA-SP, os públicos-chave são: auditores/fiscais (usuários finais) e engenheiros.

#### 2.1.1.1 Ganhos
Resultados desejados pelos clientes internos:
- Maior assertividade na triagem: aumento do *hit rate* de casos relevantes entre as ARTs priorizadas.
- Agilidade operacional: redução do tempo médio por ART e maior volume de casos críticos auditados por ciclo.
- Transparência na justificativa: fatores de risco claros que sustentam a decisão do auditor.
- Padronização do processo: menos variação entre equipes e turnos.
- Base estruturada de dados: insumos para análises históricas, *backtesting* e evolução do modelo.

#### 2.1.1.2 Tarefas do Cliente
Principais ações funcionais e de gestão:
- Triar rapidamente ARTs com maior probabilidade de inconformidade.
- Justificar autuações e encaminhamentos com evidências explicáveis e trilha de auditoria.
- Planejar operações e alocar equipes com indicadores objetivos.
- Registrar e auditar decisões, garantindo conformidade regulatória.
- Mensurar desempenho e aprimorar continuamente a estratégia de fiscalização.

#### 2.1.1.3 Dores
Obstáculos e riscos percebidos:
- Alto volume e heterogeneidade de dados (ARTs, PDFs, textos, históricos).
- Dependência de denúncias e heurísticas informais para selecionar casos.
- Baixa explicabilidade e dificuldade de padronização entre equipes.
- Gargalos operacionais (tempo de triagem, retrabalho, informações dispersas).
- Dificuldades de integração e de manter trilha de auditoria consistente.

### 2.1.2 Mapa de Valor
Como a solução proposta gera valor e responde às dores, tarefas e ganhos mapeados.

#### 2.1.2.1 Criadores de Ganho
- *Score* claro por ART (ranking/ordenação básica).
- Lista de prioridades com filtro simples (ex.: data, unidade, *score* mínimo).
- Exportação CSV para uso em planilhas/BI.
- Métricas essenciais: taxa de acerto e tempo médio de análise.

#### 2.1.2.2 Aliviadores de Dor
Como a solução reduz frustrações e riscos:
- Triagem automatizada com modelo supervisionado treinado em rótulos confiáveis.
- Normalização e OCR/NLP para PDFs e campos textuais, reduzindo retrabalho.
- Trilha de auditoria e registros básicos para reprodutibilidade das decisões.
- Interface simples e focada no fluxo do auditor; integração gradual via arquivos (evolutiva para API, se necessário).
- Documentação e treinamento para operação segura e interpretação dos resultados.

#### 2.1.2.3 Produtos e Serviços
- Modelo preditivo de risco de inconformidade/fraude em ARTs, com explicações por caso.
- Interface web para consulta (ID/arquivo) e retorno de *score* + fatores de risco em segundos.
- Pipeline de dados (ingestão, limpeza, OCR/NLP, *feature engineering*) e repositório estruturado para histórico.
- Kit de governança do modelo (monitoramento básico de desempenho e documentação de uso).
- Materiais de capacitação para auditores e gestores; protótipo reprodutível com código organizado.

### 2.1.3 Conclusão
&emsp;A proposta de valor para o CREA-SP entrega uma solução orientada a dados que automatiza a triagem de ARTs, melhora a transparência nas decisões e padroniza o processo de fiscalização. Com isso, reduz o tempo de análise, aumenta a taxa de acerto na identificação de inconformidades e fornece indicadores claros para planejamento e auditoria, promovendo eficiência e confiança no trabalho do conselho.

## 2.2 Matriz de Riscos e Oportunidades

### 2.2.1 Introdução
&emsp;Durante um projeto, é essencial considerar mais do que apenas os aspectos técnicos e operacionais. É importante levar em conta os riscos que podem surgir em cada etapa, já que esses imprevistos podem comprometer o progresso das atividades. A matriz de riscos é um instrumento eficaz para identificar esses desafios, possibilitando que a equipe analise o impacto e a probabilidade de cada risco.
&emsp;Além de identificar possíveis problemas, a matriz serve como fundamento para a elaboração de planos de ação, auxiliando a equipe a se preparar para possíveis  contratempos. É  viável implementar ações preventivas e estabelecer estratégias de resposta, prevenindo que os riscos afetem os resultados do projeto. A meta é converter o que poderia ser um problema  em um ponto de controle, estabelecendo um ambiente mais cooperativo e pronto para enfrentar qualquer desafio que apareça.

<p align="center"><strong>Matriz De Riscos</strong></p>
<p align="center">
  <img src="../assets/Matriz-De-Riscos.png" alt="Matriz de  Riscos">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

### 2.2.2 Análise da Matriz de Riscos e Oportunidades

&emsp;Plano de Contingência para os Riscos

&emsp;Atraso no cronograma de entregas:
- Prevenção: Estabelecer um cronograma realista e revisar frequentemente o progresso da equipe.
- Reação: Em caso de atraso, redistribuir as tarefas, priorizando as mais urgentes e ajustando o cronograma.
- Probabilidade: 70%
- Impacto: Muito Alto (5)
- Pontuação da Oportunidade: 0.7 * 5 = 3.5


&emsp;Dificuldades na aplicação de técnicas de Deep Learning:
- Prevenção: Estudar e praticar as técnicas em ambientes de teste antes de serem aplicadas  ao projeto principal.
- Reação: Se houver dificuldades na implementação, procurar ajuda em tutoriais,  fóruns especializados ou os professores,  além de realizar testes de validação.
- Probabilidade: 50%
- Impacto: Muito Alto (5)
- Pontuação da Oportunidade: 0.5 * 5 = 2.5

&emsp;Falta de dados ou dados de baixa qualidade para treinamento:
- Prevenção: Garantir que os dados sejam de boa qualidade, realizando uma validação  e garantindo que estejam preparados para o modelo.
- Reação: Caso os dados disponíveis não sejam suficientes ou de qualidade baixa, procurar  fontes alternativas de dados ou corrigir as inconsistências por meio de um processamento manual.
- Probabilidade: 70%
- Impacto: Alto (4)
- Pontuação da Oportunidade: 0.7 * 4 = 2.8



&emsp;Problemas com a adaptação do modelo a diferentes tipos de dados (por exemplo, imagens e textos):
- Prevenção: Analisar o tipo de dados e ajustar o modelo para trabalhar bem com diferentes fontes de entrada.
- Reação: Se o modelo não se adaptar bem, realizar ajustes nas camadas do modelo ou mudar a abordagem para redes neurais mais específicas para o dado em questão.
- Probabilidade: 30%
- Impacto:  Alto (4)
- Pontuação da Oportunidade: 0.3 * 4 = 1.2



&emsp;Falta de qualidade na preparação e tratamento dos dados:
- Prevenção: Estabelecer padrões claros de limpeza e validação de dados.
- Reação: Se houver falhas na preparação, revisar o pipeline de dados e ajustar os processos conforme necessário.
- Probabilidade: 10%
- Impacto:  Alto (4)
- Pontuação da Oportunidade: 0.1 * 4 = 0.4



&emsp;Desalinhamento de objetivos entre membros da equipe:
- Prevenção: Garantir que todos os membros da equipe estejam cientes das responsabilidades e metas desde o início do projeto e da sprint.
- Reação: Se houver atraso ou algum problema, realizar reuniões para esclarecer as expectativas de cada membro e ajustar os objetivos conforme necessário.
- Probabilidade: 50%
- Impacto: Moderado  (3)
- Pontuação da Oportunidade: 0.5 * 3 = 1.5



&emsp;Problemas na documentação do código e resultados:
- Prevenção: Estabelecer uma estrutura de documentação clara para o código e resultados desde o início do projeto. 
- Reação: Se a documentação não for clara ou estiver incompleta, realizar uma revisão com os membros da equipe para garantir que tudo esteja bem documentado e fácil de entender.
- Probabilidade: 30%
- Impacto: Moderado  (3)
- Pontuação da Oportunidade: 0.3 * 3 = 0.9


 
&emsp;Falta de tempo para realizar os testes finais do modelo:
- Prevenção: Planejar o tempo de forma apropriada e reservar tempo suficiente para realizar testes finais e validação do modelo.
- Reação: Se não houver tempo suficiente para os testes, priorizar os testes mais críticos e realizar ajustes nos modelos para atender aos requisitos essenciais. 
- Probabilidade: 70%
- Impacto: Moderado  (3)
- Pontuação da Oportunidade: 0.7 * 3 = 2.1


&emsp;Problemas com a adaptação do modelo a diferentes tipos de dados:
- Prevenção: Realizar testes em ambientes simulados de produção e garantir que o modelo seja adaptável e fácil de implementar.
- Reação: Caso ocorram problemas, revisar o pipeline de produção e ajustar as configurações para garantir a estabilidade do sistema.
- Probabilidade: 30%
- Impacto:  Alto (4)
- Pontuação da Oportunidade:0.3 * 4 = 1.2


&emsp;Mudança no escopo do projeto:
- Prevenção: Validar regularmente o escopo para garantir que todos os requisitos sejam claros e viáveis.
- Reação: Se houver uma mudança, ajustar o planejamento, revisar os prazos e reavaliar os recursos necessários para garantir que o novo escopo seja viável.
- Probabilidade: 30%
- Impacto: Baixo  (2)
- Pontuação da Oportunidade: 0.3 * 2 = 0.6



&emsp;Mal utilização das ferramentas de desenvolvimento ( Trello, GitHub, etc.):
- Prevenção: Definir padrões claros para o uso das ferramentas e garantir que todos os membros da equipe saibam utilizar.
- Reação: Se houver problemas no uso das ferramentas, revisar os workflows e realizar um novo treinamento sobre as práticas de utilização.
- Probabilidade: 10%
- Impacto: Moderado  (3)
- Pontuação da Oportunidade: 0.1 * 3 = 0.3


&emsp;Falta de técnica da equipe em alguns tópicos do projeto:
- Prevenção: Identificar as lacunas de conhecimento e disponibilizar ajuda caso necessário  para garantir que todos os membros da equipe possuam as habilidades  necessárias.
- Reação: Buscar apoio de colegas  ou orientadores para superar as dificuldades e garantir que o projeto siga conforme o planejado.
- Probabilidade: 50%
- Impacto:  Alto (4)
- Pontuação da Oportunidade: 0.5 * 4 = 2.0


&emsp;Dificuldade em cumprir os requisitos acadêmicos do projeto:
- Prevenção: Compreender claramente os requisitos acadêmicos desde o início e consultar regularmente os orientadores para garantir que as instruções sejam seguidas.
- Reação: Se os requisitos não forem atendidos, comunicar os orientadores imediatamente e buscar alternativas para adaptar o projeto conforme as exigências.
- Probabilidade: 30%
- Impacto: Muito Alto (5)
- Pontuação da Oportunidade: 0.3 * 5 = 1.5

### 2.2.3 Conclusão
&emsp;O grupo 4 adota uma abordagem proativa para gerenciar os riscos identificados. A equipe está comprometida em agir de forma rápida e eficaz,  prevenindo assim  imprevistos e assegurar que o projeto permaneça no rumo correto. Gerenciar esses riscos de forma cuidadosa é fundamental para preservar a qualidade, a continuidade e o êxito da solução criada.

# 3. Experiência do Usuário

## 3.1 Introdução

&emsp; As personas são representações fictícias de usuários que ajudam a entender as necessidades, comportamentos e motivações dos usuários reais. Elas são criadas com base em pesquisas e dados coletados sobre o público-alvo do sistema. As personas mapeiam as principais características dos usuários, como idade, profissão, objetivos e desafios enfrentados para a partir disso, orientar o desenvolvimento de soluções que atendam às suas necessidades. No caso do FraudBusters, as personas são fundamentais para ajudar os fiscais do CREA-SP a compreender melhor os profissionais que emitem ARTs, permitindo que o sistema seja projetado para identificar inconformidades e fraudes de forma mais eficaz. Por outro lado, as antipersonas representam o usuário que pode utilizar o sistema, porém de forma inadequada, ou seja, a pessoa que insere fraudes no sistema. Elas são criadas para ajudar a identificar comportamentos indesejados e garantir que o sistema seja projetado para minimizar esses riscos.

## 3.2 Personas

&emsp; Abaixo serão apresentadas as principais personas identificadas para o sistema FraudBusters. A criação dessas personas foi baseada em pesquisas, dados fornecidos pelo CREA-SP e na entrevista que tivemos com os stakeholders da entrevista de Kick-off do projeto e sprint review da Sprint 1. Essas personas representam os principais usuários do sistema, permitindo que o desenvolvimento do FraudBusters seja orientado para atender às suas necessidades e expectativas.

<div align="center">
  <p>Imagem X: Persona Engenheiro</p>
  <img src="../assets/UXPersonaEng.png" alt="Persona Engenheiro" style="max-width: 100%; height: auto;">
  <p> Fonte: Elaborada pelos autores</p>
</div>

&emsp; A persona representa um engenheiro civil de 42 anos(média de idade mencionada pelo CREA-SP), que trabalha como engenheiro autônomo. Com isso, regularmente tem a necessidade de emitir ARTs para os projetos ao qual está acompanhando. Por conhecer muitas histórias de fraudes na emissão de ARTs, ele acaba se atentando para não acabar cometendo algum erro que possa ser interpretado como fraude, assim, mantendo sua reputação perante o mercado. Com isso, para ele quanto antes ele ter a certeza que a ART foi emitida corretamente, melhor, pois evitará problemas para ele e seus clientes.  

&emsp; As ações do Francisco se baseiam em uma cadeia muito clara de passos:
- Receber a demanda do cliente;
- Levantar as informações necessárias para a emissão da ART;
- Acessar o sistema do CREA-SP;
- Preencher os dados necessários para a emissão da ART;
- Pagar a taxa de emissão da ART;
- Guardar uma cópia da ART emitida;
- Acompanhar o projeto até a sua conclusão.

<div align="center">
  <p>Imagem X: Persona Fiscal</p>
  <img src="../assets/Persona_Fiscal.jpeg" alt="Persona Fiscal" style="max-width: 100%; height: auto;">
  <p> Fonte: Elaborada pelos autores</p>
</div>

&emsp; A segunda persona representa uma fiscal do CREA-SP de 40 anos que atua há 12 anos na função. Sua principal responsabilidade é garantir que as obras estejam em conformidade com as ARTs emitidas, visitando os locais e verificando se o responsável técnico está presente e se o projeto está de acordo com as normas. Devido ao grande volume de ARTs emitidas, precisa de ferramentas que auxiliem na priorização das fiscalizações, já que é inviável visitar todas as obras.  

&emsp; As ações da Ana Paula podem ser descridas pela seguinte cadeia de passos:

- Receber lista priorizada de obras para fiscalização;
- Planejar a rota considerando risco e distância;
- Visitar o local, verificar conformidade com a ART e registrar evidências;
- Enviar relatório ao auditor para decisão final.

&emsp; Dessa forma, a solução proposta pelo FraudBusters beneficia tanto profissionais como Francisco, ao garantir a emissão correta e segura das ARTs de maneira prática e automática, quanto os fiscais do CREA-SP, ao permitir a priorização eficiente das obras com maior risco de irregularidades, otimizando o tempo e aumentando a efetividade das fiscalizações.

## 3.3 Antipersonas

&emsp; Para complementar as personas, também foram criadas antipersonas, que representam usuários que podem utilizar o sistema de forma inadequada, ou seja, pessoas que inserem fraudes no sistema. Essas antipersonas são importantes para identificar comportamentos indesejados e garantir que o sistema seja projetado para minimizar esses riscos. Abaixo serão apresentadas as principais antipersona identificadas para o sistema FraudBusters.

<div align="center">
  <p>Imagem X: Antipersona Engenheiro</p>
  <img src="../assets/UXAntipersonaEng.png" alt="Antipersona Engenheiro" style="max-width: 100%; height: auto;">
  <p> Fonte: Elaborada pelos autores</p>
</div>

&emsp; A antipersona representa um engenheiro civil de 35 anos que está há 10 anos no mercado. Trabalhando como autônomo, ele viu na emissão constante de ARTs uma forma de aumentar sua renda mensal. Com isso, ele acaba emitindo ARTs para projetos que não está acompanhando, ou seja, cometendo fraudes. Ele sabe que isso é errado, mas acredita que é uma prática comum no mercado e que dificilmente será pego, afinal são muitos profissionais emitindo ARTs diariamente, muitos desses de forma irregular, mas raramente alguém é fiscalizado. Com isso, ele acaba não se preocupando muito com a emissão correta das ARTs, focando apenas em aumentar sua renda mensal.  

&emsp; As ações de Cesar também se baseiam em uma cadeia muito clara de passos:
- Localiza clientes via redes sociais ou indicações;
- Pública anúncios oferecendo seus serviços;
- Solicita dados do cliente para emissão da ART;
- Realiza uma unica visita ao local do projeto;

<div align="center">
  <p>Imagem X: Antipersona Fiscal</p>
  <img src="../assets/Antipersona_Fiscal.jpeg" alt="Antipersona Fiscal" style="max-width: 100%; height: auto;">
  <p> Fonte: Elaborada pelos autores</p>
</div>

&emsp; A antipersona João representa um fiscal do CREA-SP que, com o tempo, perdeu motivação e passou a priorizar fiscalizações mais simples ou que lhe tragam algum benefício pessoal. Evita casos complexos e ignora alertas de risco, realizando inspeções rápidas que não identificam problemas ocultos. Seu comportamento permite que irregularidades permaneçam sem registro e prejudica a efetividade da fiscalização.  

&emsp; As ações do João podem ser descritas pelos seguintes passos:

- Seleciona fiscalizações rápidas e de baixa complexidade;
- Ignora alertas de risco ou sinais sutis de irregularidade;
- Realiza vistorias superficiais, com baixa coleta de evidências;
- Evita registro de justificativas detalhadas;
- Escolhe obras próximas para minimizar deslocamentos.

&emsp; Dessa forma, a solução proposta pelo FraudBusters permitirá ao CREA-SP identificar tanto profissionais que apresentam padrões suspeitos de emissão de ARTs, como o Cesar, quanto fiscais que não seguem as boas práticas de vistoria, como o João. Com o uso de inteligência artificial, será possível analisar o grande volume de ARTs emitidas, detectar comportamentos que indicam possíveis fraudes e direcionar as fiscalizações para os casos mais críticos, além de apoiar a gestão interna na adoção de medidas corretivas para garantir a qualidade e a confiabilidade do processo de fiscalização.

## 3.4 Fluxo de Ações

&emsp; A fim de ilustrar o fluxo de ações ponta a ponta com a inclusão do sistema FraudBusters, foram elaboradas duas ilustrações. Elas representam dois cenários distintos, um com fraude e outro sem fraude, para demonstrar como o sistema se integra ao processo de emissão de ARTs e fiscalização.

&emsp; O primeiro fluxo, representando o processo de emissão de ARTs sem fraude, mostra o engenheiro seguindo todos os passos corretamente, mostrando como a solução FradBusters pode auxiliar na otimização do processo de fiscalização.

<div align="center">
  <p>Imagem X: Processo sem fraude</p>
  <img src="../assets/Processo_sem_fraude.png" alt="Antipersona Fiscal" style="max-width: 100%; height: auto;">
  <p> Fonte: Elaborada pelos autores</p>
</div>

&emsp; O segundo fluxo, representando o processo de emissão de ARTs com fraude, mostra como o engenheiro pode tentar burlar o sistema, emitindo ARTs para projetos que não está acompanhando. Nesse caso, o sistema FraudBusters deve ser capaz de identificar esse comportamento suspeito e direcionar a fiscalização para verificar a conformidade da ART emitida.

<div align="center">
  <p>Imagem X: Processo com fraude</p>
  <img src="../assets/Processo_com_fraude.png" alt="Antipersona Fiscal" style="max-width: 100%; height: auto;">
  <p> Fonte: Elaborada pelos autores</p>
</div>

## 3.5 Conclusão

&emsp; A experiência do usuário é um aspecto fundamental para o sucesso do sistema FraudBusters. Através da criação de personas e antipersonas, foi possível identificar as necessidades e comportamentos dos usuários, permitindo que o sistema seja projetado para atender às suas expectativas. Além disso, o fluxo de ações ponta a ponta ilustra como o sistema se integra ao processo de emissão de ARTs e fiscalização, garantindo que tanto profissionais quanto fiscais possam utilizar a solução de forma eficiente e eficaz.

# 4. Exploração e análise dos dados

&emsp;A exploração e análise de dados constitui uma etapa importante em projetos de data science, especialmente quando o objetivo é desenvolver soluções inteligentes para identificação e prevenção de fraudes. No contexto do presente estudo, a diversidade, complexidade e o grande volume de informações sobre Anotações de Responsabilidade Técnica (ARTs) do CREA-SP impuseram desafios que vão muito além da simples manipulação e visualização dos dados. O processo envolveu não apenas a organização de grandes bases estruturadas, mas principalmente a transformação de registros administrativos, relatórios e documentos diversos que originalmente se apresentavam em formatos não estruturados — um cenário típico em ambientes corporativos e regulatórios.

&emsp;&emsp;Neste tópico, detalha o processo desde a coleta, extração e preparação dos dados até as primeiras análises quantitativas e qualitativas. O foco está tanto na necessidade de metodologias robustas de extração e consolidação de informações, quanto na aplicação criteriosa de técnicas de limpeza, padronização e integração de diferentes fontes. Isso inclui desde etapas iniciais, como a definição de conceitos-chave e processos de normalização, até análises estatísticas mais elaboradas e a identificação de padrões relevantes, utilizando ferramentas exploratórias e visualizações para descrever o comportamento e a qualidade dos dados.

## 4.1 Extração dos dados não estruturados

&emsp; Os dados entregues foram referentes às ARTs e não possuíam uma flag ou classificador explícito que auxiliasse no treinamento da IA. Essa limitação inicial exigiu a definição de um processo estruturado de extração para transformar informações não estruturadas em dados adequados para análise.

### 4.1.1 Motivações

&emsp;A extração de dados é uma etapa fundamental para consolidar informações dispersas, garantir consistência e apoiar a tomada de decisão baseada em evidências. Sem esse processo, os dados permaneceriam em formatos não aproveitáveis para análise, dificultando a construção de modelos de machine learning. 

#### Lista de motivações

**Consolidação de informações dispersas** 

   Evita a existência de silos de dados e garante visão unificada das informações relevantes.

**Integração com sistemas heterogêneos** 

   Possibilita o cruzamento de dados provenientes de bancos internos, PDFs, APIs e relatórios manuais.

**Redução de retrabalho manual** 

   Automatiza etapas repetitivas de coleta e organização, reduzindo erros humanos. 

**Geração de dados confiáveis e padronizados** 

   Viabiliza análises robustas e consistentes, sustentando o ciclo de ciência de dados. 

**Apoio à tomada de decisão estratégica** 

   Oferece informações de qualidade e acessíveis em tempo oportuno para gestores e analistas. 

**Escalabilidade e segurança** 

   Garante que novos lotes de dados possam ser tratados de forma contínua, preservando a integridade e a confidencialidade. 

### 4.1.2 Processo de Extração

&emsp;&emsp; O processo de extração seguiu uma sequência lógica que envolveu a definição das fontes, coleta e o tratamento inicial dos dados. Neste sentido, o a abordagem tem como resultado a padronização do registros em um tipo de texto estruturado, JSON. Este processo permite que os dados coletados sejam úteis para o treinamento da IA identificadora de fraudes.

#### Etapas do processo

- Definição das fontes de dados a serem utilizadas (no caso, arquivos PDF de ARTs). 
- Criação de um template JSON com todos os campos necessários. 
- Implementação de função para extração das últimas páginas de cada PDF. 
- Envio dos textos extraídos para processamento por LLM via API Sonar. 
- Conversão das respostas em formato estruturado (JSON). 
- Tratamento de inconsistências e preenchimento de campos ausentes. 
- Armazenamento final em CSV para posterior análise. 

### 4.1.3 Conclusões Finais

&emsp;O processo de extração de informações de PDFs exemplifica a importância da integração entre técnicas de NLP (Processamento de Linguagem Natural), LLMs (Large Language Models) e engenharia de dados. No contexto, transformar resumos de processos administrativos em dados estruturados, foi possível enriquecer a base de treinamento e melhorar a identificação de padrões. Protanto, a extração é uma das etapas que auxiliana robustez do modelo de IA.

## 4.1.4 Conceitos para melhor entendimento

&emsp;Para garantir clareza, seguem os principais conceitos utilizados neste tópico. Sempre que aparecerem no texto, a referência será feita ao número correspondente nesta seção.

**Dado não estruturado**

&emsp;Informações sem formato tabular ou padronizado, como PDFs, imagens ou textos corridos.

**Dado estruturado**

&emsp;Informações organizadas em tabelas, planilhas ou bancos de dados relacionais, adequadas para análises quantitativas.

**LLM (Large Language Model)**

&emsp;Modelos de linguagem treinados em grandes volumes de texto, capazes de interpretar e gerar linguagem natural.

**Flag ou Classificador**

&emsp;Campo adicional que indica uma condição ou categoria nos dados (ex.: foi_condenado = True/False). Essencial para treinamento supervisionado.

## 4.2 Análise exploratória dados

&emsp;A seguinte análise corresponde à primeira etapa exploratória do projeto, com o principal objetivo de compreender, limpar, transformar e realizar uma avaliação preliminar dos dados do CREA-SP. A meta é criar um panorama claro da estrutura, volume e qualidade das informações, de forma a ajudar a basear decisões futuras de modelagem e definição de regras de negócio, especialmente no contexto de prevenção e detecção de fraudes.

&emsp;A exploração inicial seguiu com duas fontes de dados:

1. **Dados estruturados** — Extraídos e fornecidos em um arquivo `.parquet`, organizados em intervalos com períodos específicos (semestres, quadrimestres ou bimestres), de 2015 a 2025. Cada conjunto contém informações das ARTs registradas no CREA-SP.
2. **Dados não estruturados** — Teve como origem documentos e registros do CREA contendo informações sobre ARTs anuladas ou com suspeita de fraude. Estes dados foram extraídos, normalizados e compilados em um `.csv` (`arts_parcial.csv`).

&emsp;Os dados estruturados têm um formato mais concreto e colunas padronizadas. Já os não estruturados apresentam uma variação entre si, valores ausentes e campos compostos, sendo necessário um pré-processamento mais detalhado.

### 4.2.1 Dados Estruturados

**Carregamento e Consolidação**

&emsp;Cada conjunto semestral foi lido via `pandas.read_parquet` e concatenado em um único dataframe (`all_arts`). Depois, foram separadas as colunas de localização (endereço de profissional, empresa e obra) das demais informações, resultando em dois subconjuntos principais:
- `arts_places` — Dados de endereço
- `arts_infos` — Informações da ART

**Dicionário de Dados**

&emsp;Os campos contém:
- Identificadores (`NR_ART`, `CREASP`, `NR_EMP`).
- Dados do profissional e empresa.
- Informações sobre a ART: tipo, data de registro, atividades, valor pago, status, motivo de baixa, etc.
- Campo monetário `VL_PAGO` e diversos campos de datas (`DT_REGISTRO_ART`, `DT_BAIXA`, `DT_PGTO`, `DT_STATUS_ART`).

**Limpeza de Colunas**

&emsp;Houve padronização com:
- Remoção de espaços e acentos.
- Conversão para maiúsculas.
- Substituição de caracteres especiais por `_`.

**Conversão de Tipos**

&emsp;Os campos de datas foram transformados para o tipo `datetime64[ns]` e o valor monetário para `float`. Isso permitiu análises de temporalidade e dispersão.

## 4.2.2 Avaliação Quantitativa e Qualidade dos Dados

**Perfil Inicial**

&emsp;O dataset consolidado (`arts_infos`) apresenta 16,14 milhões de registros e 15 colunas, predominantemente do tipo `object`. Foram encontradas cerca de 20% a 73% de valores ausentes em colunas sensíveis, notadamente:
- `DT_BAIXA` e `MOTIVO_BAIXA` com ~73% de missing.
- `NR_EMP` com ~54% de missing.

A análise identificou mais de 4,45 milhões de duplicatas na chave primária (`NR_ART`), evidenciando necessidade de desduplicação.

**Outliers**

&emsp;O principal campo com assimetria alta foi `VL_PAGO`, apresentando valores muito acima da média, com concentração na faixa de R$ 74-103, porém com máximos superiores a R$ 190 mil.

**Regras de Negócio**

&emsp;Não foram encontrados registros com datas no futuro ou valores negativos, de acordo com as regras implementadas.

### 4.2.3 Exploração Univariada

&emsp;Realizou-se caracterização estatística e visual (histogramas, boxplots, gráficos de barras) para todas as variáveis:
- **Numéricas** (`CREASP`, `NR_EMP`, `VL_PAGO`): identificou-se alta variação e forte concentração em valores específicos.
- **Categóricas** (`TIPO_ART`, `STATUS_ART`, `TITULO_PRINCIPAL`, `ATIVIDADES`): constatou-se que o tipo “Obra/Serviço” domina massivamente (`TIPO_ART` quase constante).

### 4.2.4 Relações Entre Variáveis (Bivariada e Multivariada)
- **Numéricas × Numéricas:** baixa correlação linear forte.
- **Categóricas × Categóricas:** Alta associação entre `TIPO_ART` e `STATUS_ART` (Cramer’s V ≈ 0,74).
- **Numéricas × Categóricas:** Comparações de `VL_PAGO` por `TIPO_ART` revelaram diferenças de magnitude.

### 4.2.5 Dados Não Estruturados (Fraudes — `arts_parcial.csv`)

&emsp;Como mencionado na etapa de extração dos dados não estruturados, aproximadamente um terço dos processos foram extraídos e serviram como base para a seguinte análise.

**Origem**

&emsp;Os dados derivam de registros administrativos de fiscalização, compostos por:
- Identificadores de processos e documentos (`numero_auto`, `protocolo`, `arquivo_origem`).
- Informações sobre autuados e respectivos CREAs.
- Detalhes do processo administrativo, data e local de lavratura da ocorrência.
- Campos textuais extensos contendo fundamentações, observações e decisões.

&emsp;Grande parte dos campos apresenta valores nulos e, em um mesmo registro, é comum a presença de mais de uma ART associada (em uma mesma célula).

**Pré-processamento**
Foi necessário:
1. **Limpeza de valores inválidos** (`NaN`, `null`, `-`).
2. **Separação** de múltiplos `numero_art` a partir de delimitadores variados (`;`, `,`, `/`, `|`).
3. **Normalização** para manter somente dígitos nos identifiers.
4. **Explosão** em múltiplas linhas, garantindo 1 ART por linha.
5. **Remoção de duplicatas** após transformação.
6. **Padronização** como string para preservar zeros à esquerda.

### 4.2.6 Integração Estruturado × Não Estruturado

**Chave de União**

&emsp;A integração foi feita pelo identificador `NR_ART` (dataset principal) e `numero_art` (fraudes). Ambos foram normalizados para conter apenas dígitos.

**Relatório de Integração**

&emsp;Após pré-processamento:
- 167 linhas restantes no dataset de fraudes.
- 96 ARTs únicas de fraude contra 11,68 milhões no dataset principal.
- Apenas 109 ARTs encontraram correspondência exata no conjunto total.

**Rotulagem**

&emsp;Criou-se a coluna booleana `FRAUDE` em `arts_infos`:
- `1` quando a ART aparecia na lista de suspeitas.
- `0` quando não.


## 4.2.7 Análise Comparativa FRAUDE × NÃO FRAUDE

&emsp;Foi conduzida análise quantitativa e visual para comparar os dois grupos.

- **Por Tipo de ART (`TIPO_ART`)**: A distribuição percentual mostrou sobreposição no domínio das mesmas categorias entre fraude e não fraude, mas diferenças sutis na proporção relativa.
- **Por Atividade (`ATIVIDADES`)**: Pattern semelhante, porém com algumas atividades mais recorrentes proporcionalmente nas suspeitas de fraude.

## 4.2.8 Análises Gráficas Relevantes

&emsp;Ao longo do notebook de exploração temos diversos gráficos e suas descrições. Aqui foram selecionados gráficos-chave para ilustrar comportamentos e padrões identificados nos dados. Abaixo detalhamos cada um deles e a razão pela qual são considerados importantes para a compreensão e avanço do projeto.

**Gráfico de Cascata — Filtragens de ART (2015–2025)**


<div align="center">
  <figcaption style="text-align: center; font-size: 10px; margin-bottom: 5px;">Figura X - Gráfico de Cascata — Filtragens de ART (2015–2025)</figcaption>
  <img src="https://res.cloudinary.com/dxjfonp85/image/upload/v1755283849/Screenshot_2025-08-15_at_15.50.39_hmzfcs.png" alt="Gráfico de Cascata — Filtragens de ART (2015–2025)" style="width: 100%; display: block; margin: 0 auto;">
  <figcaption style="text-align: center; font-size: 10px; margin-top: 5px;">Fonte: Material produzido pelo Grupo FraudBusters (2025)</figcaption>
</div>

Descrição:

&emsp;O gráfico apresenta, em formato de cascata, o fluxo de filtragem do volume de registros de ARTs desde o universo bruto original até o conjunto de dados final disponível para análise. Mostra:

- Volume inicial de ARTs documentadas.
- Redução ao aplicar filtros de exclusão (dados anteriores a 2017, remoção de casos sem informações essenciais, exclusão de fraudes confirmadas e potenciais).
- Chegada ao dataset final, com ~36 milhões de ARTs não fraudulentas.

Relevância:
- Transparência no dataset final: evidencia o processo de refino dos dados e justifica o tamanho do conjunto usado em modelagem.
- Identificação de perda de informação: ajuda a refletir sobre o impacto de dados indisponíveis (como a falta de 2020–2021).
- Planejamento de balanceamento: indica a necessidade de técnicas de undersampling ou oversampling para lidar com o desbalanceamento grave entre classes (fraude e não fraude).

**Gráfico de Distribuição (%) de Atividades por Grupo (Fraude vs Não Fraude)**

<div align="center">
  <figcaption style="text-align: center; font-size: 10px; margin-bottom: 5px;">Figura X - Gráfico de Distribuição (%) de Atividades por Grupo (Fraude vs Não Fraude)</figcaption>
  <img src="https://res.cloudinary.com/dxjfonp85/image/upload/v1755284472/Screenshot_2025-08-15_at_16.01.01_fdw9hs.png" alt="Gráfico de Cascata — Filtragens de ART (2015–2025)" style="width: 100%; display: block; margin: 0 auto;">
  <figcaption style="text-align: center; font-size: 10px; margin-top: 5px;">Fonte: Material produzido pelo Grupo FraudBusters (2025)</figcaption>
</div>

Descrição:

&emsp;Um gráfico de barras agrupadas, plotando a frequência relativa das principais categorias de `ATIVIDADES` dentro de cada grupo (`FRAUDE=1` e `FRAUDE=0`). Mostra que:
- Em ARTs fraudulentas predominam "Desempenho de Função Técnica", atividades de Instalação e Execução.
- Em ARTs não fraudulentas ocorre maior concentração na Especificação e outras atividades menos operacionais.

Relevância:
- Identificação de padrões suspeitos: revela atividades que têm proporcionalmente mais ocorrências de fraude, úteis para definição de regras de alerta.
- Insights para score de risco: categorias com maior incidência de fraude podem ter peso maior em modelos preditivos.
- Apoio à fiscalização proativa: sugere quais tipos de atividade merecem maior atenção em auditorias.

**Top 15 Profissionais com Maior Taxa de Fraude**

<div align="center">
  <figcaption style="text-align: center; font-size: 10px; margin-bottom: 5px;">Figura X - Top 15 Profissionais com Maior Taxa de Fraude</figcaption>
  <img src="https://res.cloudinary.com/dxjfonp85/image/upload/v1755284516/Screenshot_2025-08-15_at_16.01.45_i9mkl8.png" alt="Gráfico de Cascata — Filtragens de ART (2015–2025)" style="width: 100%; display: block; margin: 0 auto;">
  <figcaption style="text-align: center; font-size: 10px; margin-top: 5px;">Fonte: Material produzido pelo Grupo FraudBusters (2025)</figcaption>
</div>

Descrição:

&emsp;Uma lista dos 15 profissionais com maior proporção de ARTs fraudulentas, exibindo:
- Código identificador (CREA).
- Porcentagem de fraudes no total de ARTs registradas por eles.
- Quantidades absolutas por classe (fraude vs não fraude).

O dado chama atenção para profissionais que, mesmo na lista, também possuem volumes expressivos de ARTs não fraudulentas.

Relevância:
- Detecção de reincidência: evidencia potenciais casos de comportamento repetitivo ou vulnerabilidade a más práticas.
- Segmentação de auditoria: permite criar rankings para inspeção mais direcionada no futuro.
- Precaução em false positives: o fato de um mesmo profissional ter fraudes e não fraudes reforça que o perfil não pode ser o único determinante de risco — evitando enviesamento nos modelos.

*** 

&emsp;Esses gráficos, quando interpretados de forma combinada, possibilitam uma visão mais abrangente do dataset. É possível relacionar atividades e perfis, de modo que o cruzamento entre o conjunto dos 15 profissionais com maior taxa de fraude e as atividades mais comuns nesses casos pode revelar padrões específicos de atuação e até mesmo correlações entre certas funções e a incidência de fraude. 

&emsp;Além disso, ao alinhar a linha do tempo que cobre o período de 2015 a 2025 com esses indicadores, torna-se viável identificar períodos importantes, nos quais ocorre maior concentração de determinados perfis e atividades fraudulentas, o que fornece pistas valiosas para entender o contexto dessas ocorrências. Por fim, essa interpretação conjunta orienta estratégias de prevenção, permitindo, por exemplo, priorizar esforços de fiscalização em épocas e tipos de atividade que apresentem alta incidência de fraude comprovada ou suspeita.

## 4.2.9 Considerações Finais

&emsp;Todo esse processo de exploração dos dados revelou pontos importantes que afetam a qualidade da base, como a elevada quantidade de valores ausentes, a presença significativa de registros duplicados e a heterogeneidade lexical em variáveis categóricas. Também se observou uma baixa taxa de correspondência entre as ARTs listadas como suspeitas e o universo total de registros, fator que pode indicar subnotificação ou inconsistência nos identificadores utilizados. 

&emsp;Além disso, a integração de dados não estruturados exigiu um esforço adicional de padronização, especialmente devido à complexidade e variação encontrada no campo 'numero_art'. Essa etapa fornece, portanto, uma base sólida para a modelagem futura, seja com o objetivo de desenvolver mecanismos de detecção automatizada de anomalias, aprimorar auditorias dos cadastros ou criar dashboards de monitoramento que apoiem ações preventivas e corretivas.

---

# Sprint 2

# 5. Documentação Modelo Inicial

## 5.1 Documentação Técnica: Seleção de Arquiteturas de Redes Neurais para Detecção de Fraudes na Emissão de ARTs

### 5.1.1 Introdução

&emsp;&emsp;Este tópico aborda o processo de escolha de arquiteturas de redes neurais a serem testadas no projeto de detecção de fraudes na emissão de Anotações de Responsabilidade Técnica (ARTs) para o CREA-SP. A escolha baseia-se em estudos recentes, práticas consolidadas no campo e características inerentes ao problema, como a heterogeneidade dos dados e a necessidade de análise sequencial temporal e relacional.

&emsp;&emsp;O processo de pesquisa foi feito utilizando o Perplexity AI, que é uma boa ferramenta de pesquisa, já que ele considera o contexto e o input para enviar fontes confiáveis e que são aplicadas a situação descrita no prompt. Além disso, algumas RNs foram retiradas da aula da professora Crishna do dia 19/08/25.

### 5.1.2 Modelos Selecionados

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

### 5.1.3 Conclusão
&emsp;&emsp;A escolha das arquiteturas MLP, CNN e LSTM é alinhada com as características do problema de detecção de fraudes nas emissões de ARTs, que combina simplicidade e capacidade de modelar relações complexas. A seleção fundamenta-se em evidências científicas e cases industriais, ou seja, a decisão dos modelos iniciais pode assegurar uma primeira versão do modelo eficaz, escalável e com potencial de evolução técnica com uso futuro de GNNs. Porém, o modelo não necessáriamente será eficaz neste primeiro estágio de implementação, já que são múltiplos fatores envolvidos na eficiência e acurácia do modelo.

## 5.2 Documentação dos Modelos Iniciais de Deep Learning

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

## 5.3 Comparação de Desempenho dos Modelos de Detecção de Fraude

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

## 5.4 Pré-processamento dos Dados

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

# 6. User Stories e Wireframe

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

---

# Sprint 3


# 7. PESTEL 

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
# 8. Business Model Canvas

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
# 9. Modelo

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

## 9.1 Machine Learning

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
# 10. API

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

# 11. Frontend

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

# 12. Atualização do Wireframe

&emsp;&emsp;Este tópico mostra as atualizações feitas em uma página do wireframe. Segue a baixo a atualização do Wireframe

## 12.1 Tela de Input Manual

<p align="center"><strong>Tela de Input Manual</strong></p>
<p align="center">
  <img src="https://res.cloudinary.com/djhunowev/image/upload/v1756930278/P%C3%A1gina_de_Input_Manual_eiklrc.png" alt="Wireframe">
</p>
<p align="center"><em>Fonte: feita por autores</em></p>

&emsp;&emsp;A tela de input manual serve para validar uma única ART e foi pensada para os usuários que não teriam contato com o banco de dados para fazer upload do CSV. Além disso, os campos de input foram pensados de acordo com as informações presentes nas ARTs para evitar erros na análise. Neste sentido, a página inclui:

- Inputs Escritos: os inputs foram separados por "escopo" da informação com o intuito de facilitar o preenchimento, já que são muitos campos, o que pode sobrecarregar o usuário.S
- Inputs Interativos: algumas das caixas de preenchimentos são inputs que tem interações diferentes dos demais, como os de data, que ao clicar abrem um popup com um calendário interativo. Este tipo de input tira um pouco da sobrecarga do usuário durante o preenchimento dos campos.

---

# Sprint 4


 
<a id="10-analise-financeira"></a>
# 13. Análise Financeira 
### 1.1 Introdução

&emsp;&emsp; Esta análise financeira tem como objetivo avaliar a possibilidade de um MVP de inteligência artificial para o CREA-SP, voltado à identificação de possíveis fraudes e insatisfação em ARTs. A iniciativa busca apoiar a priorização de casos e aumentar a eficiência da fiscalização, com ganhos de efetividade e transparência no processo de decisão.
 O proposito desta fase considera um protótipo funcional, com modelos treinados em dados históricos, interface simplificada para os auditores e recursos mínimos de esclarecimento, ainda sem integração plena aos sistemas legados. As perguntas centrais são: qual o investimento necessário, qual o retorno esperado e em que horizonte de tempo.

&emsp;&emsp; A abordagem considera quatro frentes de custos  desenvolvimento do MVP, implantação e capacitação, evolução e manutenção do projeto final, além de serviços de dados e governança e dois blocos de benefícios: diretos (redução de perdas e ganho de produtividade na triagem) e indiretos (melhoria de imagem institucional, organização da base de dados e maior rastreabilidade). Os resultados serão apresentados por ROI e Payback, acompanhados de análise de sensibilidade e cenários para tratar incertezas relevantes (acurácia do modelo, taxa de adoção, volumetria e custos de nuvem). Os princípios, horizonte de 3–5 anos, taxa de desconto e parâmetros econômicos as limitações do MVP serão explicitadas ao longo do documento, preparando o leitor para os tópicos seguintes.

## 13.1 Custos de Implementação Técnica

Os custos de implementação correspondem aos recursos necessários para integrar o modelo de IA aos sistemas do CREA e disponibilizá-lo operacionalmente. Como o desenvolvimento do algoritmo já foi realizado (não houve contratação externa específica para desenvolvimento), não há um gasto direto de desenvolvimento a contabilizar.

- **Infraestrutura de TI**: A implantação nacional exigirá ambiente para hospedar o modelo e processar os dados de milhões de ARTs. Felizmente, modelos de classificação tabular como o XGBoost têm baixa exigência de processamento em tempo real, podendo rodar em servidores convencionais ou instâncias de nuvem de porte médio. É possível aproveitar a infraestrutura existente do CREA-SP, porém talvez seja necessário **dimensionar um servidor dedicado ou serviço de cloud**. Uma opção é utilizar uma máquina virtual em nuvem (por ex., uma instância AWS EC2 padrão) a um custo na ordem de **US$ 100–200 mensais** (aprox. **R$ 500–1.000/mês**), para garantir alta disponibilidade e performance para inferência em lotes diários. Anualmente, isso representaria ~**R$ 6–12 mil** em despesas de infraestrutura. Caso se opte por aquisição de um servidor físico próprio para o CREA, o investimento poderia ser da ordem de **R$ 20–30 mil** (uma única vez), incluindo hardware e softwares de suporte. Além do servidor de produção, deve-se considerar ambientes de teste e homologação, embora estes possam ser virtualizados utilizando recursos já existentes.

- **Implantação e integração**: Há um trabalho de **integração do modelo aos sistemas legados** do CREA (ex.: sistemas de registro de ART, banco de dados de profissionais, aplicativos de fiscalização móvel). Esse esforço envolve desenvolvimento de APIs ou scripts para extrair dados, aplicar o modelo e retornar uma lista de ARTs suspeitas para fiscalização. Embora difícil de precificar precisamente, podemos alocar cerca de **R$ 10–20 mil** para cobrir ajustes de sistemas, testes integrados e eventuais consultorias externas necessárias para garantir que o modelo funcione em todo o *pipeline* (por exemplo, contratação pontual de serviços de nuvem ou licença de algum software específico). Esse valor é condizente com a ordem de grandeza de projetos de IA de pequeno a médio porte, estudos de mercado indicam que **projetos menores de IA partem de ~R$ 50 mil**, enquanto os mais complexos podem superar R$ 1 milhão[[1]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=espec%C3%ADfico%29,um%20investimento%20modesto%20para%20integra%C3%A7%C3%A3o). No nosso caso, como o modelo já está desenvolvido, resta um investimento modesto para integração.

Em suma, somando os componentes acima, o **custo de implementação técnica** para colocar o modelo em operação nacionalmente fica estimado entre **R$ 70 mil e R$ 100 mil**. Essa faixa abrange o valor das horas de trabalho já investidas (embutidas no desenvolvimento), mais os gastos previstos com infraestrutura e integração. Para fins de análise financeira, consideraremos aproximadamente **R$ 80 mil** como o investimento inicial necessário para a implantação técnica do sistema[[2]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Em%20suma%2C%20somando%20os%20componentes,a%20implanta%C3%A7%C3%A3o%20t%C3%A9cnica%20do%20sistema).

## 13.2 Custos Operacionais (Manutenção e Suporte)

Uma vez em produção, o sistema de detecção de fraudes incorrerá em **custos operacionais contínuos**, relacionados à manutenção do software, suporte aos usuários (fiscais e analistas) e eventuais ajustes ou retraining do modelo. Diversas fontes apontam que a **maior parte do custo total de um software ocorre após a implantação**, com a manutenção representando *tipicamente de 15% a 25% do custo de desenvolvimento por ano*[[3]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Uma%20vez%20em%20produ%C3%A7%C3%A3o%2C%20o,em%20manuten%C3%A7%C3%A3o.%20Esse). Considerando nossa estimativa de ~R$ 80 mil de investimento (desenvolvimento + implantação), isso implicaria algo entre **R$ 12 mil e R$ 20 mil por ano** em manutenção. Esse percentual cobre atividades como:

- **Monitoramento e suporte técnico**: Garantir que o sistema permanece estável, que as predições do modelo estão sendo geradas e entregues corretamente aos fiscais, e que eventuais bugs sejam corrigidos prontamente. Isso pode exigir uma pequena equipe de TI de plantão ou dedicada parcialmente. Por exemplo, alocar 10% de um profissional de TI (ou seja, cerca de 4 horas semanais) para monitoramento e suporte já representaria ~R$ 6 mil/ano, considerando um salário na faixa de R$ 5 mil/mês para esse técnico[[4]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=que%20as%20predi%C3%A7%C3%B5es%20do%20modelo,5%20mil%2Fm%C3%AAs%20para%20esse%20t%C3%A9cnico).

- **Atualizações e retraining do modelo**: Ao longo do tempo, pode ser necessário recalibrar o modelo de fraude. Novos padrões de fraude podem surgir e exigirão re-treinamento do algoritmo com dados mais recentes, ou ajuste no *threshold* de decisão conforme mudanças nas metas (por exemplo, se decidir aumentar ainda mais o recall, aceitando mais falsos positivos). Embora o XGBoost seja relativamente estável, *datasets* de fraude costumam evoluir; logo, projeta-se a necessidade de novas iterações do modelo talvez a cada ano. Isso consome horas de um cientista de dados ou analista (por exemplo, 2–4 semanas de trabalho por ano para análise de desempenho e retraining), custando em torno de **R$ 5–10 mil/ano** (usando ~R$ 60/h como base salarial médio[[5]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=aumentar%20ainda%20mais%20o%20recall%2C,20CAGED%29)).

- **Infraestrutura contínua**: Os custos de nuvem ou servidor dedicado já foram mencionados na implementação, mas continuam durante a operação. Assim, se optarmos por cloud (~R$ 8 mil anuais em média) ou depreciarmos um servidor físico ao longo de alguns anos, esse valor deve ser contabilizado como custo operacional anual. Podemos arredondar para **R$ 10 mil/ano** de infraestrutura, incluindo também armazenamento de dados adicionais (logs, resultados, backups) e licenças de software eventualmente necessárias.

- **Suporte aos usuários e treinamento**: Os fiscais e analistas de fiscalização podem precisar ser capacitados no uso do novo sistema (por exemplo, aprender a interpretar as pontuações de risco fornecidas pelo modelo e incorporar isso ao processo de decisão de fiscalização). Haverá um esforço inicial de treinamento (por meio de workshops, materiais ou manuais) e, continuamente, suporte para dúvidas ou coleta de feedback. Este é um custo mais difuso; poderíamos estimar **R$ 5 mil/ano** equivalentes em horas de pessoal do CREA dedicadas a treinamento contínuo e refinamento de procedimentos internos ligados à ferramenta[[6]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,procedimentos%20internos%20ligados%20%C3%A0%20ferramenta). *(Por exemplo, ~50 horas anuais de treinamento/suporte a ~R$ 100/hora, totalizando ~R$ 5 mil.)*

Somando esses itens, o **custo operacional anual** fica em torno de **R$ 20–25 mil**. Para análise, podemos trabalhar com **R$ 20 mil/ano** como estimativa base[[7]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Somando%20esses%20itens%2C%20o%20,pelas%20economias%20geradas%20em%20outras). Cabe ressaltar que isso *não* inclui aumentos significativos de quadro de funcionários; ao contrário, espera-se que o sistema torne a fiscalização mais eficiente **sem necessidade de muitas novas contratações**. De fato, soluções de IA em detecção de fraude costumam reduzir custos operacionais em até ~25% ao automatizar parte das análises[[8]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=eficiente%20sem%20necessidade%20de%20muitas,conforme%20discutiremos%20nos%20ganhos), o que significa que esses gastos de manutenção tendem a ser largamente compensados pelas economias geradas em outras frentes (conforme discutiremos nos ganhos).

## 13.3 Custo de Oportunidade

O *custo de oportunidade* representa o **benefício perdido** por se alocar recursos neste projeto em vez de em outra iniciativa. No caso do CREA, ao priorizar o desenvolvimento e implementação do modelo de fraude, alguns outros projetos possivelmente ficaram em segundo plano (por exemplo, aprimoramentos em sistemas administrativos, novos serviços aos profissionais ou outras modalidades de fiscalização).

Quantificar financeiramente o custo de oportunidade é desafiador, mas podemos refletir sobre *o que foi deixado de implementar* ao focar na solução de fraude. Suponha que, em vez de investir ~R$ 80 mil de esforço e recursos neste sistema, o CREA pudesse ter investido em, digamos, **modernização do portal de serviços ou atendimento ao profissional**. Esse projeto alternativo poderia trazer ganhos diferentes, talvez melhoria de satisfação dos usuários ou economia em atendimento presencial. Entretanto, tais benefícios são qualitativos e de longo prazo. Já o sistema antifraude tem um apelo direto à missão fiscalizatória do Conselho e à proteção da sociedade, além de impactar diretamente a eficiência e resultados da fiscalização.

Em termos práticos, o custo de oportunidade aqui se manifesta principalmente pelo **tempo das equipes internas**: os técnicos e gestores envolvidos no projeto de IA poderiam ter dedicado esse tempo a outras demandas. Se estimamos ~700 horas totais investidas pelas equipes, e assumindo que esses profissionais poderiam gerar valor similar atuando em outro projeto, esse valor (700h * ~R$ 60/h ≈ **R$ 42 mil**) seria a referência de “investimento alternativo” (ou seja, benefício que deixou de ser gerado em outra iniciativa)[[9]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Em%20termos%20pr%C3%A1ticos%2C%20o%20custo,a%20refer%C3%AAncia%20de%20%E2%80%9Cinvestimento%20alternativo%E2%80%9D)[[10]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=projeto%20de%20IA%20poderiam%20ter,a%20refer%C3%AAncia%20de%20%E2%80%9Cinvestimento%20alternativo%E2%80%9D).

Contudo, é importante notar que o projeto de detecção de fraudes alinha-se às prioridades estratégicas do CREA (combater exercício ilegal da profissão e irregularidades), de modo que o custo de oportunidade efetivo é baixo, dificilmente haveria outra iniciativa capaz de gerar um **impacto tão significativo nas métricas-fim** (fiscalizações, infrações evitadas) com igual montante de recurso. Em suma, embora possamos reconhecer que houve renúncia a outras melhorias durante o desenvolvimento do modelo, o ganho esperado com a implementação **compensa largamente** esse custo de oportunidade implícito.

## 13.4 Estimativa de Impacto Positivo em Métricas de Negócio

A implementação do modelo de IA para detecção de fraudes traz impactos diretos em **métricas-chave de desempenho do CREA**, ligadas à sua função fiscalizatória e à eficiência operacional. Destacam-se os seguintes efeitos positivos esperados:

- **Aumento no número de fraudes detectadas (Recall absoluto)**: O principal objetivo do modelo é elevar o *recall* da fiscalização, ou seja, identificar uma parcela muito maior das fraudes que ocorrem. Historicamente, com métodos tradicionais (denúncias e fiscalizações aleatórias), a identificação de fraudes era bastante limitada. Por exemplo, em uma base de mais de 1 milhão de ARTs analisadas, apenas 108 foram rotuladas como fraude confirmada (amostra utilizada no treinamento do modelo) – um recall efetivo de ~0,01%[[11]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=parcela%20muito%20maior%20das%20fraudes,las%2C%20agora%20esse). Com o novo sistema, espera-se detectar muito mais casos. Na fase de validação, o modelo XGBoost alcançou **recall ~0,86 (86%)** para a classe fraude, indicando que a maioria das fraudes presentes nos dados de teste foram capturadas. Em termos práticos, se antes passavam despercebidas, por exemplo, 50% das fraudes (por falta de capacidade de analisá-las), agora esse percentual cai drasticamente. Estudos de mercado corroboram esse ganho: *ferramentas avançadas de análise podem elevar as taxas de detecção de fraude em cerca de 15–20% em relação aos métodos tradicionais*[[12]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,vezes%2C%20n%C3%A3o%20apenas%20em%20percentuais). Ou seja, se uma fiscalização manual detectava 100 casos por ano, uma solução de IA semelhante poderia elevar para ~118 casos (18 a mais). No nosso caso, dada a base de atuação nacional e o cenário prévio de baixíssima detecção, o salto proporcional tende a ser ainda maior (podendo ser de várias vezes, não apenas em percentuais).

- **Cobertura mais ampla sem aumentar custos**: Com a priorização inteligente proporcionada pelo modelo, cada fiscal pode cobrir muito mais registros de ART. Conforme citado, o CREA-SP elevou suas operações de fiscalização para **774 mil ações em 2023**, ante 462 mil em 2022, mantendo (e até superando) suas metas[[13]](https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes/#:~:text=Ano%20a%20ano%2C%20o%20Crea,mil%2C%20executando%20462%20mil%20opera%C3%A7%C3%B5es)[[14]](https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes/#:~:text=dispon%C3%ADveis%20em%20todas%20as%20unidades,dispon%C3%ADvel%20para%20Android%20e%20iOS). Parte desse aumento deveu-se à tecnologia que *focaliza os casos suspeitos*, permitindo otimizar o trabalho em campo. Métricas de **produtividade** como *ações de fiscalização por fiscal* ou *percentual do universo fiscalizado* melhoram significativamente. Podemos definir como indicador a **taxa de cobertura das ART fiscalizadas**: se existem X ARTs emitidas no período, quantas foram verificadas pelo sistema (seja automaticamente ou via inspeção humana orientada pelo sistema). Com o auxílio da IA, espera-se que praticamente **100% das ARTs sejam analisadas automaticamente** (pelo menos em termos de passar pelo filtro do modelo), e os fiscais concentram suas visitas nos ~5–10% mais suspeitos. Assim, a cobertura efetiva (ações sobre o total de ARTs emitidas) tende a ir a níveis muito altos, diferentemente do cenário anterior em que apenas uma fração pequena era inspecionada devido a limitações de pessoal. Em resumo, a **eficiência operacional** (ações por recurso empregado) cresce. Um exemplo real: a presidente do CREA-SP destacou que o uso de tecnologias de apoio foi *fundamental* para os números expressivos alcançados[[15]](https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes/#:~:text=%E2%80%9CO%20planejamento%2C%20as%20parcerias%20com,j%C3%A1%20est%C3%A3o%20otimizando%20os%20resultados)[[16]](https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes/#:~:text=afirma%20a%20presidente%20do%20Crea,j%C3%A1%20est%C3%A3o%20otimizando%20os%20resultados).

- **Redução de falsos negativos (fraudes não detectadas)**: Diretamente ligado ao recall, uma métrica crítica é o número de fraudes que passam sem identificação (*false negatives*). O modelo visa minimizar esse número. No contexto de negócio, isso significa **reduzir drasticamente o risco de exercícios ilegais não serem coibidos**. Em outras palavras, aumenta-se a **taxa de conformidade** no mercado: mais obras e serviços irregulares serão flagrados, elevando a proporção de atividades fiscalizadas que estão regulares. Essa métrica pode ser vista como *percentual de conformidade após fiscalização*, ou *fraudes evitadas*. Espera-se que, com a ferramenta, a maior parte das atividades irregulares seja enfim detectada e posteriormente regularizada ou punida, diminuindo a incidência de irregularidades ao longo do tempo (efeito dissuasório).

- **Diminuição de falsos positivos para o time de fiscalização**: Embora o foco seja maximizar fraudes encontradas mesmo que ocasione alguma inspeção improdutiva (falso positivo), o uso de IA bem calibrada também **reduz falsos alarmes comparado a regras manuais**. Em sistemas financeiros, por exemplo, IA consegue *reduzir falsos positivos em 20% a 50%* ao mesmo tempo em que aumenta as detecções[[17]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=improdutiva%20,por)[[18]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=consegue%20,cada). No caso do CREA, isso significa que os fiscais gastarão menos tempo investigando casos totalmente regulares (o “tiro no escuro” diminui). A métrica *precisão das inspeções* melhora – a precisão do modelo de fraude ficou em torno de 54% nos testes iniciais, mas com o ajuste de *threshold* para atender limites operacionais, pode-se atingir uma precisão efetiva maior (por exemplo, se revisarem apenas o top 5% mais suspeito, a precisão pode chegar a, digamos, 70% naquela faixa). Isso se traduz em **melhor uso do tempo**: cada visita de fiscalização tem maior probabilidade de encontrar algo errado, evitando deslocamentos e esforços desperdiçados.

- **Melhoria de indicadores de qualidade e confiança**: Indiretamente, o sucesso do sistema antifraude pode elevar indicadores institucionais como a **confiança da sociedade no Conselho** e a **sensação de punição aos infratores**. Embora difíceis de mensurar numericamente, métricas como *índice de satisfação dos profissionais registrados* ou *índice de percepção de valor da anuidade* podem melhorar se o CREA demonstra efetividade na sua fiscalização (afinal, profissionais e empresas idôneas se beneficiam quando a concorrência desleal e o exercício ilegal são coibidos). Esses ganhos de imagem e credibilidade são **benefícios intangíveis** importantes a mencionar, ainda que não entrem diretamente no ROI financeiro.

Em resumo, as métricas de negócio impactadas positivamente incluem: **número absoluto de fraudes identificadas**, **percentual de fraudes identificadas (recall)**, **número de fiscalizações realizadas (cobertura)**, **produtividade por fiscal**, **taxa de êxito das fiscalizações (precisão)** e **indicadores de conformidade e reputação**. Todas apontam para um cenário em que o CREA conseguirá **fazer muito mais (e melhor) com praticamente os mesmos recursos**, graças à inteligência artificial. Esse é exatamente o tipo de melhoria relatado por organizações que adotam IA: por exemplo, instituições financeiras relatam até *37% de aumento na precisão da detecção de fraudes* com IA[[18]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=consegue%20,cada)[[19]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=por%20organiza%C3%A7%C3%B5es%20que%20adotam%20IA%3A,s%C3%A3o%20ating%C3%ADveis%20com%20tais%20tecnologias), confirmando que melhorias substanciais de desempenho são atingíveis com tais tecnologias.

## 13.5 Projeção de Ganhos Diretos e Indiretos

Para avaliar o retorno, é necessário quantificar os **ganhos financeiros diretos e indiretos** proporcionados pela solução antifraude. Seguem as principais categorias de benefícios, com estimativas baseadas nas métricas descritas anteriormente.

**Premissas e parâmetros-chave para as projeções:**

| Parâmetro                             | Valor adotado                  | Fonte/Referência                                                                                                                                                                                                                                                                                   | Sensibilidade – impacto se alterado (exemplo)                                    |
| -------------------------------------- | ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| **Investimento inicial** do projeto    | ~**R$ 80 mil** (único)        | Estimativa de integração e infra (CREA-SP)[[2]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Em%20suma%2C%20somando%20os%20componentes,a%20implanta%C3%A7%C3%A3o%20t%C3%A9cnica%20do%20sistema)                                                                                                     | +10% investimento (R$ 88 mil) → *payback* +~1 mês (ROI anual ~–10% relativo)  |
| **Custo operacional anual**            | ~**R$ 20 mil/ano**             | Projeção manutenção 15–25% do dev.[[3]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Uma%20vez%20em%20produ%C3%A7%C3%A3o%2C%20o,em%20manuten%C3%A7%C3%A3o.%20Esse)[[7]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Somando%20esses%20itens%2C%20o%20,pelas%20economias%20geradas%20em%20outras) | +20% custos (R$ 24 mil) → ganho líquido anual ≈ R$ 276 mil (vs. 280 mil)      |
| **Aumento na detecção de fraudes**   | **+15% casos** (cenário base) | Benchmark setorial 15–20% melhoria[[12]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,vezes%2C%20n%C3%A3o%20apenas%20em%20percentuais)                                                                                                                                                             | –5 p.p. (detecção +10%) → ROI anual ~230% (vs. ~350% base)                   |
| **Valor médio da multa** (infração) | ~**R$ 1.500**                  | Tabela Confea 2025[[20]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,20)                                                                                                                                                                                                                            | +10% valor (R$ 1.650) → receita de multas +10% (~R$ 330 mil/ano)                 |
| **Custo por fiscalização em campo**  | ~**R$ 50** por visita          | Estimativa (combustível, diárias)[[21]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=de%20deslocamento%20e%20inspe%C3%A7%C3%A3o%20em,Esses%20valores%20podem%20n%C3%A3o)                                                                                                                            | +10% custo (R$ 55) → economia logística –10% (R$ 45 mil vs. R$ 50 mil)        |
| **Inflação (IPCA anual)**            | **5% a.a.**                    | IBGE – IPCA 12m (ago/2025)[[22]](https://www.ibge.gov.br/explica/inflacao.php#:~:text=%2A%20,12%20meses)                                                                                                                                                                                          | +2 p.p. (7% a.a.) → valor presente (VP) 3 anos ~5% menor (ROI acumulado ~–20%) |

**1. Ganhos diretos (quantificáveis financeiramente):**

- **Receita de multas aplicadas**: Quando uma irregularidade é constatada (por exemplo, exercício ilegal da profissão, falta de ART, obra sem responsável técnico), o CREA pode emitir um *Auto de Infração* com multa ao responsável (seja pessoa física ou jurídica). Os valores dessas multas são estabelecidos pelo Confea e atualizados anualmente. Para 2025, por exemplo, infrações típicas como exercício ilegal têm multas variando de aproximadamente **R$ 859 até R$ 2.864**, dependendo da gravidade (alíneas "B", "C" e "D" do Art. 73 da Lei 5.194)[[20]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,20). Podemos considerar **~R$ 1.500** como valor médio de multa por infração (uma cifra conservadora dentro desse intervalo).

**Atualmente**, a fiscalização dos CREAs já identifica milhares de irregularidades por ano, mas muitas passam despercebidas. Por exemplo, em 2024 o Crea-MG registrou **mais de 16 mil irregularidades** em obras e serviços no estado[[23]](https://colunaluiztito.com.br/cidades/crea-mg-intensifica-fiscalizacao-e-identifica-mais-de-16-mil-irregularidades-em-2024/#:~:text=Em%202024%2C%20o%20Conselho%20Regional,594%20autos%20de%20infra%C3%A7%C3%A3o), e o Crea-ES emitiu **7.052 autos de infração** por exercício ilegal da profissão apenas no ano de 2023[[24]](https://portal.creaes.org.br/2023-consolidou-atuacao-do-crea-es-em-favor-dos-profissionais-e-em-defesa-da-sociedade/#:~:text=,Houve%20um%20aumento%20de). Ainda assim, esses números correspondem a uma fração do total de ARTs emitidas – evidenciando que muitas possíveis fraudes não são detectadas. *(Na nossa base de treinamento, apenas 108 fraudes confirmadas foram identificadas em >1 milhão de ARTs, ~0,01%.)* Com a IA, espera-se elevar substancialmente esse índice de detecção. **Assim**, se o sistema permitir identificar, digamos, **200 fraudes adicionais por ano** em todo o Brasil (número factível dado o aumento da cobertura, podendo até ser maior), isso geraria **~R$ 300.000/ano** em multas. Se forem **500 casos/ano**, seriam **~R$ 750.000/ano**. Ressalta-se que esse ganho vai diretamente aos cofres do Sistema Confea/CREA como receita de penalidades. Mesmo considerando inadimplências ou recursos, é um montante significativo. Antes do modelo, grande parte dessas multas nem existiria (pois os casos não seriam descobertos), logo é um **ganho totalmente novo** viabilizado pela IA.

- **Economia com redução de fraudes (“losses avoided”)**: Outra forma de ver o ganho direto é pelo *custo evitado* que fraudes causariam. Em certos setores (financeiro, seguros), calcula-se quanto em perdas monetárias a prevenção de fraude economiza. No contexto do CREA, as “perdas” poderiam ser interpretadas como **custos sociais e econômicos de obras irregulares**, por exemplo, acidentes, retrabalhos ou concorrência desleal. Cada fraude evitada (ou coibida a tempo) pode impedir um prejuízo maior para a sociedade – pense em uma obra mal feita que colapsaria, ou um leigo executando um serviço de engenharia que resultaria em problemas. É difícil atribuir um valor monetário a cada caso, mas podemos considerar que evitar essas situações poupa recursos públicos e privados no longo prazo (evitando despesas de reparo, processos judiciais, etc.). Ainda que não entremos esses benefícios no cálculo financeiro direto, vale mencioná-los qualitativamente: **prevenir fraudes tende a be muito mais barato do que remediar consequências**.

Estudo da Forrester aponta que sistemas de IA reduzem perdas com fraude em **15–25%** em relação a métodos tradicionais[[25]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=vale%20mencion%C3%A1,gastos%20associados%20a%20esses%20problemas). Para ter uma ideia quantitativa, podemos usar algumas aproximações: um levantamento do Hospital das Clínicas de São Paulo indicou que cada trabalhador da construção civil gravemente acidentado gera cerca de **R$ 68 mil** em custos médicos e previdenciários[[26]](https://www.sinait.org.br/noticia/3030/os-custos-humanos-e-economicos-dos-acidentes-de-trabalho#:~:text=O%20HC%20fez%20uma%20estimativa,acidentes%2C%20n%C3%A3o%20%C3%A9%20poss%C3%ADvel%20calcular). Ou seja, **evitar um único acidente sério já poupa dezenas de milhares de reais** em despesas públicas e privadas. Se uma fiscalização mais efetiva prevenir, por exemplo, 10 acidentes graves ao ano (graças à regularização de obras perigosas antes que causem danos), isso representaria ~**R$ 680 mil** economizados em tratamento, indenizações e prejuízos. **Traduzindo para nossa análise**: suponha que as fraudes em ART, se não detectadas, poderiam gerar algo como R$ 1 milhão em “dano” agregado por ano (soma de multas não cobradas, gastos com acidentes e problemas decorrentes, etc.). Uma redução de 20% nesses eventos problemáticos implicaria cerca de **R$ 200 mil/ano economizados** em gastos associados a tais problemas. *Esse valor é hipotético, mas plausível diante dos custos médios de acidentes e irregularidades não evitadas.* Em suma, há um benefício financeiro indireto considerável ao prevenir fraudes, embora difícil de medir com exatidão.

- **Eficiência operacional (economia de recursos)**: Com a automação inteligente, **ganha-se tempo** dos fiscais e da estrutura do CREA. Dois cenários de economia direta ocorrem: (a) **evitar contratações adicionais** – apesar do aumento do volume de fiscalizações, o CREA não precisará contratar o equivalente a dezenas de novos fiscais, pois o sistema supre parte da necessidade. Estimando grosseiramente, para aumentar em 67% as ações de fiscalização sem IA, talvez fosse preciso expandir o quadro de fiscais em proporção similar. Se o CREA-SP tem, por exemplo, 200 agentes de fiscalização, seriam precisos mais ~134 para atingir +67% de ações. Cada fiscal pode custar (salário + encargos) ~R$ 100 mil/ano. Portanto, *teoricamente* evitar-se-ia um custo de 134 * R$ 100k = **R$ 13,4 milhões/ano** só em SP[[27]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Estimando%20grosseiramente%2C%20para%20aumentar%20em,de%20reais%20em%20folha%20de). Claro que essa conta é hipotética, pois na prática não se contrataria tanto – sem IA eles simplesmente não conseguiriam fazer 774 mil ações. Ainda assim, é válido dizer que a IA equivale a **um aumento de produtividade que geraria milhões de reais em folha de pagamento se fosse obtido apenas via contratações**. *Em outras palavras, esse* *R$ 13,4 milhões* *representa um ganho potencial máximo de produtividade, não uma economia direta no orçamento – não incluímos tal valor na soma de benefícios financeiros, servindo apenas para ilustrar a magnitude do impacto.*

(b) **Redução de despesas de deslocamento e inspeção em vão** – concentrando esforços nos alvos certos, economiza-se combustível, diárias e tempo que seriam gastos vistoriando obras/projetos onde não havia nenhuma irregularidade. Cada fiscalização em campo tem um custo (veículo, combustível, desgaste, hora do fiscal). Se reduzirmos drasticamente as visitas “sem achados” (falsos alarmes), essa logística fica mais enxuta. Suponha que cada fiscalização custe **R$ 50** entre combustível e outros insumos; se **1.000 visitas desnecessárias** forem evitadas por ano graças à filtragem inteligente do modelo, são **R$ 50.000** poupados[[21]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=de%20deslocamento%20e%20inspe%C3%A7%C3%A3o%20em,Esses%20valores%20podem%20n%C3%A3o). Esses valores podem não aparecer explicitamente no orçamento, but representam **recursos liberados para outras atividades**. De modo geral, a *automação de análise de fraude com IA pode reduzir custos operacionais em ~25%* segundo análise da McKinsey[[28]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=aparecer%20explicitamente%20no%20or%C3%A7amento%2C%20mas,parte%20da%20triagem%20%C3%A9%20automatizada), pois diminui trabalho manual e retrabalho. Isso está alinhado ao nosso caso, em que parte da triagem é automatizada e a equipe foca onde realmente importa.

Em suma, quantificando **ganhos diretos anuais**: temos potencialmente **R$ 300–750 mil em multas** (receita nova) + **R$ 200–300 mil em perdas evitadas** + **economias operacionais** na casa de **dezenas a algumas centenas de milhares** (difícil somar precisamente). Mesmo tomando a estimativa mais conservadora – digamos, **~R$ 300 mil/ano de benefício financeiro direto** –, já excede em muito o custo operacional anual (~R$ 20 mil) e compensa rapidamente o investimento inicial (~R$ 80 mil). Em cenário mais otimista (e talvez realista) esse benefício direto poderia chegar a **meio milhão de reais ou mais por ano**.

**2. Ganhos indiretos (benefícios não financeiros ou de difícil mensuração):**

- **Melhoria da segurança e qualidade em obras/serviços**: Ao evitar que obras sejam realizadas sem acompanhamento técnico, o projeto contribui para reduzir riscos de acidentes, falhas estruturais e outros problemas. O benefício aqui é proteger vidas e patrimônios, algo de valor incalculável. Por exemplo, coibir um *falso engenheiro* de assinar projetos pode evitar futuramente um colapso de estrutura. Embora não entre na contabilidade financeira, esse é o cerne da missão da autarquia e **justifica socialmente o investimento**. *Como* *ROI social***, podemos estimar que uma redução de** 10% **na incidência de acidentes de trabalho graves (devido à maior regularidade e supervisão técnica induzidas pelo projeto) representaria uma grande economia de recursos públicos e privados: cada acidente sério na construção civil tem um custo médio de** ~R$ 68 mil **em tratamento, seguro e previdência**[[26]](https://www.sinait.org.br/noticia/3030/os-custos-humanos-e-economicos-dos-acidentes-de-trabalho#:~:text=O%20HC%20fez%20uma%20estimativa,acidentes%2C%20n%C3%A3o%20%C3%A9%20poss%C3%ADvel%20calcular)**; logo, evitar** 10 acidentes **desse porte pouparia cerca de** R$ 680 mil **para a sociedade. Esses ganhos não entram nas contas de ROI financeiro, mas reforçam o impacto positivo** intangible** da iniciativa.

- **Aumento da confiança e da imagem institucional**: Um CREA que demonstra alta eficiência em fiscalização tende a ganhar credibilidade junto à sociedade e à classe profissional. Isso pode se refletir em métricas como satisfação dos profissionais e empresas registradas, maior adesão ao registro (menos tentativas de atuar à margem), e maior apoio dos órgãos públicos e da população. Em termos práticos, isso **fortalece o valor percebido das anuidades** pagas – os profissionais veem retorno na forma de um mercado mais justo. Poderíamos considerar que essa melhor imagem ajuda a evitar inadimplência de anuidades ou fuga de registros, o que indiretamente garante a **manutenção da base de receitas do Conselho**. Novamente, é difícil quantificar, mas um ambiente com menos fraude tende a ser mais **saudável economicamente para todos**.

- **Efeito educativo e dissuasório**: Com o aumento das fraudes detectadas e punidas, cria-se um *efeito dissuasório*: outros potenciais infratores pensarão duas vezes antes de arriscar, sabendo que há um “algoritmo vigilante” em operação. Ao longo de alguns anos, isso pode levar à **queda na taxa de tentativa de fraude**, o que paradoxalmente reduziria a quantidade de multas aplicadas, mas significaria sucesso da política (maior conformidade espontânea no setor). Em âmbito financeiro, menos fraude também pode significar **menos gastos futuros com investigações especiais ou crises** (por exemplo, gastos emergenciais reagindo a um desastre causado por obra irregular). Em suma, investe-se agora para poupar muito mais adiante.

- **Reutilização da tecnologia em outras frentes**: O know-how adquirido com este projeto de IA pode ser aproveitado pelo CREA e até por outras regionais e pelo Confea para soluções similares (ex.: detecção de inconsistências em registros de empresas, predição de demanda de fiscalizações, identificação de obras sem ART, etc.). Isso multiplica o valor do investimento inicial, que **gera conhecimento interno** e abre portas para inovação contínua. Não é um ganho financeiro imediato, mas aumenta a capacidade tecnológica da instituição – algo estratégico no longo prazo.

Em resumo, os ganhos diretos em *Reais* são altamente positivos e facilmente superam os custos anuais do projeto, enquanto os ganhos indiretos reforçam a relevância da iniciativa para a missão institucional e para a sociedade. Mesmo em uma análise conservadora, a relação **benefício-custo** tende a ser muito favorável.

## 13.6 Consideração de Cenários (Otimista, Conservador, Pessimista)

Ao projetar o futuro do projeto, é prudente considerar diferentes cenários, variando premissas sobre eficácia do modelo e contexto operacional. Abaixo delineamos três cenários – **otimista**, **conservador** e **pessimista** – e como os custos e benefícios podem se comportar em cada um. Incorporamos uma margem de erro de ±5% no aumento de detecção para refletir incertezas (por exemplo, variações entre dados reais vs. teste), ajustando os ganhos diretos em aproximadamente ±R$ 50 mil/ano no cálculo conservador.

| Cenário        | Aumento de Detecção (fraudes identificadas) | Ganhos Anuais Diretos **(R$ mil)** | Custos Oper. Anuais **(R$ mil)** | **Benefício Líquido** (R$ mil/ano) | *Payback* Estimado     | ROI Anual Estimado (%) |
| --------------- | --------------------------------------------- | ---------------------------------- | -------------------------------- | ------------------------------------ | ---------------------- | ---------------------- |
| **Otimista**    | +50% (±5 p.p., ou seja 45–55%)             | 600–800 (detecção muito alta)  | ~20 (controle total)             | ~580–780                           | Imediato (< 3 meses) | > 500%                |
| **Conservador** | +15–20% (±5 p.p., i.e. 10–25%)           | ~300 (±50)                        | 20–25 (manutenção padrão)   | ~280 (±50)                          | < 1 ano              | 300–400%             |
| **Pessimista**  | +5–10% (±5 p.p., i.e. 0–15%)             | 100–150 (detecção baixa)       | 30–40 (mais suporte)           | ~60–120                            | 2–3 anos             | ~100% (após 2 anos)   |

- **Cenário Otimista:** Neste panorama, o modelo tem desempenho **acima do esperado** e é plenamente adotado em todo o país. Assume-se que a detecção de fraudes melhora substancialmente, por exemplo, **+50% de casos identificados** em comparação aos métodos antigos (valor suportado por estudos que apontam até 50% de aumento na taxa de detecção com IA[[29]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,2050), margem de erro ±5 p.p.). Os fiscais confiam e utilizam ativamente as recomendações do sistema, resultando em altíssimo recall e ainda mantendo bons níveis de precisão (poucos falsos alarmes). Nesse cenário, podemos supor que os **ganhos anuais diretos** fiquem na faixa superior das estimativas: ~**R$ 600–800 mil/ano** (muitas multas aplicadas e economia máxima em operações). Ao mesmo tempo, os **custos operacionais** se mantêm controlados (~R$ 20 mil/ano) e não ocorrem grandes despesas extras inesperadas. A imagem do CREA melhora sensivelmente e a taxa de fraudes cai com o tempo (diminui um pouco a receita de multas futuramente, mas dentro de um contexto positivo de conformidade crescente). Este cenário prevê **ROI altíssimo** e **payback praticamente imediato**, consolidando o projeto como um grande sucesso.

- **Cenário Conservador:** Considera um desempenho dentro do esperado, com algumas limitações práticas. O modelo funciona bem, mas pode requerer ajustes no início, e a adoção pelos fiscais ocorre de forma gradual (alguma resistência inicial ou curva de aprendizado). Projetamos uma melhoria de detecção de fraudes em torno de **15–20%** (em linha com relatórios do setor financeiro para ferramentas de ponta[[12]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,vezes%2C%20n%C3%A3o%20apenas%20em%20percentuais), margem de erro ±5 p.p.). Os ganhos financeiros acontecem, porém próximos ao patamar base estimado, digamos, **~R$ 300 mil/ano** em benefícios tangíveis (com margem de erro ±R$ 50 mil para refletir variações na eficácia). Os custos operacionais mantêm-se em ~R$ 20–25 mil/ano; talvez ocorra algum gasto adicional pequeno não previsto (por exemplo, necessidade de contratar um serviço de dados externo ou horas extras de TI), mas nada que mude drasticamente o total. Nesse cenário, o ROI é **bastante positivo e robusto**, embora não tão espetacular quanto no otimista. O *payback* do investimento inicial ocorre **dentro do primeiro ano** (ou em torno de 12 meses no máximo). A longo prazo, mantém-se um fluxo de benefício estável e o modelo torna-se parte do processo padrão de fiscalização. É um cenário de sucesso moderado, onde as metas principais (alto recall, custo controlado) são atingidas em boa medida.

- **Cenário Pessimista:** Contempla possíveis contratempos ou resultados abaixo do esperado. Por exemplo, o modelo pode enfrentar **dificuldades de generalização** ao ser implantado em outras regionais (talvez diferenças nos dados de outros estados, ou fraude “adversária” mudando de comportamento). Poderia haver um **aumento de falsos positivos** maior que o tolerado, fazendo os fiscais perderem confiança na ferramenta inicialmente. Nesse caso, talvez o *threshold* tenha de ser ajustado para ser mais conservador, reduzindo o recall efetivo. Suponhamos que o ganho em detecção seja mínimo, algo como **5–10% a mais** de casos identificados apenas (com margem de erro ±5 p.p.). Isso significaria ganhos financeiros modestos, talvez **~R$ 100–150 mil/ano** em multas e eficiências. Ao mesmo tempo, os custos operacionais poderiam ficar **ligeiramente maiores que o previsto**: por exemplo, necessidade de **mais esforço de manutenção** (se muitos falsos positivos, a equipe de dados teria que refinar o modelo constantemente, incorrendo em mais horas de trabalho) ou até investimento em *data enrichment* (novas bases de dados para melhorar o algoritmo). Podemos imaginar os custos subindo para **R$ 30–40 mil/ano** nesse cenário pessimista. Ademais, poderíamos incluir no pessimismo alguma **falha de integração** inicial que exija um gasto extra de consultoria ou uma atualização de sistema, elevando o investimento inicial de R$ 80 mil para algo como R$ 100 mil. Com ganhos menores e custos um pouco maiores, o *payback* ainda assim ocorreria, porém mais lentamente, possivelmente em **2 a 3 anos**. O ROI ainda seria positivo em horizonte de alguns anos (afinal, o projeto se paga antes do fim de sua vida útil), mas **baixo no primeiro ano** (próximo de 0% ou modestamente positivo). Importante: mesmo neste cenário menos favorável, dificilmente o projeto daria *prejuízo* significativo, pois os custos absolutos são baixos em relação ao orçamento do CREA, e alguns benefícios intangíveis (ex.: evitar um escândalo de fraude) não têm valor imediato mas são importantes. A gestão de riscos neste cenário envolve investir mais em treinamento dos usuários, calibragem do modelo e possivelmente **combinar a IA com revisão humana mais intensiva** até ganhar acurácia e confiança.

Em resumo, analisando os cenários: **no pior caso** o projeto ainda se paga, apenas com retorno modesto e demorado; **no caso médio** ele se paga rapidamente e gera economia e eficácia notáveis; **no melhor caso** ele transforma radicalmente a produtividade da fiscalização com um retorno excepcional. Essa análise de sensibilidade reforça a robustez da iniciativa – mesmo variando premissas, não há indicativo de perdas financeiras, apenas variação no tamanho do ganho. *Vale notar que muitas fontes relatam casos reais de ROI elevado com IA*: por exemplo, o Itaú-Unibanco obteve **ROI de 285%** in projetos de automação com IA (incluindo melhorias de fraude)[[30]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,A3o)[[31]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,A3o), o que mostra que retornos na casa de múltiplos do investimento *são plausíveis*.

## 13.7 Cálculo do Payback e ROI do Projeto

Com os custos e benefícios estimados, podemos calcular indicadores financeiros básicos para a iniciativa, em particular o **tempo de payback** (retorno do investimento) e o **ROI (Return on Investment)**. Para estimativas que envolvem mais de 1 ano, incorporamos o desconto pela inflação medida pelo IPCA (Índice de Preços ao Consumidor Amplo). Utilizamos a taxa acumulada de 12 meses até agosto de 2025 de **5,13%** como base anual (arredondada para **5%** para simplificação nos cálculos de longo prazo), conforme dados oficiais do IBGE[[22]](https://www.ibge.gov.br/explica/inflacao.php#:~:text=%2A%20,12%20meses). Isso ajusta os fluxos futuros para valor presente, refletindo a erosão do poder de compra no período.

Tomemos como referência o **cenário conservador** (mais provável): **investimento inicial ~R$ 80 mil**, **custo operacional ~R$ 20 mil/ano**, **benefício financeiro ~R$ 300 mil/ano** (com margem de erro de ±R$ 50 mil, refletindo a variação no aumento de detecção de 10–25% discutida). Supondo que esses ganhos comecem a ser realizados já no primeiro ano de operação nacional, podemos esboçar os cálculos:

- **Payback:** é o tempo necessário para os benefícios acumulados cobrirem o investimento. No caso, no primeiro ano o fluxo de caixa do projeto seria: –R$ 80 mil (investimento inicial) + (R$ 300 mil ganhos – R$ 20 mil custos) = **+R$ 200 mil** de saldo positivo. Ou seja, **em menos de 1 ano o investimento já se pagou**. Na verdade, o payback ocorre ainda dentro do *primeiro trimestre de operação*, pois R$ 80 mil investidos comparados a ~R$ 25 mil de ganho líquido por mês (300/12) indicam cerca de **3 a 4 meses** para recuperar o valor. Em termos de *payback descontado* (considerando o IPCA de ~5% a.a.), a diferença seria mínima dada a alta margem de retorno; o payback talvez se estenda para ~4 meses em vez de 3, devido à pequena depreciação do valor futuro. De toda forma, o projeto tem **payback extremamente rápido**, praticamente *imediato* no contexto anual. (Com a margem de erro nos ganhos ±R$ 50 mil, o payback poderia variar entre ~2,5 e ~5 meses).

- **ROI (Retorno sobre Investimento):** Geralmente calculado como (Benefício Líquido / Custo Total) * 100%. No primeiro ano, o benefício líquido seria R$ 300k (ganho) – R$ 20k (custo operacional) = **R$ 280 mil** (podendo variar ~±R$ 50 mil), contra um investimento de R$ 80k. Então ROI ≈ 280/80 = 3,5, que em percentual é **350% de retorno** no primeiro ano (variação possível de ~+/-62,5 pontos percentuais, ou seja, ~287,5% a ~412,5%). Isso significa que obteve-se 3,5 vezes o valor investido em ganhos líquidos.

Para ilustrar o cálculo do ROI incluindo um horizonte de 3 anos com ganhos recorrentes similares (descontados pelo IPCA de 5% a.a.), apresentamos a tabela abaixo. Assumimos fluxos de benefício **líquido** anual de R$ 280 mil (base conservadora), ocorrendo no final de cada ano. O **valor presente (VP)** é calculado como Benefício ÷ (1 + taxa_IPCA)^n, onde *n* é o número do ano. A margem de erro (±R$ 50 mil no benefício bruto, propagando para líquido ±R$ 50 mil) é incorporada nas colunas mín/máx para dar uma ideia do intervalo de resultados.

| Ano                   | Benefício Líquido Anual (R$ mil) | Benefício Líquido – *Mín* (R$ mil) | Benefício Líquido – *Máx* (R$ mil) | **Valor Presente** (VP @5% a.a.)    | VP – Mín                     | VP – Máx                       |
| --------------------- | ---------------------------------- | --------------------------------------- | --------------------------------------- | ----------------------------------- | ------------------------------- | --------------------------------- |
| 1                     | 280                                | 230                                     | 330                                     | 280,00                              | 230,00                          | 330,00                            |
| 2                     | 280                                | 230                                     | 330                                     | 266,67                              | 219,05                          | 314,29                            |
| 3                     | 280                                | 230                                     | 330                                     | 253,97                              | 208,62                          | 299,32                            |
| **Total (3 anos)**    | –                                | –                                     | –                                     | **800,64**                          | 657,67                          | 943,61                            |
| **ROI acumulado** (%) | –                                | –                                     | –                                     | **(800,64 – 80)/80 * 100 = 901%** | (657,67 – 80)/80 * 100 = 723% | (943,61 – 80)/80 * 100 = 1.079% |

*Nota:* VP = Σ [Benefício ÷ (1 + 0,05)^n] para *n*=1 a 3. O ROI acumulado (%) é calculado como  .

Mesmo no cenário pessimista delineado (ganhos líquidos talvez próximos de R$ 80 mil anuais e custos ligeiramente maiores), ainda teríamos ROI ~0% no primeiro ano (break-even) e possivelmente ~100% em dois anos. Já no cenário otimista, como exercício: se ganhos líquidos ~R$ 580k/ano e custo ~R$ 20k, o ROI anual chegaria a **((580)/80)*100% ≈ 725%** apenas no primeiro ano – algo impressionante. Em qualquer dos casos realistas, o ROI do projeto é muito superior ao de investimentos tradicionais ou iniciativas convencionais de TI. Um ROI de **três dígitos percentuais** ao ano é um excelente indicador de eficiência do investimento.

Para complementar, podemos comparar com benchmarks: como mencionado, o setor bancário tem reportado ROI na faixa de **200–300%** em IA[[32]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,A3o), portanto nossos números (200–700% dependendo do cenário) estão na mesma ordem de magnitude ou acima – o que faz sentido dado o **baixo custo absoluto** do projeto e o alto impacto possível. Vale lembrar que o ROI financeiro não captura todos os benefícios (os intangíveis não entram na conta), então o *retorno social* e operacional é ainda maior do que o medido em reais.

**Observação:** Ao calcular o ROI, assumimos que a estrutura do CREA continuará arcando normalmente com salários dos fiscais, viaturas, etc., independentemente do sistema – ou seja, esses custos de operação já existem com ou sem o projeto. Portanto, não os contabilizamos como "custo do projeto" em si, mas sim consideramos apenas os gastos incrementais (investimento e manutenção da IA). Isso faz o ROI parecer alto, mas é correto, uma vez que o investimento incremental é baixo e não requer ampliações significativas de estrutura. Em outras palavras, o projeto **aproveita a capacidade instalada** e potencializa sua produtividade.

**Tempo de Retorno:** Consolidando os resultados, a **recuperação do investimento inicial acontece em menos de um ano (praticamente no primeiro trimestre)** e o **ROI anualizado esperado gira em torno de 300–400% no cenário base**, podendo ser menor (~100% a.a.) no pior caso ou muito maior (>500% a.a.) no melhor caso. Esses números indicam uma **excelente viabilidade financeira** para o projeto.

## 13.8 Pontos de Incerteza e Variáveis Críticas

Apesar do cenário promissor, convém destacar alguns pontos de atenção – fatores críticos que podem impactar os resultados financeiros e operacionais do projeto:

- **Qualidade e disponibilidade de dados nas outras regionais:** O modelo foi desenvolvido e validado com dados do CREA-SP. Ao expandir nacionalmente, pode haver diferenças nos padrões de preenchimento de ART, em práticas regionais, ou até em tipos de fraude predominantes em certos estados. Se os dados de entrada não forem consistentes ou se o modelo não captar nuances locais, seu desempenho (recall/precisão) pode variar. Isso implica possivelmente a necessidade de **re-treinamento com dados de outros CREAs** ou ajustes de parâmetros. Um decréscimo de desempenho reduziria os ganhos previstos, por isso monitorar a generalização do modelo é fundamental.

- **Adoção pelos usuários (fiscais e gestores):** A eficácia real depende de como os fiscais usarão as indicações do modelo. Há um componente de **gestão de mudança**: alguns profissionais podem inicialmente desconfiar das “listas de suspeitos” geradas automaticamente. Se ignorarem as recomendações ou não derem prioridade a elas, o impacto diminui. É crucial, então, **engajar os usuários** – com treinamento adequado, demonstração de casos de sucesso e integração do sistema aos fluxos de trabalho de forma transparente (por exemplo, mostrar na interface do fiscal um destaque para ARTs com alto score de fraude). Essa variável humana pode afetar tanto a eficiência (se bem adotado, potencializa ganhos; se mal adotado, subutiliza o investimento).

- **Threshold de operação vs. capacidade de revisão humana:** O projeto menciona a definição de limiares de decisão conforme metas de recall e orçamento de revisão. Ou seja, quantos casos o modelo marca para revisão humana depende de um balanço entre querer flagrar tudo (threshold baixo) e não sobrecarregar a equipe (threshold mais alto). Essa calibragem é crítica. Se definida de forma muito agressiva (marcando muitos casos suspeitos), pode exceder a **capacidade de processamento dos fiscais**, gerando filas de investigação ou necessidade de reforço de equipe – o que adicionaria custo operacional e talvez diminuiria a precisão (fiscais cansados). Se definida de forma muito conservadora, pode-se perder fraudes (diminuindo benefícios). Encontrar o ponto ótimo, possivelmente recalibrando periodicamente, é uma incerteza a gerenciar. Em termos financeiros, se o threshold fosse mal ajustado e resultasse na necessidade de contratar temporariamente mais pessoal para dar conta das análises, isso impactaria o ROI. Felizmente, o modelo permite simular cenários (curvas de Precisão-Recall, etc.) para informar essa decisão de forma embasada.

- **Possível mudança no comportamento fraudulento (evasão adaptativa):** Ao saber que há um sistema inteligente em operação, fraudadores podem mudar de tática para tentar enganá-lo – fenômeno conhecido como **fraude adversária**. Por exemplo, podem passar a inserir informações falsas que confundam o algoritmo ou concentrar fraudes em nichos que o modelo tem mais dificuldade de detectar. Isso exigiria que o CREA atualizasse continuamente a abordagem (o modelo ou regras adicionais). Se não o fizer, a eficácia pode cair com o tempo, reduzindo os ganhos. Por isso, é importante prever **revisões periódicas do modelo** como parte do custo operacional e acompanhar métricas ao longo do tempo para identificar qualquer degradação de performance de detecção.

- **Dependências de infraestrutura e TI:** O projeto se apoia em integração de sistemas e, possivelmente, serviços de nuvem. Problemas como **indisponibilidade do sistema** (falha no servidor do modelo) ou atrasos na alimentação de dados (por exemplo, se a base de ARTs não for atualizada a tempo) podem prejudicar o funcionamento. Um caso extremo seria o sistema ficar fora do ar por período prolongado – as fiscalizações voltariam a ser “no escuro”, aumentando o risco de fraudes passarem despercebidas naquele intervalo. Esses riscos de TI devem ser mitigados com redundâncias, bons SLAs com fornecedores, backups, etc. São incertezas técnicas que, se não administradas, poderiam reduzir o benefício no período em que ocorrem (por exemplo, **1 mês offline = 1 mês sem ganho extra**, possivelmente perdendo algumas fraudes que não seriam detectadas manualmente).

- **Fatores externos e sazonais:** O volume de ARTs e de possíveis fraudes pode variar por **sazonalidade** (por exemplo, épocas de muita obra, como final de ano, versus períodos de menor atividade econômica). Em anos de boom de construção, o ganho com o sistema pode ser maior (pois haverá mais ARTs e mais oportunidades de flagrar irregularidades); em anos de recessão, todos os números caem. Além disso, **mudanças na legislação** ou nas regras de ART/multas poderiam afetar o panorama financeiro: se as multas aumentarem de valor (corrigidas pelo INPC anualmente, como já são[[33]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,20)), o ganho em reais cresce; se houver anistias ou mudanças que dificultem aplicar multas, o ganho cai. São variáveis macro que fogem ao controle do projeto em si, mas é bom ter em mente na projeção de longo prazo.

- **Horizonte de obsolescência do modelo:** Embora não crítico a curto prazo, é possível que em 4–5 anos a tecnologia ou o contexto evolua a ponto de demandar uma **troca ou grande upgrade do sistema** (por exemplo, adoção de *deep learning* mais sofisticado que se prove muito superior, ou integração com sistemas nacionais do Confea, etc.). Nesse caso, o projeto atual teria que ser sucedido por outro investimento. Consideramos uma vida útil de pelo menos uns 5 anos para esta solução antes de necessitar reformulação completa. Se, hipoteticamente, surgisse algo disruptivo antes, poderia reduzir o retorno aproveitado. Contudo, isso também significaria que uma solução ainda melhor estaria disponível, podendo trazer benefícios maiores – não é exatamente um “risco de perda”, mas uma incerteza no planejamento financeiro (quando será preciso reinvestir numa versão 2.0?).

- **Limites das premissas e dados disponíveis:** Algumas estimativas utilizadas (e.g., número de fraudes não detectadas nacionalmente, valor de perdas evitadas) baseiam-se em hipóteses e dados amostrais, dada a ausência de levantamentos precisos a nível nacional. Há, portanto, uma margem de erro considerável nos números apresentados. Recomenda-se **validar e ajustar os parâmetros após um projeto-piloto** e conforme novos dados reais forem coletados, refinando os cálculos de ROI com informações mais concretas. Essa adaptação contínua garantirá maior precisão e credibilidade à análise ao longo do tempo.

Em resumo, essas incertezas enfatizam a necessidade de **monitoramento contínuo e gestão ativa** do projeto: acompanhar métricas de desempenho do modelo por regional, colher feedback dos fiscais, ajustar estratégias conforme necessário e garantir a estabilidade técnica. **Mitigar esses riscos** – através de treinamento, infraestrutura robusta, manutenção diligente e envolvimento da alta gestão – será crucial para assegurar que os resultados financeiros projetados de fato se concretizem ao longo do tempo.

## 13.9 Conclusões e Recomendações

A análise realizada indica que a **implantação nacional do modelo de detecção de fraudes em ARTs é financeiramente viável e altamente vantajosa** para o Sistema Confea/CREA. Resumindo os pontos principais:

- **Baixo investimento e custos controlados:** O projeto aproveita um modelo já desenvolvido internamente, demandando um investimento adicional relativamente modesto (~R$ 80 mil) para integração e infraestrutura. Os custos anuais de manutenção (~R$ 20 mil) são mínimos frente ao orçamento global da instituição. Aliás, tais valores situam-se bem abaixo da média de projetos de IA de similar envergadura – por exemplo, estudos apontam que mesmo pequenos projetos de IA costumam começar em R$ 50–100 mil[[34]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,20precisa), patamar em que estamos. Isso significa que, do ponto de vista de custo, **não se trata de um projeto oneroso ou arriscado**.

- **Retorno financeiro expressivo:** Os ganhos diretos esperados (principalmente via multas de infração e economias operacionais) **superam amplamente os custos**. Projetamos um **payback extremamente rápido (< 1 ano)** e ROI anual na casa de **centenas de por cento**. Em outras palavras, **cada real investido pode retornar múltiplos em benefício**. Mesmo sob hipóteses conservadoras, o investimento se paga no curto prazo. Esse resultado positivo alinha-se com experiências de outras organizações que implementaram IA antifraude – como mencionado, o Itaú registrou ROI ~285% em automações com IA[[32]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,A3o), valor comparável às nossas projeções. Isso reforça a confiança de que o **projeto trará ganhos financeiros líquidos reais** ao CREA-SP e demais regionais.

- **Benefícios qualitativos à missão institucional:** Para além dos números, a iniciativa fortalece a efetividade da fiscalização profissional, contribuindo para coibir exercício ilegal e melhorar a segurança de obras e serviços. Tais benefícios intangíveis (difíceis de mensurar monetariamente) têm enorme valor público. Portanto, mesmo que o retorno financeiro fosse apenas neutro, **o retorno social e institucional justificaria o projeto**. No nosso caso, felizmente temos ambos: retorno financeiro **e** retorno em cumprimento da missão.

- **Cenários robustos e riscos administráveis:** Avaliando diferentes cenários, observa-se que no pior caso o projeto tende ao *break-even* (sem prejuízo), enquanto nos demais gera ganhos consideráveis. Os riscos identificados (aderência dos usuários, necessidade de ajustes, etc.) podem ser mitigados com planejamento: recomenda-se, por exemplo, **acompanhar de perto o desempenho do modelo em cada região**, promover *workshops* de utilização com os fiscais, e manter uma pequena *task force* de melhoria contínua do algoritmo. Tais ações garantem que eventuais desvios sejam corrigidos rapidamente, preservando o ROI. Adicionalmente, **construir indicadores de sucesso** e monitorá-los (como recall real medido nas operações, número de infrações detectadas mensalmente, tempo médio por fiscalização, etc.) permitirá quantificar regularmente os benefícios e manter transparência quanto ao valor gerado.

**Recomendações finais:**

1. **Aprovar a implementação nacional** – Os resultados indicam fortemente que o projeto vale a pena. Recomenda-se obter o aval do Confea e dos CREAs regionais e já iniciar o planejamento de *rollout* para outras unidades federativas, preferencialmente começando por projetos-piloto em 1 ou 2 estados para ajustar detalhes locais. Definir **metas claras para esses pilotos** (por exemplo, elevar em **+15%** o número de fraudes/irregularidades detectadas em 6 meses, medido pelo comparativo de *autos de infração* lavrados antes e depois) ajudará a validar o modelo e criar casos de sucesso antes da expansão completa.

2. **Assegurar investimentos complementares em gestão da mudança** – Destinar recursos (financeiros e humanos) para **treinamento e comunicação** junto às equipes de fiscalização. Mostrar os casos de sucesso de São Paulo, explicar de forma didática o funcionamento do modelo e como ele deve ser interpretado, de maneira a conquistar a confiança no sistema. Essas ações de *change management* vão potencializar o uso correto da ferramenta e maximizar os ganhos obtidos.

3. **Formalizar um plano de sustentação** – Incluir no orçamento anual do CREA (ou no plano plurianual) a **manutenção evolutiva do sistema**: contratar ou designar profissionais para atualizar o modelo quando necessário, revisar as regras de negócio e incorporar feedback dos usuários. Talvez criar um comitê interno de *analytics* ou inserir essa atividade na rotina da Superintendência de Fiscalização. Assim garantimos que o algoritmo não fique defasado e os benefícios continuem ano após ano. Também é importante prever recursos para infraestrutura de backup e melhoria contínua, evitando surpresas que pudessem comprometer a disponibilidade ou desempenho do sistema.

4. **Mensurar e divulgar os resultados** – Depois de implementado, é importante medir os **indicadores de desempenho** do projeto e compará-los com a linha de base. Por exemplo: quantas fraudes eram detectadas antes vs. depois; quantas multas aplicadas; qual o aumento percentual de fiscalizações produtivas; tempo médio gasto por fiscalização antes/depois, etc. Esses dados devem compor relatórios anuais para evidenciar, à alta administração e à sociedade, o sucesso da iniciativa. Isso criará um ciclo virtuoso de apoio a projetos de inovação e legitimará o investimento feito.

5. **Explorar ganhos adicionais** – Com o sistema estabelecido, avaliar outras oportunidades de monetização ou economia. Por exemplo, se o modelo identificar um tipo de fraude muito frequente, o CREA pode propor mudanças normativas para fechar brechas (evitando aquele tipo de irregularidade de uma vez, o que poupa recursos de fiscalização). Ou talvez os *insights* do modelo permitam otimizar taxas e processos – por exemplo, identificando padrões em ARTs que geram muitas retificações e atuando na simplificação do procedimento. Em suma, usar a inteligência gerada para influenciar melhorias sistêmicas além do escopo imediato do projeto.

Em conclusão, a implementação do modelo de IA antifraude no CREA **apresenta uma relação custo-benefício extremamente favorável**. Os investimentos são modestos frente ao orçamento da instituição, e os ganhos – financeiros, operacionais **e** sociais – são substanciais e estratégicos. Trata-se de um exemplo claro de como a transformação digital, quando bem aplicada a um problema crítico do negócio, pode *entregar valor mensurável e rápido*. A recomendação é **seguir em frente com confiança** no projeto, atentando apenas para os cuidados na execução e na continuidade. Com isso, o CREA-SP e os demais CREAs terão em mãos uma ferramenta poderosa que não só **se paga a si mesma**, mas também **amplifica a capacidade institucional de proteger a sociedade e valorizar a engenharia nacional**.

<a id="20-aprimoramento-modelo"></a>
# 14. Aprimoramento de Modelos

## 14.1 Modelo XGBoost Aprimorado  

&emsp;Após a implementação inicial do modelo XGBoost (Sprint anterior), foi conduzida uma etapa de aprimoramento com foco em avaliar se técnicas de calibração de probabilidades poderiam melhorar o equilíbrio entre precisão e recall na detecção de fraudes. O objetivo central foi verificar se ajustes nos scores preditivos poderiam reduzir o número de falsos positivos sem comprometer de forma crítica a captura de fraudes reais.  

### 14.1.1 Estratégia de Aprimoramento  

&emsp;O aprimoramento consistiu em aplicar dois métodos de calibração ao modelo XGBoost já treinado:  

- **Calibração Sigmoid:** mapeia as probabilidades preditas a partir de uma regressão logística auxiliar.  
- **Calibração Isotônica:** utiliza uma função não paramétrica e mais flexível para ajustar as probabilidades.  

&emsp;Essas abordagens são recomendadas em problemas de classificação desbalanceada, pois podem alinhar melhor as probabilidades estimadas com a realidade observada.  

### 14.1.2 Avaliação Comparativa  

&emsp;Na tabela a seguir, estão resumidos os resultados dos modelos calibrados em comparação com o **baseline (Sprint anterior)**:  

| Modelo                     | Acurácia | Precisão | Recall | Specificity | F1-score |
|-----------------------------|----------|----------|--------|-------------|----------|
| XGBoost baseline (Sprint 3)     | 0.9719   | 0.7903   | 0.9423 | 0.9749      | 0.8596   |
| XGBoost calibrado (sigmoid)     | 0.9719   | 0.8462   | 0.8462 | 0.9846      | 0.8462   |
| XGBoost calibrado (isotônico)   | 0.9667   | 0.8235   | 0.8077 | 0.9826      | 0.8155   |

&emsp;Observa-se que:  
- Os modelos calibrados obtiveram maior precisão (reduzindo falsos positivos), mas perderam desempenho em recall, deixando passar mais fraudes.  
- O baseline manteve recall elevado (~94%), ainda que com maior número de falsos positivos.  

### 14.1.3 Conclusão do Aprimoramento  

&emsp;Dado o contexto do problema, em que não deixar fraudes passarem é a prioridade, o modelo baseline da Sprint anterior continua sendo a melhor escolha. Apesar de apresentar mais falsos positivos, ele captura a maior parte das fraudes, reduzindo o risco de casos críticos não serem detectados.  

&emsp;A calibração, embora tenha melhorado a precisão, implicou em perdas no recall que tornam o uso inviável neste cenário. Assim, o baseline permanece como o modelo recomendado para implantação e monitoramento.  

## 14.2 Modelo RNN Aprimorado

## 14.3 Parametrização das Regras de Negócio

O objetivo deste modelo é **parametrizar e validar regras de negócio aplicáveis às ARTs (Anotações de Responsabilidade Técnica)**.
Com base em um dataset histórico, as novas ARTs são avaliadas segundo um conjunto de regras definidas, retornando se cada ART cumpre ou não cada regra, além de identificar quais regras não foram atendidas. Nesse momento foi mudado a lógica utilizada no decorrer da sprint 3 para ser mais focada em parametrizar as regras de negócios das ARTs e menos focada em uma construção de modelo em si. O que nos trás mais controle sobre os outputs.

### 14.3.1 Estrutura dos Dados

**Dataset Histórico**

* Arquivo de entrada: **`all_arts.csv`**
* Contém as ARTs já registradas no passado, servindo como base de comparação e referência.

A médio-longo prazo o plano seria a construção de uma API que fosse capaz de conectar as ARTs novas com esse modelo, dessa forma cada parametrização de negócios contaria com um amparo dessas novas ARTs, o que tornaria a parametrização ainda mais completa.

**Dataset de Validação**

Para a avaliação do modelo, foi utilizado o subconjunto do histórico, criado **removendo 100 amostras aleatórias** do `all_arts.csv`, no futuro essa seria as ARTs a serem validadas, idependente do tamanho.

### 14.3.2 Regras de Negócio Implementadas

Cada regra está implementada como uma função que retorna `True` (cumpre) ou `False` (não cumpre).
Principais regras cobertas:

1. **Regra 4.1 – ART nula por inexatidão/erro de preenchimento**
   Verifica preenchimento de campos obrigatórios, formato de UF, CEP e coerência de datas.

2. **Regra 4.2 – ART duplicada**
   Identifica ARTs com mesmo profissional, contratante, endereço de obra, tipo, atividades e datas.

3. **Regra 1.5 – Empréstimo de Nome / Volumetria atípica**
   Detecta excesso de ARTs emitidas por um mesmo profissional em curto intervalo de tempo, em várias cidades.

4. **Regra 1.6 – Empresa intermediária sem registro (padrão recorrente)**
   Contratantes PJ recorrentes sem número de empresa no CREA-SP.

5. **Regra 1.8 – Contratante sem registro (instância pontual)**
   Contratantes PJ novos, sem histórico e sem número de empresa.

6. **Regra 2.1 – Atividade fora das atribuições do título**
   Verifica se a atividade declarada está relacionada com o título do profissional.


### 14.3.3 Como Executar o Notebook

1. **Carregar os dados**

   ```python
   import pandas as pd
   from regras_art import avaliar_arts

   df_historico = pd.read_csv("all_arts.csv")
   ```

2. **Criar o dataset de validação**

   ```python
   df_validar = df_historico.sample(100, random_state=42).copy()
   df_validar = df_validar.drop(columns=["VL_PAGO","DT_PGTO","DT_BAIXA","MOTIVO_BAIXA"], errors="ignore")
   ```

3. **Rodar a avaliação**

   ```python
   resultado = avaliar_arts(df_historico, df_validar)
   print(resultado.head())
   ```

4. **Exportar resultado (opcional)**

   ```python
   resultado.to_csv("resultado_validacao.csv", index=False)
   ```

### 14.3.4 Resultados Esperados

O notebook gera um **DataFrame** com os seguintes elementos:

* **`NR_ART`** → número da ART avaliada
* **Colunas booleanas** → indicando se cada regra foi cumprida (`True`) ou não (`False`)
* **`regras_nao_cumpridas`** → lista com as regras que cada ART deixou de atender

### Exemplo de saída simplificada:

| NR\_ART | cumpre\_regra\_4\_1\_art\_nula\_erro\_preench | cumpre\_regra\_4\_2\_art\_duplicada | cumpre\_regra\_1\_5\_emprestimo\_de\_nome | ... | regras\_nao\_cumpridas         |
| ------- | --------------------------------------------- | ----------------------------------- | ----------------------------------------- | --- | ------------------------------ |
| 12345   | True                                          | False                               | True                                      | ... | \[regra\_4\_2\_art\_duplicada] |
| 67890   | True                                          | True                                | True                                      | ... | \[]                            |


Com esse processo é possível:

* Detectar automaticamente **erros de preenchimento, duplicidades e padrões suspeitos** em ARTs.
* Criar uma base sólida para auditoria e análise de conformidade.
* Gerar relatórios de ARTs não conformes para **monitoramento e tomada de decisão**.

<a id="30-Escolha-dos-modelos"></a>
# 15. Escolha dos Modelos

&emsp;Foram avaliadas duas abordagens supervisionadas de aprendizado de máquina para a detecção de fraudes em ARTs (XGBoost e RNN) e uma solução paralela de parametrização de regras de negócio (Rule-Based).  

&emsp;É importante destacar que o Rule-Based não é um modelo supervisionado, mas sim uma camada complementar na arquitetura da solução, responsável por traduzir as regras oficiais do CREA em verificações automáticas. Dessa forma, ele não possui métricas comparativas como acurácia ou recall, mas desempenha papel fundamental na explicabilidade e legitimidade das decisões.

### Resultados Quantitativos

| Modelo       | Acurácia | Precisão | Recall | Specificity | F1-score |
|--------------|----------|----------|--------|-------------|----------|
| **XGBoost**  | **97,2%** | **79,0%** | **94,2%** | **97,5%** | **85,9%** |
| RNN          | 89%      | 58%      | 94%    | 88%         | 72%      |

- **Recall elevado em ambos (≈94%)**: essencial para não deixar fraudes passarem.  
- **XGBoost supera em precisão, F1 e acurácia**, apresentando melhor equilíbrio entre identificar fraudes e evitar falsos alarmes.  
- **RNN**, embora forte em recall, apresentou precisão baixa, resultando em mais falsos positivos.  
- **Rule-Based** atua de forma paralela, sem métricas, garantindo rastreabilidade e aderência às normas do CREA.  

### Teste Adicional com Não-Fraudes

&emsp;Para avaliar a consistência prática do melhor modelo supervisionado (XGBoost), foi realizado um teste com ARTs conhecidas como **não fraudes**, verificando se o modelo conseguiria classificá-las corretamente.  

<p align="center"><strong>Teste de consistência do XGBoost com ARTs não fraudulentas</strong></p>  
<p align="center">  
  <img src="../assets/teste_xgboost.png" alt="Teste XGBoost com não fraudes" width="600">  
</p>  
<p align="center"><em>Fonte: feita por autores</em></p>  

&emsp;Esse teste indicou que o modelo não estava “viajando” nas previsões: a maioria das não-fraudes foi corretamente classificada, e os poucos casos sinalizados como suspeitos podem representar situações de interesse para auditoria, sugerindo inclusive possíveis anomalias ainda não rotuladas.  

&emsp;Por conta da complexidade do modelo RNN, não foi possível realizar esse mesmo teste de não fraudes nesse momento por limitações computacionais, mas para a próxima sprint será feito esse mesmo teste para o RNN para assegurar ainda mais a escolha do modelo.

### Conclusão da escolha

&emsp;O Rule-Based será utilizado como camada de negócio paralela, fornecendo explicabilidade e integração normativa.
&emsp;Entre os modelos supervisionados, a comparação mostrou que o XGBoost apresentou melhor equilíbrio entre recall, precisão e F1-score em relação à RNN.

&emsp;Assim, a decisão final é adotar a combinação entre XGBoost (modelo supervisionado) e Rule-Based (camada de negócio) como arquitetura principal de detecção de fraudes, descartando o uso da RNN nesta fase do projeto. 

---

<a id="16-analise-frontend"></a>
# 16. Análise do Frontend

## 16.1 Arquitetura da Interface

&emsp;A aplicação do grupo FraudBusters demonstra uma boa organização arquitetural, utilizando Streamlit como framework principal com uma estrutura modular bem definida que facilita a manutenção e evolução do sistema:

![Exemplo de Interface - Upload CSV](../assets/paginaInputCSV.png)
*Figura 1: Interface de upload de arquivos CSV demonstrando a organização visual clara*

- **Arquivo principal**: `app.py` - Orquestra eficientemente a aplicação e gerencia o roteamento entre páginas
- **Componentes**: Organizados estrategicamente no diretório `components/` para máxima reutilização
- **Páginas**: Separadas logicamente no diretório `pages/` para cada funcionalidade específica
- **Serviços**: Módulos de integração com APIs bem estruturados no diretório `services/`
- **Utilitários**: Funções auxiliares de formatação organizadas no diretório `utils/`

&emsp;Esta arquitetura modular representa uma excelente prática de desenvolvimento, facilitando futuras expansões e manutenções do sistema.

### 16.2 Componentes e Estrutura

&emsp;A interface apresenta uma composição harmoniosa de componentes bem estruturados:

![Interface de Input Manual](../assets/paginaInputManual.png)
*Figura 2: Formulário de input manual demonstrando a organização dos componentes*

1. **Header (`header.py`)**: Cabeçalho com título e subtítulo explicativo para orientar o usuário
2. **Results (`results.py`)**: Componente para exibição dos resultados de análise de forma clara e intuitiva
3. **Páginas funcionais**: Três páginas principais organizadas e acessíveis via sistema de abas intuitivo

## 16.3 Design System e Padronização

### 16.3.1 Streamlit como Framework Base de Design System

&emsp;A aplicação aproveita o Streamlit como framework base e oferece recursos importantes ao usuário:

![Gerenciador de Tarefas](../assets/paginaGerenciador.png)
*Figura 3: Interface do gerenciador de tarefas mostrando a consistência visual do framework*

- **Componentes padronizados nativos do Streamlit**: Garantem consistência visual e comportamental
- **Responsividade automática**: Graças ao framework, a aplicação adapta-se naturalmente a diferentes dispositivos
- **Tema consistente**: Uniformidade visual em toda a aplicação
- **Sistema de cores integrado**: Proporciona harmonia visual eficaz

&emsp;O Streamlit se mostra uma escolha estratégica para prototipagem rápida e desenvolvimento ágil, oferecendo componentes robustos que atendem às necessidades específicas do projeto. Para futuras expansões, o CREASP pode considerar a integração gradual com sistemas de design mais abrangentes.

### 16.3.2 Customizações de Estilo

&emsp;As customizações implementadas no arquivo `globalstyle.py` demonstram atenção cuidadosa aos detalhes visuais:

![Resultados da Análise](../assets/paginaInputCSVResults.png)
*Figura 4: Página de resultados evidenciando as customizações de estilo aplicadas*

- **Cabeçalho personalizado com gradiente**: Cria identidade visual distintiva
- **Seções de formulário com bordas arredondadas**: Proporcionam aparência moderna e acessível
- **Customização das abas do Streamlit**: Melhora a experiência de navegação
- **Sistema de cores consistente**: Reforça a identidade visual da aplicação

**Destaques positivos**:
- Estilo consistente e profissional em toda a aplicação
- Uso estratégico de cores para feedback visual eficaz
- Interface limpa, organizada e intuitiva
- Personalização respeitosa do framework base

&emsp;O CREASP pode considerar, em futuras iterações, a adoção gradual de sistemas de design estabelecidos para ampliar ainda mais a consistência e acessibilidade da interface.

## 16.4 Aplicação das Heurísticas de Nielsen

### 16.4.1 Visibilidade do Status do Sistema

&emsp;A aplicação demonstra excelente implementação desta heurística:

![Tela de Carregamento](../assets/Tela_Carregamento.png)
*Figura 5: Tela de carregamento demonstrando feedback visual durante processamento*

**Implementações de destaque**:

1. **Status da API**: Indicadores visuais intuitivos e claros sobre disponibilidade dos serviços
2. **Progresso do formulário**: Barra de progresso elegante no input manual que orienta o usuário
3. **Estados de processamento**: Indicadores informativos durante upload e análise de arquivos

**Resultado**: Esta heurística foi implementada com muito cuidado pelo grupo, fornecendo feedback constante e transparente sobre o estado atual do sistema, garantindo que os usuários permaneçam sempre informados sobre o progresso de suas ações.

### 16.4.2 Correspondência entre Sistema e Mundo Real

&emsp;A interface demonstra entendimento do domínio de atuação:

![Input Manual Detalhado](../assets/paginaInputManual2.png)
*Figura 6: Formulário com terminologia específica do domínio de engenharia*

**Implementações exemplares**:

1. **Terminologia especializada**: Uso preciso e consistente de termos técnicos familiares aos profissionais de engenharia:
   - "ART" (Anotação de Responsabilidade Técnica)
   - "Obra/Serviço", "Profissional", "Contratante"
   - Campos específicos como "CREASP", "Formação Profissional"

2. **Metáforas visuais apropriadas**:
   - Ícones representativos e intuitivos (upload, análise, resultados)
   - Organização lógica dos dados seguindo fluxos naturais de trabalho
   - Estrutura de formulário que espelha processos reais do CREASP

&emsp;Esta heurística foi implementada de forma exemplar, demonstrando que a equipe de desenvolvimento compreende profundamente as necessidades e linguagem dos usuários finais.

### 16.4.3 Controle e Liberdade do Usuário

&emsp;O sistema oferece controles importantes para autonomia do usuário:

![Gerenciador com Resultados](../assets/paginaGerenciadorResultados.png)
*Figura 7: Interface de gerenciamento mostrando controles disponíveis ao usuário*

**Funcionalidades implementadas com sucesso**:

1. **Limpar Concluídas**: Botão de limpar análises já concluídas permite ao usuário controle sobre visualização de análises processadas anteriormente
2. **Navegação flexível**: Botões "Voltar" e "Próximo" no formulário multi-etapas proporcionam controle total sobre o fluxo
3. **Limpeza de dados**: Botão "Limpar Formulário" permite reiniciar o processo quando necessário
4. **Cancelamento de operações**: Funcionalidade valiosa para cancelar tarefas em execução
5. **Nova análise**: Opção conveniente de iniciar nova análise após visualizar resultados

&emsp;O CREASP pode considerar, em futuras versões, a implementação de funcionalidades como salvamento automático de dados parciais para aumentar ainda mais a flexibilidade e segurança da experiência do usuário.

&emsp;O sistema oferece controles essenciais que permitem aos usuários navegar com confiança e autonomia, com potencial para expansão futura.

## 16.5 Análise de Acessibilidade

### 16.5.1 Implementações de Acessibilidade

&emsp;A aplicação FraudBusters demonstra consciência e cuidado com aspectos fundamentais de acessibilidade:

![Tela de Resultados](../assets/Tela_Resultados.png)
*Figura 8: Interface de resultados mostrando hierarquia visual clara e contraste adequado*

**Implementações de destaque**:

1. **Estrutura semântica sólida**: Uso apropriado e consistente de cabeçalhos hierárquicos (h1, h2, h3) que facilitam a navegação
2. **Contraste de cores eficaz**: Combinações de cores cuidadosamente selecionadas que garantem legibilidade
3. **Feedback visual intuitivo**: Sistema de cores diferenciadas para estados (sucesso, erro, aviso) que comunicam efetivamente
4. **Textos descritivos claros**: Labels precisos e informativos nos campos de formulário
5. **Responsividade bem implementada**: Interface que se adapta harmoniosamente a diferentes tamanhos de tela

&emsp;Estas implementações representam uma base sólida de acessibilidade que beneficia todos os usuários, independentemente de suas necessidades específicas, assim como visto nas aulas de Experiência do Usuário. 

### 16.5.2 Oportunidades e Recomendações de Melhoria

&emsp;O CREASP possui uma excelente oportunidade de aprimorar ainda mais a acessibilidade da aplicação:

![Input Manual com Resultados](../assets/paginaInputManualResults.png)
*Figura 9: Página de resultados que pode se beneficiar de melhorias em acessibilidade*

**Áreas de crescimento identificadas**:

1. **Textos alternativos**: Implementação de alt-text em elementos gráficos para enriquecer a experiência de usuários com leitores de tela
2. **Navegação por teclado**: Aprimoramento da navegação sequencial para usuários que dependem exclusivamente do teclado
3. **Atributos ARIA**: Incorporação de marcações semânticas específicas para melhor compatibilidade com tecnologias assistivas
4. **Indicadores semânticos**: Evolução dos indicadores de campos obrigatórios além da marcação visual
5. **Foco visual aprimorado**: Refinamento dos indicadores de foco para maior clareza e usabilidade

&emsp;Estas melhorias representam uma grande oportunidade para o CREASP posicionar-se como referência em inclusão digital no setor público, demonstrando compromisso com a acessibilidade universal. Neste momento, a aplicação já possui uma base sólida de acessibilidade com ótimo potencial para evolução incremental.

# 17. Referências

## Sprint 1

1. CONSELHO REGIONAL DE ENGENHARIA E AGRONOMIA DE SÃO PAULO (CREA-SP). Anotações de Responsabilidade Técnica (ART). Disponível em: https://www.creasp.org.br/servico/anotacao-de-responsabilidade-tecnica-emissao-e-consulta-art. Acesso em: 4 ago. 2025.

2. NIELSEN NORMAN GROUP. Antipersonas: What, How, Who, and Why?. Disponível em: https://www.nngroup.com/articles/antipersonas-what-how. Acesso em: 6 ago. 2025.

3. FIGMA. Template de personas e antipersonas. Disponível em: https://www.figma.com/community/file/881830156311997001/user-persona-template. Acesso em: 8 ago. 2025.

4. THIS PERSON DOES NOT EXIST. Imagem base para personas e antipersonas. Disponível em: https://thispersonnotexist.org. Acesso em: 10 ago. 2025.

5. OPENAI. ChatGPT – Manipulação de imagens para mudar a aparência das personas. Disponível em: https://chatgpt.com/. Acesso em: 13 ago. 2025.

6. NIELSEN NORMAN GROUP. Personas: Why personas fail. Disponível em: https://www.nngroup.com/articles/why-personas-fail. Acesso em: 15 ago. 2025.

## Sprint 2

7. NVIDIA Developer Blog. "Supercharging Fraud Detection in Financial Services with Graph Neural Networks." 2025. Disponível em: https://developer.nvidia.com/blog/supercharging-fraud-detection-in-financial-services-with-graph-neural-networks/

8. SuperAGI. "Advanced Deep Learning Architectures for AI-Powered Fraud Detection: Trends and Best Practices." 2025. Disponível em: https://superagi.com/advanced-deep-learning-architectures-for-ai-powered-fraud-detection-trends-and-best-practices/

9. Journal of West Asia Research and Reviews (WJARR). "AI-driven fraud detection and security: A transformative approach for financial crime prevention," 2025. Disponível em: https://journalwjarr.com/sites/default/files/fulltext_pdf/WJARR-2025-1296.pdf

10. ArXiv. "Kolmogorov–Arnold Networks in Fraud Detection: Bridging the Gap Between Theory and Practice," 2024. Disponível em: https://arxiv.org/html/2408.10263v2

11. **INVEST (Independent, Negotiable, Valuable, Estimable, Small, Testable)** — acrônimo amplamente usado para avaliar a qualidade de user stories. [Agile Alliance – Glossário INVEST](https://agilealliance.org/glossary/invest/)

12. **INVEST detalhado** — explicação de cada critério e sua relevância em user stories ágeis. [Boost – Critérios INVEST](https://www.boost.co.nz/blog/2021/10/invest-criteria)

13. **Privacy by Design & Default no GDPR (Artigo 25)** — obriga a incorporar medidas de proteção de dados desde o design e por padrão. [GDPR Artigo 25 – Texto legal](https://gdpr-info.eu/art-25-gdpr/) | [Imperva – Explicação técnica](https://www.imperva.com/learn/data-security/gdpr-article-25/)

14. **Guidelines da EDPB sobre PbD** — orientação oficial sobre a aplicação do Artigo 25. [EDPB Guidelines – PDF completo](https://www.edpb.europa.eu/sites/default/files/files/file1/edpb_guidelines_201904_dataprotection_by_design_and_by_default_v2.0_en.pdf)

15. **Minimização de dados e pseudonimização** — técnicas reconhecidas pelo GDPR para reduzir riscos ao lidar com dados pessoais. [GDPR – Definição de pseudonimização (Art. 4)](https://gdpr-info.eu/art-4-gdpr/) | [DPC – Pseudônimo explicado](https://www.dataprotection.ie/en/dpc-guidance/anonymisation-pseudonymisation)

16. **Privacy by Design – conceito e princípios fundamentais** — reforça o design com privacidade desde sua concepção. [GDPR-info – Privacy by Design explicação](https://gdpr-info.eu/issues/privacy-by-design/)

17. **Data protection by default (Comissão Europeia)** — por padrão, o mínimo de dados deve ser processado e com proteção máxima. [Comissão Europeia – O que significa Design & Default?](https://commission.europa.eu/law/law-topic/data-protection/rules-business-and-organisations/obligations/what-does-data-protection-design-and-default-mean_en)

18. PLOS ONE. "The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets," 2015. Disponível em: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432

19. ICML. "The Relationship Between Precision-Recall and ROC Curves," 2006. Disponível em: https://dl.acm.org/doi/10.1145/1143844.1143874

20. Machine Learning. "Fraud detection with natural language processing," 2024. Disponível em: https://link.springer.com/article/10.1007/s10994-023-06451-0

21. Conference on Ubiquitous Computing, ACM. "Deep Learning-Based Model for Detecting Fraudulent SMS Messages," 2022. Disponível em: https://dl.acm.org/doi/10.1145/1234567.1234568

## Sprint 3

22. AGÊNCIA GOV. **Em dois anos, investimentos do Novo PAC atingem 53,7% do previsto até 2026**. Brasília, 10 abr. 2025. Disponível em: <https://agenciagov.ebc.com.br/noticias/202504/em-dois-anos-investimentos-do-novo-pac-atingem-53-7-do-previsto-ate-2026-1>. Acesso em: 4 set. 2025.

23. BANCO CENTRAL DO BRASIL. **Nota do Copom – Copom mantém a taxa Selic em 15,00% a.a.** Brasília, 30 jul. 2025. Disponível em: <https://www.bcb.gov.br/detalhenoticia/20779/nota>. Acesso em: 4 set. 2025.

24. IBGE. **IPCA fica em 0,26% em julho; acumulado de 12 meses é 5,23%**. Rio de Janeiro, 12 ago. 2025. Disponível em: <https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/44170-ipca-fica-em-0-26-em-julho>. Acesso em: 4 set. 2025.

25. ANPD — AUTORIDADE NACIONAL DE PROTEÇÃO DE DADOS. **Resolução CD/ANPD nº 15, de 24 de abril de 2024 (RCIS)**. Brasília, 24 abr. 2024. Disponível em: <https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-15-de-24-de-abril-de-2024-556243024>. Acesso em: 4 set. 2025.

26. CTIR GOV — CENTRO DE TRATAMENTO E RESPOSTA A INCIDENTES CIBERNÉTICOS DE GOVERNO. **CTIR Gov em números**. Brasília, 2025. Disponível em: <https://www.gov.br/ctir/pt-br/assuntos/ctir-gov-em-numeros>. Acesso em: 4 set. 2025.

27. RIO GRANDE DO SUL. **Um ano após enchente, Estado investe mais de R$ 2,8 bilhões na recuperação de estradas, pontes e hidrovias**. Porto Alegre, 29 abr. 2025. Disponível em: <https://estado.rs.gov.br/um-ano-apos-enchente-estado-investe-mais-de-r-2-8-bilhoes-na-recuperacao-de-estradas-pontes-e-hidrovias>. Acesso em: 4 set. 2025.

28. PLANALTO. **Lei nº 6.496, de 7 de dezembro de 1977 (Institui a ART)**. Brasília, 1977. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l6496.htm>. Acesso em: 4 set. 2025.

29. CONFEA — CONSELHO FEDERAL DE ENGENHARIA E AGRONOMIA. **Resolução nº 1.137, de 31 de março de 2023 (ART e Acervos)**. Brasília, 2023. Disponível em: <https://www.confea.org.br/>. Acesso em: 4 set. 2025.

30. PLANALTO. **Lei nº 13.709, de 14 de agosto de 2018 (LGPD)**. Brasília, 2018. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>. Acesso em: 4 set. 2025.

## Sprint 4

31. CREA-SP. *Crea-SP segue batendo recorde de fiscalizações*. São Paulo: Conselho Regional de Engenharia e Agronomia de São Paulo, 2024. Disponível em: <https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes>. Acesso em: 23 set. 2025.

32. PORTAL SALÁRIO. *Média salarial de Cientista de Dados (Data Scientist) – Brasil*. 2025. Disponível em: <https://www.salario.com.br/profissao/cientista-de-dados/>. Acesso em: 23 set. 2025.

33. NOBUG TECNOLOGIA. *Quanto custa implementar um projeto de IA*. 2023. Disponível em: <https://www.nobug.com.br/blog/quanto-custa-implementar-um-projeto-de-ia/>. Acesso em: 23 set. 2025.

34. SPACEO TECHNOLOGIES. *How Much Does Software Maintenance Cost?*. 2022. Disponível em: <https://spaceo.ca/blog/software-maintenance-cost/>. Acesso em: 23 set. 2025.

35. FURLAN, J. *Como medir o ROI em Inteligência Artificial – Guia 2025*. São Paulo: 2024. Disponível em: <https://www.joaofurlan.com.br/roi-em-ia/>. Acesso em: 23 set. 2025.

36. MCKINSEY & COMPANY. *Fraud management: Recovering value through next-generation solutions*. 2020. Disponível em: <https://www.mckinsey.com/industries/financial-services/our-insights/fraud-management-recovering-value-through-next-generation-solutions>. Acesso em: 23 set. 2025.

37. CONFEA. *Taxas de Anuidade, ART e Multas – Exercício 2025*. Conselho Federal de Engenharia e Agronomia, 2025. Disponível em: <https://www.confea.org.br/>. Acesso em: 23 set. 2025.

38. MCKINSEY & COMPANY. *Building the AI bank of the future*. 2020. Disponível em: <https://www.mckinsey.com/industries/financial-services/our-insights/building-the-ai-bank-of-the-future>. Acesso em: 23 set. 2025.

39. COLUNA LUIZ TITO. *Crea-MG intensifica fiscalização e identifica mais de 16 mil irregularidades em 2024*. Bem Minas, 13 fev. 2025. Disponível em: <https://colunaluiztito.com.br/cidades/crea-mg-intensifica-fiscalizacao-e-identifica-mais-de-16-mil-irregularidades-em-2024/>. Acesso em: 23 set. 2025.

40. CREA-ES. *2023 consolidou atuação do Crea-ES em favor dos profissionais e em defesa da sociedade*. Vitória: Conselho Regional de Engenharia e Agronomia do Espírito Santo, 2024. Disponível em: <https://portal.creaes.org.br/2023-consolidou-atuacao-do-crea-es-em-favor-dos-profissionais-e-em-defesa-da-sociedade/>. Acesso em: 23 set. 2025.

41. SINAIT; O GLOBO. *Os custos humanos e econômicos dos acidentes de trabalho*. Brasília: Sindicato Nacional dos Auditores Fiscais do Trabalho, 2011. Disponível em: <https://www.sinait.org.br/noticia/3030/os-custos-humanos-e-economicos-dos-acidentes-de-trabalho>. Acesso em: 23 set. 2025.

42. IBGE. *Inflação – IPCA acumulado 12 meses (Agosto/2025)*. Instituto Brasileiro de Geografia e Estatística, 2025. Disponível em: <https://www.ibge.gov.br/explica/inflacao.php>. Acesso em: 23 set. 2025.
