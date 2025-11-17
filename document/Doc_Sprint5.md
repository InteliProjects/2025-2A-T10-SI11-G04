# Análise Técnica do Frontend FraudBusters - Sprint 5

## Sumário 
- [1. Análise de Usabilidade no Frontend](#1-análise-de-usabilidade-no-frontend)
  - [1.1 Arquitetura da Interface](#11-arquitetura-da-interface)
  - [1.2 Componentes e Estrutura](#12-componentes-e-estrutura)
- [2. Design System e Padronização](#2-design-system-e-padronização)
  - [2.1 Streamlit como Framework Base](#21-streamlit-como-framework-base)
  - [2.2 Customizações de Estilo](#22-customizações-de-estilo)
- [3. Aplicação das Heurísticas de Nielsen](#3-aplicação-das-heurísticas-de-nielsen)
  - [3.1 Visibilidade do Status do Sistema](#31-visibilidade-do-status-do-sistema)
  - [3.2 Correspondência entre Sistema e Mundo Real](#32-correspondência-entre-sistema-e-mundo-real)
  - [3.3 Controle e Liberdade do Usuário](#33-controle-e-liberdade-do-usuário)
- [4. Análise de Acessibilidade](#4-análise-de-acessibilidade)
  - [4.1 Implementações de Acessibilidade](#41-implementações-de-acessibilidade)
  - [4.2 Oportunidades de Melhoria](#42-oportunidades-de-melhoria)
- [5. Funcionalidades Implementadas](#5-funcionalidades-implementadas)
  - [5.1 Upload de Arquivos CSV/Parquet](#51-upload-de-arquivos-csvparquet)
  - [5.2 Input Manual de ART](#52-input-manual-de-art)
  - [5.3 Gerenciamento de Tarefas](#53-gerenciamento-de-tarefas)
- [6. Recomendações para Aprimoramento](#6-recomendações-para-aprimoramento)
- [7. Considerações Finais](#7-considerações-finais)

## 1. Análise de Usabilidade no Frontend

### 1.1 Arquitetura da Interface

&emsp;A aplicação do grupo FraudBusters demonstra uma boa organização arquitetural, utilizando Streamlit como framework principal com uma estrutura modular bem definida que facilita a manutenção e evolução do sistema:

![Exemplo de Interface - Upload CSV](../assets/paginaInputCSV.png)
*Figura 1: Interface de upload de arquivos CSV demonstrando a organização visual clara*

- **Arquivo principal**: `app.py` - Orquestra eficientemente a aplicação e gerencia o roteamento entre páginas
- **Componentes**: Organizados estrategicamente no diretório `components/` para máxima reutilização
- **Páginas**: Separadas logicamente no diretório `pages/` para cada funcionalidade específica
- **Serviços**: Módulos de integração com APIs bem estruturados no diretório `services/`
- **Utilitários**: Funções auxiliares de formatação organizadas no diretório `utils/`

&emsp;Esta arquitetura modular representa uma excelente prática de desenvolvimento, facilitando futuras expansões e manutenções do sistema.

### 1.2 Componentes e Estrutura

&emsp;A interface apresenta uma composição harmoniosa de componentes bem estruturados:

![Interface de Input Manual](../assets/paginaInputManual.png)
*Figura 2: Formulário de input manual demonstrando a organização dos componentes*

1. **Header (`header.py`)**: Cabeçalho com título e subtítulo explicativo para orientar o usuário
2. **Results (`results.py`)**: Componente para exibição dos resultados de análise de forma clara e intuitiva
3. **Páginas funcionais**: Três páginas principais organizadas e acessíveis via sistema de abas intuitivo

## 2. Design System e Padronização

### 2.1 Streamlit como Framework Base de Design System

&emsp;A aplicação aproveita o Streamlit como framework base e oferece recursos importantes ao usuário:

![Gerenciador de Tarefas](../assets/paginaGerenciador.png)
*Figura 3: Interface do gerenciador de tarefas mostrando a consistência visual do framework*

- **Componentes padronizados nativos do Streamlit**: Garantem consistência visual e comportamental
- **Responsividade automática**: Graças ao framework, a aplicação adapta-se naturalmente a diferentes dispositivos
- **Tema consistente**: Uniformidade visual em toda a aplicação
- **Sistema de cores integrado**: Proporciona harmonia visual eficaz

&emsp;O Streamlit se mostra uma escolha estratégica para prototipagem rápida e desenvolvimento ágil, oferecendo componentes robustos que atendem às necessidades específicas do projeto. Para futuras expansões, o CREASP pode considerar a integração gradual com sistemas de design mais abrangentes.

### 2.2 Customizações de Estilo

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

## 3. Aplicação das Heurísticas de Nielsen

### 3.1 Visibilidade do Status do Sistema

&emsp;A aplicação demonstra excelente implementação desta heurística:

![Tela de Carregamento](../assets/Tela_Carregamento.png)
*Figura 5: Tela de carregamento demonstrando feedback visual durante processamento*

**Implementações de destaque**:

1. **Status da API**: Indicadores visuais intuitivos e claros sobre disponibilidade dos serviços
2. **Progresso do formulário**: Barra de progresso elegante no input manual que orienta o usuário
3. **Estados de processamento**: Indicadores informativos durante upload e análise de arquivos

**Resultado**: Esta heurística foi implementada com muito cuidado pelo grupo, fornecendo feedback constante e transparente sobre o estado atual do sistema, garantindo que os usuários permaneçam sempre informados sobre o progresso de suas ações.

### 3.2 Correspondência entre Sistema e Mundo Real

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

### 3.3 Controle e Liberdade do Usuário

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

## 4. Análise de Acessibilidade

### 4.1 Implementações de Acessibilidade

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

### 4.2 Oportunidades e Recomendações de Melhoria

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