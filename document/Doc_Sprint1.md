## Modelo Preditivo para identificar inconformidades e possíveis fraudes na emissão de ARTs
## FraudBusters 

## Sumário
- [1. Introdução](#1-introdução)
- [2. Implicações de Negócios](#2-implicações-de-negócios)
  - [2.1 Value Proposition Canva](#21-value-proposition-canva)
    - [2.1.1 Introdução](#211-introdução)
    - [2.1.2 Análise do Value Proposition Canvas](#212-análise-do-value-proposition-canvas)
    - [2.1.3 Conclusão](#213-conclusão)
  - [2.2 Matriz de Riscos e Oportunidades](#22-matriz-de-riscos-e-oportunidades)
    - [2.2.1 Introdução](#221-introdução)
    - [2.2.2 Análise da Matriz de Riscos e Oportunidades](#222-análise-da-matriz-de-riscos-e-oportunidades)
    - [2.2.3 Conclusão](#223-conclusão)
- [3. Experiência do Usuário](#3-experiência-do-usuário)
  - [3.1 Introdução](#31-introdução)
  - [3.2 Personas](#32-personas)
  - [3.3 Antipersonas](#33-antipersonas)
  - [3.4 Fluxo de Ações](#34-fluxo-de-ações)
  - [3.5 Conclusão](#35-conclusão)
- [4. Exploração e análise dos dados](#4-exploracao-e-analise-dos-dados)
  - [4.1 Extração dos dados não estruturados](#41-extracao-dos-dados-nao-estruturados)
  - [4.2 Análise exploratória dados](#42-analise-exploratoria-dados-estruturados)
- [5. Referências](#5-referências)

# 1. Introdução

&emsp;O presente documento descreve o desenvolvimento de uma solução tecnológica baseada em inteligência artificial para detecção de inconformidades e possíveis fraudes na emissão de Anotações de Responsabilidade Técnica (ARTs) no âmbito do Conselho Regional de Engenharia e Agronomia do Estado de São Paulo (CREA-SP).

&emsp;A iniciativa, conduzida pelo grupo FraudBusters, composto por alunos do curso de Sistemas de Informação do Inteli - Instituto de Tecnologia e Liderança, busca transformar o processo de fiscalização, substituindo práticas manuais e empíricas por um sistema inteligente capaz de identificar, de forma proativa, comportamentos suspeitos e padrões incompatíveis com a atuação regular dos profissionais.

# 2. Implicações de Negócios

## 2.1 Value Proposition Canva
  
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

# 5. Referências

1. CONSELHO REGIONAL DE ENGENHARIA E AGRONOMIA DE SÃO PAULO (CREA-SP). Anotações de Responsabilidade Técnica (ART). Disponível em: https://www.creasp.org.br/servico/anotacao-de-responsabilidade-tecnica-emissao-e-consulta-art. Acesso em: 4 ago. 2025.

2. NIELSEN NORMAN GROUP. Antipersonas: What, How, Who, and Why?. Disponível em: https://www.nngroup.com/articles/antipersonas-what-how. Acesso em: 6 ago. 2025.

3. FIGMA. Template de personas e antipersonas. Disponível em: https://www.figma.com/community/file/881830156311997001/user-persona-template. Acesso em: 8 ago. 2025.

4. THIS PERSON DOES NOT EXIST. Imagem base para personas e antipersonas. Disponível em: https://thispersonnotexist.org. Acesso em: 10 ago. 2025.

5. OPENAI. ChatGPT – Manipulação de imagens para mudar a aparência das personas. Disponível em: https://chatgpt.com/. Acesso em: 13 ago. 2025.

6. NIELSEN NORMAN GROUP. Personas: Why personas fail. Disponível em: https://www.nngroup.com/articles/why-personas-fail. Acesso em: 15 ago. 2025.
