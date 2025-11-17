## Sumário 
- [1.0 Análise Financeira](#10-analise-financeira)
- [2.0 Aprimoramento de modelos](#20-aprimoramento-modelo)
  - [2.1 Modelo XGBoost Aprimorado](#21-modelo-xgboost)
  - [2.2 Modelo RNN Aprimorado](#22-modelo-rnn)
  - [2.3 Parametrização das Regras de Negócios Aprimorado](#23-modelo-negocios)
- [3.0 Escolha dos Modelos](#30-Escolha-dos-modelos)
 
<a id="10-analise-financeira"></a>
## 1.0 Análise Financeira 
### 1.1 Introdução

&emsp;&emsp; Esta análise financeira tem como objetivo avaliar a possibilidade de um MVP de inteligência artificial para o CREA-SP, voltado à identificação de possíveis fraudes e insatisfação em ARTs. A iniciativa busca apoiar a priorização de casos e aumentar a eficiência da fiscalização, com ganhos de efetividade e transparência no processo de decisão.
 O proposito desta fase considera um protótipo funcional, com modelos treinados em dados históricos, interface simplificada para os auditores e recursos mínimos de esclarecimento, ainda sem integração plena aos sistemas legados. As perguntas centrais são: qual o investimento necessário, qual o retorno esperado e em que horizonte de tempo.

&emsp;&emsp; A abordagem considera quatro frentes de custos  desenvolvimento do MVP, implantação e capacitação, evolução e manutenção do projeto final, além de serviços de dados e governança e dois blocos de benefícios: diretos (redução de perdas e ganho de produtividade na triagem) e indiretos (melhoria de imagem institucional, organização da base de dados e maior rastreabilidade). Os resultados serão apresentados por ROI e Payback, acompanhados de análise de sensibilidade e cenários para tratar incertezas relevantes (acurácia do modelo, taxa de adoção, volumetria e custos de nuvem). Os princípios, horizonte de 3–5 anos, taxa de desconto e parâmetros econômicos as limitações do MVP serão explicitadas ao longo do documento, preparando o leitor para os tópicos seguintes.

## 1.2 Custos de Implementação Técnica

Os custos de implementação correspondem aos recursos necessários para integrar o modelo de IA aos sistemas do CREA e disponibilizá-lo operacionalmente. Como o desenvolvimento do algoritmo já foi realizado (não houve contratação externa específica para desenvolvimento), não há um gasto direto de desenvolvimento a contabilizar.

- **Infraestrutura de TI**: A implantação nacional exigirá ambiente para hospedar o modelo e processar os dados de milhões de ARTs. Felizmente, modelos de classificação tabular como o XGBoost têm baixa exigência de processamento em tempo real, podendo rodar em servidores convencionais ou instâncias de nuvem de porte médio. É possível aproveitar a infraestrutura existente do CREA-SP, porém talvez seja necessário **dimensionar um servidor dedicado ou serviço de cloud**. Uma opção é utilizar uma máquina virtual em nuvem (por ex., uma instância AWS EC2 padrão) a um custo na ordem de **US$ 100–200 mensais** (aprox. **R$ 500–1.000/mês**), para garantir alta disponibilidade e performance para inferência em lotes diários. Anualmente, isso representaria ~**R$ 6–12 mil** em despesas de infraestrutura. Caso se opte por aquisição de um servidor físico próprio para o CREA, o investimento poderia ser da ordem de **R$ 20–30 mil** (uma única vez), incluindo hardware e softwares de suporte. Além do servidor de produção, deve-se considerar ambientes de teste e homologação, embora estes possam ser virtualizados utilizando recursos já existentes.

- **Implantação e integração**: Há um trabalho de **integração do modelo aos sistemas legados** do CREA (ex.: sistemas de registro de ART, banco de dados de profissionais, aplicativos de fiscalização móvel). Esse esforço envolve desenvolvimento de APIs ou scripts para extrair dados, aplicar o modelo e retornar uma lista de ARTs suspeitas para fiscalização. Embora difícil de precificar precisamente, podemos alocar cerca de **R$ 10–20 mil** para cobrir ajustes de sistemas, testes integrados e eventuais consultorias externas necessárias para garantir que o modelo funcione em todo o *pipeline* (por exemplo, contratação pontual de serviços de nuvem ou licença de algum software específico). Esse valor é condizente com a ordem de grandeza de projetos de IA de pequeno a médio porte, estudos de mercado indicam que **projetos menores de IA partem de ~R$ 50 mil**, enquanto os mais complexos podem superar R$ 1 milhão[[1]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=espec%C3%ADfico%29,um%20investimento%20modesto%20para%20integra%C3%A7%C3%A3o). No nosso caso, como o modelo já está desenvolvido, resta um investimento modesto para integração.

Em suma, somando os componentes acima, o **custo de implementação técnica** para colocar o modelo em operação nacionalmente fica estimado entre **R$ 70 mil e R$ 100 mil**. Essa faixa abrange o valor das horas de trabalho já investidas (embutidas no desenvolvimento), mais os gastos previstos com infraestrutura e integração. Para fins de análise financeira, consideraremos aproximadamente **R$ 80 mil** como o investimento inicial necessário para a implantação técnica do sistema[[2]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Em%20suma%2C%20somando%20os%20componentes,a%20implanta%C3%A7%C3%A3o%20t%C3%A9cnica%20do%20sistema).

## 1.3 Custos Operacionais (Manutenção e Suporte)

Uma vez em produção, o sistema de detecção de fraudes incorrerá em **custos operacionais contínuos**, relacionados à manutenção do software, suporte aos usuários (fiscais e analistas) e eventuais ajustes ou retraining do modelo. Diversas fontes apontam que a **maior parte do custo total de um software ocorre após a implantação**, com a manutenção representando *tipicamente de 15% a 25% do custo de desenvolvimento por ano*[[3]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Uma%20vez%20em%20produ%C3%A7%C3%A3o%2C%20o,em%20manuten%C3%A7%C3%A3o.%20Esse). Considerando nossa estimativa de ~R$ 80 mil de investimento (desenvolvimento + implantação), isso implicaria algo entre **R$ 12 mil e R$ 20 mil por ano** em manutenção. Esse percentual cobre atividades como:

- **Monitoramento e suporte técnico**: Garantir que o sistema permanece estável, que as predições do modelo estão sendo geradas e entregues corretamente aos fiscais, e que eventuais bugs sejam corrigidos prontamente. Isso pode exigir uma pequena equipe de TI de plantão ou dedicada parcialmente. Por exemplo, alocar 10% de um profissional de TI (ou seja, cerca de 4 horas semanais) para monitoramento e suporte já representaria ~R$ 6 mil/ano, considerando um salário na faixa de R$ 5 mil/mês para esse técnico[[4]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=que%20as%20predi%C3%A7%C3%B5es%20do%20modelo,5%20mil%2Fm%C3%AAs%20para%20esse%20t%C3%A9cnico).

- **Atualizações e retraining do modelo**: Ao longo do tempo, pode ser necessário recalibrar o modelo de fraude. Novos padrões de fraude podem surgir e exigirão re-treinamento do algoritmo com dados mais recentes, ou ajuste no *threshold* de decisão conforme mudanças nas metas (por exemplo, se decidir aumentar ainda mais o recall, aceitando mais falsos positivos). Embora o XGBoost seja relativamente estável, *datasets* de fraude costumam evoluir; logo, projeta-se a necessidade de novas iterações do modelo talvez a cada ano. Isso consome horas de um cientista de dados ou analista (por exemplo, 2–4 semanas de trabalho por ano para análise de desempenho e retraining), custando em torno de **R$ 5–10 mil/ano** (usando ~R$ 60/h como base salarial médio[[5]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=aumentar%20ainda%20mais%20o%20recall%2C,20CAGED%29)).

- **Infraestrutura contínua**: Os custos de nuvem ou servidor dedicado já foram mencionados na implementação, mas continuam durante a operação. Assim, se optarmos por cloud (~R$ 8 mil anuais em média) ou depreciarmos um servidor físico ao longo de alguns anos, esse valor deve ser contabilizado como custo operacional anual. Podemos arredondar para **R$ 10 mil/ano** de infraestrutura, incluindo também armazenamento de dados adicionais (logs, resultados, backups) e licenças de software eventualmente necessárias.

- **Suporte aos usuários e treinamento**: Os fiscais e analistas de fiscalização podem precisar ser capacitados no uso do novo sistema (por exemplo, aprender a interpretar as pontuações de risco fornecidas pelo modelo e incorporar isso ao processo de decisão de fiscalização). Haverá um esforço inicial de treinamento (por meio de workshops, materiais ou manuais) e, continuamente, suporte para dúvidas ou coleta de feedback. Este é um custo mais difuso; poderíamos estimar **R$ 5 mil/ano** equivalentes em horas de pessoal do CREA dedicadas a treinamento contínuo e refinamento de procedimentos internos ligados à ferramenta[[6]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,procedimentos%20internos%20ligados%20%C3%A0%20ferramenta). *(Por exemplo, ~50 horas anuais de treinamento/suporte a ~R$ 100/hora, totalizando ~R$ 5 mil.)*

Somando esses itens, o **custo operacional anual** fica em torno de **R$ 20–25 mil**. Para análise, podemos trabalhar com **R$ 20 mil/ano** como estimativa base[[7]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Somando%20esses%20itens%2C%20o%20,pelas%20economias%20geradas%20em%20outras). Cabe ressaltar que isso *não* inclui aumentos significativos de quadro de funcionários; ao contrário, espera-se que o sistema torne a fiscalização mais eficiente **sem necessidade de muitas novas contratações**. De fato, soluções de IA em detecção de fraude costumam reduzir custos operacionais em até ~25% ao automatizar parte das análises[[8]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=eficiente%20sem%20necessidade%20de%20muitas,conforme%20discutiremos%20nos%20ganhos), o que significa que esses gastos de manutenção tendem a ser largamente compensados pelas economias geradas em outras frentes (conforme discutiremos nos ganhos).

## 1.4 Custo de Oportunidade

O *custo de oportunidade* representa o **benefício perdido** por se alocar recursos neste projeto em vez de em outra iniciativa. No caso do CREA, ao priorizar o desenvolvimento e implementação do modelo de fraude, alguns outros projetos possivelmente ficaram em segundo plano (por exemplo, aprimoramentos em sistemas administrativos, novos serviços aos profissionais ou outras modalidades de fiscalização).

Quantificar financeiramente o custo de oportunidade é desafiador, mas podemos refletir sobre *o que foi deixado de implementar* ao focar na solução de fraude. Suponha que, em vez de investir ~R$ 80 mil de esforço e recursos neste sistema, o CREA pudesse ter investido em, digamos, **modernização do portal de serviços ou atendimento ao profissional**. Esse projeto alternativo poderia trazer ganhos diferentes, talvez melhoria de satisfação dos usuários ou economia em atendimento presencial. Entretanto, tais benefícios são qualitativos e de longo prazo. Já o sistema antifraude tem um apelo direto à missão fiscalizatória do Conselho e à proteção da sociedade, além de impactar diretamente a eficiência e resultados da fiscalização.

Em termos práticos, o custo de oportunidade aqui se manifesta principalmente pelo **tempo das equipes internas**: os técnicos e gestores envolvidos no projeto de IA poderiam ter dedicado esse tempo a outras demandas. Se estimamos ~700 horas totais investidas pelas equipes, e assumindo que esses profissionais poderiam gerar valor similar atuando em outro projeto, esse valor (700h * ~R$ 60/h ≈ **R$ 42 mil**) seria a referência de “investimento alternativo” (ou seja, benefício que deixou de ser gerado em outra iniciativa)[[9]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=Em%20termos%20pr%C3%A1ticos%2C%20o%20custo,a%20refer%C3%AAncia%20de%20%E2%80%9Cinvestimento%20alternativo%E2%80%9D)[[10]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=projeto%20de%20IA%20poderiam%20ter,a%20refer%C3%AAncia%20de%20%E2%80%9Cinvestimento%20alternativo%E2%80%9D).

Contudo, é importante notar que o projeto de detecção de fraudes alinha-se às prioridades estratégicas do CREA (combater exercício ilegal da profissão e irregularidades), de modo que o custo de oportunidade efetivo é baixo, dificilmente haveria outra iniciativa capaz de gerar um **impacto tão significativo nas métricas-fim** (fiscalizações, infrações evitadas) com igual montante de recurso. Em suma, embora possamos reconhecer que houve renúncia a outras melhorias durante o desenvolvimento do modelo, o ganho esperado com a implementação **compensa largamente** esse custo de oportunidade implícito.

## 1.5 Estimativa de Impacto Positivo em Métricas de Negócio

A implementação do modelo de IA para detecção de fraudes traz impactos diretos em **métricas-chave de desempenho do CREA**, ligadas à sua função fiscalizatória e à eficiência operacional. Destacam-se os seguintes efeitos positivos esperados:

- **Aumento no número de fraudes detectadas (Recall absoluto)**: O principal objetivo do modelo é elevar o *recall* da fiscalização, ou seja, identificar uma parcela muito maior das fraudes que ocorrem. Historicamente, com métodos tradicionais (denúncias e fiscalizações aleatórias), a identificação de fraudes era bastante limitada. Por exemplo, em uma base de mais de 1 milhão de ARTs analisadas, apenas 108 foram rotuladas como fraude confirmada (amostra utilizada no treinamento do modelo) – um recall efetivo de ~0,01%[[11]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=parcela%20muito%20maior%20das%20fraudes,las%2C%20agora%20esse). Com o novo sistema, espera-se detectar muito mais casos. Na fase de validação, o modelo XGBoost alcançou **recall ~0,86 (86%)** para a classe fraude, indicando que a maioria das fraudes presentes nos dados de teste foram capturadas. Em termos práticos, se antes passavam despercebidas, por exemplo, 50% das fraudes (por falta de capacidade de analisá-las), agora esse percentual cai drasticamente. Estudos de mercado corroboram esse ganho: *ferramentas avançadas de análise podem elevar as taxas de detecção de fraude em cerca de 15–20% em relação aos métodos tradicionais*[[12]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=,vezes%2C%20n%C3%A3o%20apenas%20em%20percentuais). Ou seja, se uma fiscalização manual detectava 100 casos por ano, uma solução de IA semelhante poderia elevar para ~118 casos (18 a mais). No nosso caso, dada a base de atuação nacional e o cenário prévio de baixíssima detecção, o salto proporcional tende a ser ainda maior (podendo ser de várias vezes, não apenas em percentuais).

- **Cobertura mais ampla sem aumentar custos**: Com a priorização inteligente proporcionada pelo modelo, cada fiscal pode cobrir muito mais registros de ART. Conforme citado, o CREA-SP elevou suas operações de fiscalização para **774 mil ações em 2023**, ante 462 mil em 2022, mantendo (e até superando) suas metas[[13]](https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes/#:~:text=Ano%20a%20ano%2C%20o%20Crea,mil%2C%20executando%20462%20mil%20opera%C3%A7%C3%B5es)[[14]](https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes/#:~:text=dispon%C3%ADveis%20em%20todas%20as%20unidades,dispon%C3%ADvel%20para%20Android%20e%20iOS). Parte desse aumento deveu-se à tecnologia que *focaliza os casos suspeitos*, permitindo otimizar o trabalho em campo. Métricas de **produtividade** como *ações de fiscalização por fiscal* ou *percentual do universo fiscalizado* melhoram significativamente. Podemos definir como indicador a **taxa de cobertura das ART fiscalizadas**: se existem X ARTs emitidas no período, quantas foram verificadas pelo sistema (seja automaticamente ou via inspeção humana orientada pelo sistema). Com o auxílio da IA, espera-se que praticamente **100% das ARTs sejam analisadas automaticamente** (pelo menos em termos de passar pelo filtro do modelo), e os fiscais concentram suas visitas nos ~5–10% mais suspeitos. Assim, a cobertura efetiva (ações sobre o total de ARTs emitidas) tende a ir a níveis muito altos, diferentemente do cenário anterior em que apenas uma fração pequena era inspecionada devido a limitações de pessoal. Em resumo, a **eficiência operacional** (ações por recurso empregado) cresce. Um exemplo real: a presidente do CREA-SP destacou que o uso de tecnologias de apoio foi *fundamental* para os números expressivos alcançados[[15]](https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes/#:~:text=%E2%80%9CO%20planejamento%2C%20as%20parcerias%20com,j%C3%A1%20est%C3%A3o%20otimizando%20os%20resultados)[[16]](https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes/#:~:text=afirma%20a%20presidente%20do%20Crea,j%C3%A1%20est%C3%A3o%20otimizando%20os%20resultados).

- **Redução de falsos negativos (fraudes não detectadas)**: Diretamente ligado ao recall, uma métrica crítica é o número de fraudes que passam sem identificação (*false negatives*). O modelo visa minimizar esse número. No contexto de negócio, isso significa **reduzir drasticamente o risco de exercícios ilegais não serem coibidos**. Em outras palavras, aumenta-se a **taxa de conformidade** no mercado: mais obras e serviços irregulares serão flagrados, elevando a proporção de atividades fiscalizadas que estão regulares. Essa métrica pode ser vista como *percentual de conformidade após fiscalização*, ou *fraudes evitadas*. Espera-se que, com a ferramenta, a maior parte das atividades irregulares seja enfim detectada e posteriormente regularizada ou punida, diminuindo a incidência de irregularidades ao longo do tempo (efeito dissuasório).

- **Diminuição de falsos positivos para o time de fiscalização**: Embora o foco seja maximizar fraudes encontradas mesmo que ocasione alguma inspeção improdutiva (falso positivo), o uso de IA bem calibrada também **reduz falsos alarmes comparado a regras manuais**. Em sistemas financeiros, por exemplo, IA consegue *reduzir falsos positivos em 20% a 50%* ao mesmo tempo em que aumenta as detecções[[17]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=improdutiva%20,por)[[18]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=consegue%20,cada). No caso do CREA, isso significa que os fiscais gastarão menos tempo investigando casos totalmente regulares (o “tiro no escuro” diminui). A métrica *precisão das inspeções* melhora – a precisão do modelo de fraude ficou em torno de 54% nos testes iniciais, mas com o ajuste de *threshold* para atender limites operacionais, pode-se atingir uma precisão efetiva maior (por exemplo, se revisarem apenas o top 5% mais suspeito, a precisão pode chegar a, digamos, 70% naquela faixa). Isso se traduz em **melhor uso do tempo**: cada visita de fiscalização tem maior probabilidade de encontrar algo errado, evitando deslocamentos e esforços desperdiçados.

- **Melhoria de indicadores de qualidade e confiança**: Indiretamente, o sucesso do sistema antifraude pode elevar indicadores institucionais como a **confiança da sociedade no Conselho** e a **sensação de punição aos infratores**. Embora difíceis de mensurar numericamente, métricas como *índice de satisfação dos profissionais registrados* ou *índice de percepção de valor da anuidade* podem melhorar se o CREA demonstra efetividade na sua fiscalização (afinal, profissionais e empresas idôneas se beneficiam quando a concorrência desleal e o exercício ilegal são coibidos). Esses ganhos de imagem e credibilidade são **benefícios intangíveis** importantes a mencionar, ainda que não entrem diretamente no ROI financeiro.

Em resumo, as métricas de negócio impactadas positivamente incluem: **número absoluto de fraudes identificadas**, **percentual de fraudes identificadas (recall)**, **número de fiscalizações realizadas (cobertura)**, **produtividade por fiscal**, **taxa de êxito das fiscalizações (precisão)** e **indicadores de conformidade e reputação**. Todas apontam para um cenário em que o CREA conseguirá **fazer muito mais (e melhor) com praticamente os mesmos recursos**, graças à inteligência artificial. Esse é exatamente o tipo de melhoria relatado por organizações que adotam IA: por exemplo, instituições financeiras relatam até *37% de aumento na precisão da detecção de fraudes* com IA[[18]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=consegue%20,cada)[[19]](file://file-1MY3px4dX8KYTPKLxQgDqa#:~:text=por%20organiza%C3%A7%C3%B5es%20que%20adotam%20IA%3A,s%C3%A3o%20ating%C3%ADveis%20com%20tais%20tecnologias), confirmando que melhorias substanciais de desempenho são atingíveis com tais tecnologias.

## 1.6 Projeção de Ganhos Diretos e Indiretos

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

## 1.7 Consideração de Cenários (Otimista, Conservador, Pessimista)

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

## 1.8 Cálculo do Payback e ROI do Projeto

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

## 1.9 Pontos de Incerteza e Variáveis Críticas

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

## 1.10 Conclusões e Recomendações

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
## 2.0 Aprimoramento de Modelos

<a id="21-modelo-xgboost"></a>
### 2.1 Introdução  

&emsp;Após a implementação inicial do modelo XGBoost (Sprint anterior), foi conduzida uma etapa de aprimoramento com foco em avaliar se técnicas de calibração de probabilidades poderiam melhorar o equilíbrio entre precisão e recall na detecção de fraudes. O objetivo central foi verificar se ajustes nos scores preditivos poderiam reduzir o número de falsos positivos sem comprometer de forma crítica a captura de fraudes reais.  

#### 2.1.1 Estratégia de Aprimoramento  

&emsp;O aprimoramento consistiu em aplicar dois métodos de calibração ao modelo XGBoost já treinado:  

- **Calibração Sigmoid:** mapeia as probabilidades preditas a partir de uma regressão logística auxiliar.  
- **Calibração Isotônica:** utiliza uma função não paramétrica e mais flexível para ajustar as probabilidades.  

&emsp;Essas abordagens são recomendadas em problemas de classificação desbalanceada, pois podem alinhar melhor as probabilidades estimadas com a realidade observada.  

#### 2.1.2 Avaliação Comparativa  

&emsp;Na tabela a seguir, estão resumidos os resultados dos modelos calibrados em comparação com o **baseline (Sprint anterior)**:  

| Modelo                     | Acurácia | Precisão | Recall | Specificity | F1-score |
|-----------------------------|----------|----------|--------|-------------|----------|
| XGBoost baseline (Sprint 3)     | 0.9719   | 0.7903   | 0.9423 | 0.9749      | 0.8596   |
| XGBoost calibrado (sigmoid)     | 0.9719   | 0.8462   | 0.8462 | 0.9846      | 0.8462   |
| XGBoost calibrado (isotônico)   | 0.9667   | 0.8235   | 0.8077 | 0.9826      | 0.8155   |

&emsp;Observa-se que:  
- Os modelos calibrados obtiveram maior precisão (reduzindo falsos positivos), mas perderam desempenho em recall, deixando passar mais fraudes.  
- O baseline manteve recall elevado (~94%), ainda que com maior número de falsos positivos.  

#### 2.1.3 Conclusão do Aprimoramento  

&emsp;Dado o contexto do problema, em que não deixar fraudes passarem é a prioridade, o modelo baseline da Sprint anterior continua sendo a melhor escolha. Apesar de apresentar mais falsos positivos, ele captura a maior parte das fraudes, reduzindo o risco de casos críticos não serem detectados.  

&emsp;A calibração, embora tenha melhorado a precisão, implicou em perdas no recall que tornam o uso inviável neste cenário. Assim, o baseline permanece como o modelo recomendado para implantação e monitoramento.  

<a id="22-modelo-rnn"></a>
### 2.2 Modelo RNN Aprimorado

<a id="23-modelo-negocios"></a>
### 2.3 Parametrização das Regras de Negócio

O objetivo deste modelo é **parametrizar e validar regras de negócio aplicáveis às ARTs (Anotações de Responsabilidade Técnica)**.
Com base em um dataset histórico, as novas ARTs são avaliadas segundo um conjunto de regras definidas, retornando se cada ART cumpre ou não cada regra, além de identificar quais regras não foram atendidas. Nesse momento foi mudado a lógica utilizada no decorrer da sprint 3 para ser mais focada em parametrizar as regras de negócios das ARTs e menos focada em uma construção de modelo em si. O que nos trás mais controle sobre os outputs.

#### 2.3.1 Estrutura dos Dados

**Dataset Histórico**

* Arquivo de entrada: **`all_arts.csv`**
* Contém as ARTs já registradas no passado, servindo como base de comparação e referência.

A médio-longo prazo o plano seria a construção de uma API que fosse capaz de conectar as ARTs novas com esse modelo, dessa forma cada parametrização de negócios contaria com um amparo dessas novas ARTs, o que tornaria a parametrização ainda mais completa.

**Dataset de Validação**

Para a avaliação do modelo, foi utilizado o subconjunto do histórico, criado **removendo 100 amostras aleatórias** do `all_arts.csv`, no futuro essa seria as ARTs a serem validadas, idependente do tamanho.

#### 2.3.2 Regras de Negócio Implementadas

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


#### 2.3.3 Como Executar o Notebook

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

#### 2.3.4 Resultados Esperados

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
## 3.0 Escolha dos Modelos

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

## Referências

CREA-SP. *Crea-SP segue batendo recorde de fiscalizações*. São Paulo: Conselho Regional de Engenharia e Agronomia de São Paulo, 2024. Disponível em: <https://www.creasp.org.br/noticias/crea-sp-segue-batendo-recorde-de-fiscalizacoes>. Acesso em: 23 set. 2025.

PORTAL SALÁRIO. *Média salarial de Cientista de Dados (Data Scientist) – Brasil*. 2025. Disponível em: <https://www.salario.com.br/profissao/cientista-de-dados/>. Acesso em: 23 set. 2025.

NOBUG TECNOLOGIA. *Quanto custa implementar um projeto de IA*. 2023. Disponível em: <https://www.nobug.com.br/blog/quanto-custa-implementar-um-projeto-de-ia/>. Acesso em: 23 set. 2025.

SPACEO TECHNOLOGIES. *How Much Does Software Maintenance Cost?*. 2022. Disponível em: <https://spaceo.ca/blog/software-maintenance-cost/>. Acesso em: 23 set. 2025.

FURLAN, J. *Como medir o ROI em Inteligência Artificial – Guia 2025*. São Paulo: 2024. Disponível em: <https://www.joaofurlan.com.br/roi-em-ia/>. Acesso em: 23 set. 2025.

MCKINSEY & COMPANY. *Fraud management: Recovering value through next-generation solutions*. 2020. Disponível em: <https://www.mckinsey.com/industries/financial-services/our-insights/fraud-management-recovering-value-through-next-generation-solutions>. Acesso em: 23 set. 2025.

CONFEA. *Taxas de Anuidade, ART e Multas – Exercício 2025*. Conselho Federal de Engenharia e Agronomia, 2025. Disponível em: <https://www.confea.org.br/>. Acesso em: 23 set. 2025.

MCKINSEY & COMPANY. *Building the AI bank of the future*. 2020. Disponível em: <https://www.mckinsey.com/industries/financial-services/our-insights/building-the-ai-bank-of-the-future>. Acesso em: 23 set. 2025.

COLUNA LUIZ TITO. *Crea-MG intensifica fiscalização e identifica mais de 16 mil irregularidades em 2024*. Bem Minas, 13 fev. 2025. Disponível em: <https://colunaluiztito.com.br/cidades/crea-mg-intensifica-fiscalizacao-e-identifica-mais-de-16-mil-irregularidades-em-2024/>. Acesso em: 23 set. 2025.

CREA-ES. *2023 consolidou atuação do Crea-ES em favor dos profissionais e em defesa da sociedade*. Vitória: Conselho Regional de Engenharia e Agronomia do Espírito Santo, 2024. Disponível em: <https://portal.creaes.org.br/2023-consolidou-atuacao-do-crea-es-em-favor-dos-profissionais-e-em-defesa-da-sociedade/>. Acesso em: 23 set. 2025.

SINAIT; O GLOBO. *Os custos humanos e econômicos dos acidentes de trabalho*. Brasília: Sindicato Nacional dos Auditores Fiscais do Trabalho, 2011. Disponível em: <https://www.sinait.org.br/noticia/3030/os-custos-humanos-e-economicos-dos-acidentes-de-trabalho>. Acesso em: 23 set. 2025.

IBGE. *Inflação – IPCA acumulado 12 meses (Agosto/2025)*. Instituto Brasileiro de Geografia e Estatística, 2025. Disponível em: <https://www.ibge.gov.br/explica/inflacao.php>. Acesso em: 23 set. 2025.


