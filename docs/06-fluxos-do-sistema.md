# 06 — Fluxos do Sistema

**Projeto:** Liga Beach Tennis  
**Arquivo:** `docs/06-fluxos-do-sistema.md`  
**Versão:** 1.0  
**Status:** Em revisão

---

## 1. Objetivo

Este documento descreve os principais fluxos de funcionamento do sistema Liga Beach Tennis, apresentando a sequência de ações realizadas pelos administradores e participantes durante o ciclo de vida de um campeonato.

Os fluxos complementam os requisitos funcionais e os casos de uso, ajudando a compreender como as funcionalidades se relacionam e em qual ordem devem ser executadas.

O objetivo é servir como referência para a implementação do sistema, reduzindo ambiguidades e evitando que etapas importantes sejam desenvolvidas sem considerar suas dependências.

## 2. Escopo

Este documento contempla os seguintes processos:

1. Criação de um campeonato.
2. Gerenciamento das inscrições.
3. Encerramento das inscrições.
4. Organização e sorteio dos participantes.
5. Geração das partidas classificatórias.
6. Registro e correção de resultados.
7. Atualização da classificação individual.
8. Identificação dos classificados.
9. Formação das duplas eliminatórias.
10. Realização das semifinais.
11. Realização da final.
12. Consulta pública das informações do campeonato.

Os fluxos devem respeitar as regras de negócio definidas em `02-regras-de-negocio.md`. Quando uma regra ainda não estiver especificada, o fluxo apresenta o comportamento de maneira genérica, deixando a decisão para a definição da regra correspondente.

## 3. Convenções

Os fluxos utilizam as seguintes convenções:

- **Administrador:** responsável por configurar e gerenciar o campeonato.
- **Participante:** jogador inscrito ou pessoa que acompanha as informações do campeonato.
- **Sistema:** responsável por validar informações, executar cálculos e atualizar os dados.
- **Etapa classificatória:** fase em que os participantes disputam partidas para estabelecer uma classificação individual.
- **Etapa eliminatória:** fase composta pelas semifinais e pela final.

As operações administrativas devem ser realizadas por usuários autorizados.

## 4. Visão geral do ciclo de vida

O campeonato segue um fluxo geral composto por preparação, inscrições, organização, classificação e eliminatórias.

```mermaid
flowchart TD
    A([Início]) --> B[Criar campeonato]
    B --> C[Configurar informações]
    C --> D[Abrir inscrições]
    D --> E[Receber inscrições]
    E --> F{Encerrar inscrições?}
    F -- Não --> E
    F -- Sim --> G[Validar participantes]
    G --> H[Organizar participantes]
    H --> I[Gerar partidas classificatórias]
    I --> J[Realizar partidas]
    J --> K[Registrar resultados]
    K --> L{Todas as partidas concluídas?}
    L -- Não --> J
    L -- Sim --> M[Calcular classificação]
    M --> N[Identificar classificados]
    N --> O[Formar duplas eliminatórias]
    O --> P[Gerar semifinais]
    P --> Q[Registrar resultados das semifinais]
    Q --> R[Gerar final]
    R --> S[Registrar resultado da final]
    S --> T[Definir campeão]
    T --> U([Campeonato finalizado])
```

O diagrama representa o fluxo principal. Situações excepcionais, como desistências, resultados corrigidos e quantidade incompatível de participantes, devem ser tratadas conforme as regras de negócio.

## 5. Fluxo 01 — Criação do campeonato

**Ator principal:** Administrador  
**Objetivo:** cadastrar um novo campeonato no sistema.

### Pré-condições

- O administrador possui autorização para gerenciar campeonatos.

### Fluxo principal

1. O administrador acessa a área de gerenciamento.
2. Seleciona a opção de criar campeonato.
3. O sistema apresenta o formulário de cadastro.
4. O administrador informa os dados necessários.
5. O administrador confirma a criação.
6. O sistema valida os dados.
7. O sistema registra o campeonato.
8. O campeonato fica disponível para gerenciamento.

### Fluxos alternativos

- **Dados inválidos:** o sistema informa os campos que precisam ser corrigidos.
- **Dados incompletos:** o sistema solicita o preenchimento das informações obrigatórias.
- **Cancelamento:** o administrador pode cancelar a operação antes da confirmação.

```mermaid
flowchart TD
    A([Início]) --> B[Administrador acessa gerenciamento]
    B --> C[Seleciona criar campeonato]
    C --> D[Preenche informações]
    D --> E[Confirma cadastro]
    E --> F{Dados válidos?}
    F -- Não --> G[Exibir erros]
    G --> D
    F -- Sim --> H[Salvar campeonato]
    H --> I([Campeonato criado])
```

**Requisitos relacionados:** RF001, RF002.  
**Caso de uso relacionado:** UC001.

## 6. Fluxo 02 — Gerenciamento das inscrições

**Ator principal:** Administrador  
**Objetivo:** cadastrar os participantes interessados em disputar o campeonato.

### Pré-condições

- O campeonato foi criado.
- As inscrições estão abertas.

### Fluxo principal

1. O administrador acessa o campeonato.
2. Seleciona a área de participantes ou inscrições.
3. Informa os dados do jogador.
4. O sistema valida as informações.
5. O sistema verifica se o participante já está cadastrado conforme as regras de identificação definidas.
6. O sistema registra a inscrição.
7. O participante passa a integrar a lista de inscritos.
8. O administrador pode repetir o processo para outros jogadores.

### Fluxos alternativos

- **Participante já cadastrado:** o sistema informa a existência do cadastro e permite utilizar o registro existente, conforme as regras definidas.
- **Dados inválidos:** o sistema solicita correção.
- **Inscrições encerradas:** o sistema impede novas inscrições.
- **Cancelamento de inscrição:** o administrador realiza o cancelamento conforme as regras do campeonato.

```mermaid
flowchart TD
    A([Início]) --> B[Acessar inscrições]
    B --> C[Informar dados do participante]
    C --> D[Validar informações]
    D --> E{Cadastro válido?}
    E -- Não --> F[Exibir inconsistências]
    F --> C
    E -- Sim --> G{Pode ser inscrito?}
    G -- Não --> H[Informar motivo]
    G -- Sim --> I[Registrar inscrição]
    I --> J[Atualizar lista de inscritos]
    J --> K{Cadastrar outro participante?}
    K -- Sim --> C
    K -- Não --> L([Fim])
```

**Requisitos relacionados:** RF005, RF006, RF008, RF009, RF010.  
**Casos de uso relacionados:** UC005, UC008.

## 7. Fluxo 03 — Encerramento das inscrições

**Ator principal:** Administrador  
**Objetivo:** finalizar o período de inscrições e preparar o campeonato para sua organização.

### Pré-condições

- O campeonato existe.
- As inscrições estão abertas.

### Fluxo principal

1. O administrador acessa o gerenciamento do campeonato.
2. Seleciona a opção de encerrar inscrições.
3. O sistema apresenta a quantidade de participantes inscritos.
4. O administrador confirma o encerramento.
5. O sistema verifica as condições necessárias para prosseguir.
6. O sistema altera o estado das inscrições para encerradas.
7. Novas inscrições deixam de ser permitidas.
8. O campeonato fica disponível para organização da etapa classificatória.

### Fluxos alternativos

- **Quantidade insuficiente ou incompatível de participantes:** o sistema informa a situação e impede o avanço quando as condições necessárias não forem atendidas.
- **Cancelamento:** o administrador pode desistir do encerramento antes da confirmação.
- **Inscrições já encerradas:** o sistema informa que a operação já foi realizada.

```mermaid
flowchart TD
    A([Início]) --> B[Solicitar encerramento]
    B --> C[Exibir quantidade de inscritos]
    C --> D{Administrador confirma?}
    D -- Não --> E([Operação cancelada])
    D -- Sim --> F[Validar participantes]
    F --> G{Condições atendidas?}
    G -- Não --> H[Exibir pendências]
    G -- Sim --> I[Encerrar inscrições]
    I --> J([Inscrições encerradas])
```

**Requisitos relacionados:** RF011.  
**Caso de uso relacionado:** UC011.

## 8. Fluxo 04 — Organização e sorteio dos participantes

**Ator principal:** Administrador  
**Responsável pela execução:** Sistema  
**Objetivo:** organizar os participantes para a etapa classificatória.

### Pré-condições

- As inscrições foram encerradas.
- A lista de participantes está disponível.
- As regras de organização da etapa classificatória estão definidas.

### Fluxo principal

1. O administrador acessa a organização do campeonato.
2. Solicita a realização do sorteio ou organização dos participantes.
3. O sistema verifica a quantidade de participantes.
4. O sistema aplica o método de organização definido nas regras de negócio.
5. O sistema apresenta a distribuição gerada.
6. O administrador confere o resultado.
7. O administrador confirma a organização.
8. O sistema registra a distribuição confirmada.

### Fluxos alternativos

- **Quantidade incompatível:** o sistema informa que a quantidade de participantes não atende às condições necessárias.
- **Distribuição não satisfatória:** o administrador pode solicitar nova organização, se permitido pelas regras.
- **Cancelamento:** a distribuição não é confirmada e nenhuma etapa dependente é iniciada.
- **Distribuição já confirmada:** alterações posteriores dependem das permissões e regras de alteração do campeonato.

### Observação importante

O método exato de organização deve seguir o documento `02-regras-de-negocio.md`.

Não se deve presumir que a competição utilizará grupos ou uma distribuição específica sem que isso esteja formalmente definido.

```mermaid
flowchart TD
    A([Início]) --> B[Solicitar organização]
    B --> C[Verificar participantes]
    C --> D{Quantidade compatível?}
    D -- Não --> E[Informar incompatibilidade]
    E --> F([Aguardar correção])
    D -- Sim --> G[Executar método definido]
    G --> H[Exibir distribuição]
    H --> I{Administrador confirma?}
    I -- Não --> J[Revisar ou gerar nova distribuição]
    J --> H
    I -- Sim --> K[Salvar organização]
    K --> L([Organização confirmada])
```

**Requisitos relacionados:** RF012, RF013, RF014.  
**Caso de uso relacionado:** UC012.

## 9. Fluxo 05 — Geração das partidas classificatórias

**Ator principal:** Administrador  
**Responsável pela execução:** Sistema  
**Objetivo:** gerar as partidas que compõem a etapa classificatória.

### Pré-condições

- A organização dos participantes foi confirmada.
- As regras de formação e rotação das duplas estão definidas.

### Fluxo principal

1. O administrador acessa a etapa classificatória.
2. Solicita a geração das partidas.
3. O sistema consulta os participantes confirmados.
4. O sistema aplica as regras de formação das duplas rotativas.
5. O sistema organiza as partidas.
6. O sistema verifica se cada participante possui a quantidade prevista de partidas.
7. O sistema apresenta a programação.
8. O administrador confere e confirma a geração.
9. O sistema registra as partidas.

### Fluxos alternativos

- **Participante ausente da organização:** o sistema informa a inconsistência.
- **Quantidade de partidas incorreta:** o sistema impede a confirmação.
- **Conflito na formação das duplas:** o sistema informa a impossibilidade de gerar a programação.
- **Geração já realizada:** o sistema deve evitar a duplicação de partidas.

### Regra conhecida do projeto

Na etapa classificatória, cada jogador deve disputar três partidas, cada uma composta por um set. As duplas são rotativas.

A lógica exata de rotação deve ser especificada nas regras de negócio antes da implementação.

```mermaid
flowchart TD
    A([Início]) --> B[Solicitar geração das partidas]
    B --> C[Consultar participantes]
    C --> D[Aplicar regras de rotação]
    D --> E[Gerar partidas]
    E --> F[Validar programação]
    F --> G{Programação válida?}
    G -- Não --> H[Informar inconsistências]
    H --> D
    G -- Sim --> I[Exibir programação]
    I --> J{Administrador confirma?}
    J -- Não --> K([Geração cancelada])
    J -- Sim --> L[Salvar partidas]
    L --> M([Etapa classificatória organizada])
```

**Requisitos relacionados:** RF015, RF016.  
**Caso de uso relacionado:** UC012.

## 10. Fluxo 06 — Realização das partidas e registro dos resultados

**Ator principal:** Administrador  
**Objetivo:** registrar os resultados das partidas classificatórias.

### Pré-condições

- As partidas foram geradas.
- Os participantes e as duplas estão definidos.

### Fluxo principal

1. Os participantes realizam a partida.
2. O administrador acessa a lista de partidas.
3. Seleciona a partida correspondente.
4. Informa o resultado.
5. O sistema valida os dados.
6. O sistema registra o resultado.
7. O sistema atualiza o estado da partida.
8. O sistema atualiza os dados necessários para a classificação individual.

### Fluxos alternativos

- **Resultado inválido:** o sistema solicita correção.
- **Partida ainda não realizada:** não deve ser registrada como concluída.
- **Partida já registrada:** o sistema deve permitir consulta e, caso autorizado, correção.
- **Erro no registro:** o administrador pode revisar as informações antes da confirmação.

### Correção de resultados

Quando um resultado precisar ser corrigido:

1. O administrador seleciona a partida.
2. Solicita a edição do resultado.
3. O sistema valida a alteração.
4. O sistema registra o novo resultado.
5. O sistema recalcula os dados de classificação afetados.

O comportamento de auditoria e o controle de alterações devem seguir as decisões técnicas e as regras de negócio.

```mermaid
flowchart TD
    A([Início]) --> B[Selecionar partida]
    B --> C[Informar resultado]
    C --> D[Validar resultado]
    D --> E{Resultado válido?}
    E -- Não --> F[Exibir erro]
    F --> C
    E -- Sim --> G[Registrar resultado]
    G --> H[Atualizar situação da partida]
    H --> I[Atualizar classificação]
    I --> J([Resultado registrado])
```

**Requisitos relacionados:** RF017, RF018, RF019, RF021.  
**Caso de uso relacionado:** UC017.

## 11. Fluxo 07 — Atualização da classificação individual

**Ator principal:** Sistema  
**Objetivo:** calcular a classificação individual dos participantes com base nos resultados registrados.

### Pré-condições

- Existem partidas classificatórias registradas.
- As regras de pontuação e desempate estão definidas.

### Fluxo principal

1. O sistema identifica os resultados válidos das partidas.
2. Consulta os participantes envolvidos.
3. Calcula as vitórias de cada jogador.
4. Calcula o saldo de pontos de cada jogador.
5. Aplica os critérios de ordenação definidos nas regras de negócio.
6. Atualiza a classificação.
7. Disponibiliza a classificação para consulta.

### Fluxos alternativos

- **Partidas pendentes:** a classificação pode ser apresentada como parcial, desde que identificada como tal.
- **Resultado corrigido:** o sistema recalcula a classificação afetada.
- **Empate não resolvido pelos critérios disponíveis:** o sistema sinaliza a situação para tratamento conforme as regras de negócio.

### Critérios conhecidos

A classificação individual considera:

1. Número de vitórias.
2. Saldo de pontos.

A aplicação de critérios adicionais de desempate depende de definição formal nas regras de negócio.

```mermaid
flowchart TD
    A([Início]) --> B[Consultar resultados]
    B --> C[Calcular vitórias]
    C --> D[Calcular saldo de pontos]
    D --> E[Aplicar critérios de classificação]
    E --> F{Existem empates não resolvidos?}
    F -- Sim --> G[Sinalizar empate]
    F -- Não --> H[Ordenar participantes]
    G --> I[Aguardar regra ou intervenção]
    I --> H
    H --> J[Atualizar classificação]
    J --> K([Classificação disponível])
```

**Requisitos relacionados:** RF020, RF021, RF022.  
**Caso de uso relacionado:** UC020.

## 12. Fluxo 08 — Identificação dos classificados

**Ator principal:** Sistema  
**Objetivo:** identificar os participantes que avançarão para a etapa eliminatória.

### Pré-condições

- A etapa classificatória foi concluída.
- Todos os resultados necessários estão registrados.
- A classificação está atualizada.
- Os critérios de classificação estão definidos.

### Fluxo principal

1. O sistema verifica se todas as partidas classificatórias foram concluídas.
2. Consulta a classificação individual.
3. Aplica os critérios de classificação definidos.
4. Identifica os participantes classificados.
5. Apresenta a lista ao administrador.
6. O administrador confere o resultado.
7. O sistema registra a classificação para a etapa seguinte.

### Fluxos alternativos

- **Partidas pendentes:** o sistema impede a definição definitiva dos classificados.
- **Empate pendente:** o sistema solicita a resolução conforme os critérios definidos.
- **Quantidade de classificados incompatível:** o sistema informa a inconsistência e impede a geração da etapa seguinte.

```mermaid
flowchart TD
    A([Início]) --> B[Verificar partidas]
    B --> C{Todas concluídas?}
    C -- Não --> D[Informar partidas pendentes]
    D --> E([Aguardar resultados])
    C -- Sim --> F[Consultar classificação]
    F --> G[Aplicar critérios de classificação]
    G --> H{Classificação válida?}
    H -- Não --> I[Resolver pendências]
    I --> G
    H -- Sim --> J[Identificar classificados]
    J --> K[Exibir resultado]
    K --> L([Classificados definidos])
```

**Requisitos relacionados:** RF022, RF023.  
**Casos de uso relacionados:** UC020, UC023.

## 13. Fluxo 09 — Formação das duplas eliminatórias

**Ator principal:** Sistema  
**Responsável pela confirmação:** Administrador  
**Objetivo:** formar as duplas que disputarão a etapa eliminatória.

### Pré-condições

- A classificação individual foi concluída.
- Os participantes classificados foram identificados.
- A regra de formação das duplas está definida.

### Fluxo principal

1. O administrador solicita a formação das duplas.
2. O sistema consulta a classificação final.
3. O sistema identifica os participantes elegíveis.
4. Aplica o critério de formação das duplas.
5. Gera as duplas eliminatórias.
6. Apresenta a composição ao administrador.
7. O administrador confere e confirma.
8. O sistema registra as duplas.

### Regra previamente discutida

Foi discutida a seguinte lógica de combinação entre posições:

- Primeiro colocado com terceiro colocado.
- Segundo colocado com quarto colocado.

A aplicação definitiva dessa regra, incluindo a interpretação das posições e a quantidade de participantes envolvidos, deve estar registrada em `02-regras-de-negocio.md`.

### Fluxos alternativos

- **Classificação incompleta:** o sistema impede a formação das duplas.
- **Quantidade insuficiente de classificados:** o sistema informa a inconsistência.
- **Formação inválida:** o sistema solicita revisão.
- **Alteração após confirmação:** depende de autorização e das regras de alteração do campeonato.

```mermaid
flowchart TD
    A([Início]) --> B[Solicitar formação das duplas]
    B --> C[Consultar classificação]
    C --> D[Identificar participantes elegíveis]
    D --> E{Quantidade e classificação válidas?}
    E -- Não --> F[Informar pendências]
    F --> G([Aguardar correção])
    E -- Sim --> H[Aplicar regra de formação]
    H --> I[Gerar duplas]
    I --> J[Exibir composição]
    J --> K{Administrador confirma?}
    K -- Não --> L[Revisar formação]
    L --> H
    K -- Sim --> M[Registrar duplas]
    M --> N([Duplas definidas])
```

**Requisitos relacionados:** RF024, RF025.  
**Caso de uso relacionado:** UC023.

## 14. Fluxo 10 — Geração e realização das semifinais

**Ator principal:** Sistema  
**Responsável pela confirmação:** Administrador  
**Objetivo:** organizar os confrontos semifinais da etapa eliminatória.

### Pré-condições

- As duplas eliminatórias foram confirmadas.
- As regras dos confrontos estão definidas.

### Fluxo principal

1. O administrador solicita a geração das semifinais.
2. O sistema consulta as duplas confirmadas.
3. O sistema aplica o critério de organização dos confrontos.
4. O sistema gera duas partidas semifinais.
5. O administrador confere os confrontos.
6. O administrador confirma a geração.
7. As partidas são realizadas.
8. O administrador registra os resultados.
9. O sistema identifica as duplas vencedoras.

### Regra conhecida

As quatro duplas formadas disputam diretamente duas semifinais.

### Fluxos alternativos

- **Duplas incompletas:** o sistema impede a geração dos confrontos.
- **Confrontos inválidos:** o sistema solicita revisão.
- **Resultado não registrado:** o sistema não permite identificar definitivamente os finalistas.
- **Resultado corrigido:** o sistema atualiza a identificação das duplas vencedoras.

```mermaid
flowchart TD
    A([Início]) --> B[Consultar duplas]
    B --> C[Organizar confrontos]
    C --> D[Gerar duas semifinais]
    D --> E[Administrador confere]
    E --> F{Confirma?}
    F -- Não --> C
    F -- Sim --> G[Realizar partidas]
    G --> H[Registrar resultados]
    H --> I[Identificar vencedores]
    I --> J{Duas vencedoras identificadas?}
    J -- Não --> K[Aguardar ou corrigir resultados]
    K --> H
    J -- Sim --> L([Finalistas definidos])
```

**Requisitos relacionados:** RF026, RF027.  
**Caso de uso relacionado:** UC025.

## 15. Fluxo 11 — Geração e realização da final

**Ator principal:** Sistema  
**Responsável pelo registro:** Administrador  
**Objetivo:** organizar a final e determinar a dupla campeã.

### Pré-condições

- As duas semifinais foram concluídas.
- Os resultados foram registrados.
- As duas duplas finalistas foram identificadas.

### Fluxo principal

1. O sistema identifica as duplas vencedoras das semifinais.
2. O administrador solicita a geração da final.
3. O sistema cria a partida final.
4. O administrador confere a partida.
5. A final é realizada.
6. O administrador registra o resultado.
7. O sistema valida o resultado.
8. O sistema identifica a dupla vencedora.
9. O campeonato é marcado como finalizado.
10. O resultado final fica disponível para consulta.

### Fluxos alternativos

- **Semifinal pendente:** o sistema impede a geração da final.
- **Resultado inválido:** o sistema solicita correção.
- **Final não realizada:** o campeonato permanece sem campeão definido.
- **Resultado corrigido:** o sistema atualiza o resultado e a identificação do campeão conforme as regras de alteração.

```mermaid
flowchart TD
    A([Início]) --> B[Consultar resultados das semifinais]
    B --> C{Duas finalistas definidas?}
    C -- Não --> D[Informar pendências]
    D --> E([Aguardar resultados])
    C -- Sim --> F[Gerar partida final]
    F --> G[Realizar final]
    G --> H[Registrar resultado]
    H --> I{Resultado válido?}
    I -- Não --> J[Solicitar correção]
    J --> H
    I -- Sim --> K[Identificar dupla campeã]
    K --> L[Finalizar campeonato]
    L --> M([Campeão definido])
```

**Requisitos relacionados:** RF028, RF029, RF030.  
**Casos de uso relacionados:** UC027, UC028.

## 16. Fluxo 12 — Consulta pública do campeonato

**Ator principal:** Participante  
**Objetivo:** consultar informações e acompanhar o andamento do campeonato.

### Pré-condições

- O campeonato está cadastrado.
- As informações estão disponíveis para consulta.

### Fluxo principal

1. O participante acessa a página do campeonato.
2. O sistema apresenta as informações gerais.
3. O participante seleciona a informação desejada.
4. O sistema apresenta os dados disponíveis.

Entre as informações consultáveis estão:

- Dados gerais do campeonato.
- Lista de participantes.
- Programação das partidas.
- Resultados registrados.
- Classificação individual.
- Duplas eliminatórias.
- Semifinais e final.
- Resultado final e campeão.

### Fluxos alternativos

- **Campeonato não encontrado:** o sistema informa que o campeonato não está disponível.
- **Informação ainda não definida:** o sistema apresenta o estado atual da etapa.
- **Campeonato finalizado:** o sistema mantém os resultados disponíveis para consulta, conforme as regras de acesso.

```mermaid
flowchart TD
    A([Início]) --> B[Acessar campeonato]
    B --> C{Campeonato encontrado?}
    C -- Não --> D[Exibir mensagem]
    D --> E([Fim])
    C -- Sim --> F[Exibir informações gerais]
    F --> G[Selecionar informação]
    G --> H[Consultar dados]
    H --> I[Exibir resultados]
    I --> J{Deseja consultar outra informação?}
    J -- Sim --> G
    J -- Não --> E
```

**Requisitos relacionados:** RF031, RF032, RF033.  
**Casos de uso relacionados:** UC030, UC031.

## 17. Estados do campeonato

O campeonato passa por diferentes estados ao longo de seu ciclo de vida.

A tabela abaixo apresenta uma proposta conceitual para orientar a implementação. Os nomes definitivos, as condições de transição e as permissões de alteração devem ser consolidados na modelagem de dados e nas decisões técnicas.

| Estado conceitual | Descrição |
|---|---|
| Em preparação | Campeonato criado, ainda em configuração. |
| Inscrições abertas | Participantes podem ser inscritos. |
| Inscrições encerradas | Não são permitidas novas inscrições. |
| Em organização | Participantes e partidas estão sendo organizados. |
| Em andamento | As partidas do campeonato estão sendo realizadas. |
| Finalizado | A final foi concluída e o campeão foi definido. |

### Diagrama de estados

```mermaid
stateDiagram-v2
    [*] --> EmPreparacao
    EmPreparacao --> InscricoesAbertas
    InscricoesAbertas --> InscricoesEncerradas
    InscricoesEncerradas --> EmOrganizacao
    EmOrganizacao --> EmAndamento
    EmAndamento --> Finalizado
    Finalizado --> [*]
```

**Observação:** o diagrama representa o caminho principal. Cancelamento, suspensão, reabertura de inscrições e retorno a etapas anteriores não estão definidos neste documento.

## 18. Dependências entre os fluxos

Os processos possuem dependências que impedem a execução de determinadas etapas antes da conclusão das anteriores.

| Processo | Depende de |
|---|---|
| Abrir inscrições | Campeonato criado |
| Encerrar inscrições | Inscrições abertas |
| Organizar participantes | Inscrições encerradas |
| Gerar partidas classificatórias | Organização confirmada |
| Registrar resultados | Partidas geradas |
| Calcular classificação definitiva | Resultados classificatórios completos |
| Identificar classificados | Classificação definitiva |
| Formar duplas eliminatórias | Classificados identificados |
| Gerar semifinais | Duplas confirmadas |
| Gerar final | Semifinais concluídas |
| Definir campeão | Resultado da final registrado |

## 19. Tratamento de erros e situações excepcionais

O sistema deve tratar situações que possam interromper ou comprometer a execução dos fluxos.

| Situação | Comportamento esperado |
|---|---|
| Dados obrigatórios ausentes | Impedir o registro e indicar os campos pendentes. |
| Participante duplicado | Informar a existência do cadastro e aplicar a regra de identificação. |
| Quantidade incompatível de participantes | Impedir o avanço e informar a inconsistência. |
| Partidas não concluídas | Impedir a classificação definitiva. |
| Resultado inválido | Impedir o registro. |
| Resultado corrigido | Recalcular os dados derivados afetados. |
| Empate sem critério definido | Sinalizar a pendência. |
| Duplas incompletas | Impedir a geração dos confrontos. |
| Semifinal sem resultado | Impedir a definição dos finalistas. |
| Final sem resultado | Impedir a definição do campeão. |
| Falha ao salvar informações | Informar que a operação não foi concluída e preservar a integridade dos dados. |

O sistema deve evitar que uma operação incompleta seja apresentada como concluída.

## 20. Rastreabilidade

A tabela relaciona os principais fluxos aos requisitos funcionais e casos de uso.

| Fluxo | Requisitos funcionais | Casos de uso |
|---|---|---|
| Criação do campeonato | RF001–RF002 | UC001 |
| Gerenciamento das inscrições | RF005–RF010 | UC005, UC008 |
| Encerramento das inscrições | RF011 | UC011 |
| Organização e sorteio | RF012–RF014 | UC012 |
| Geração das partidas | RF015–RF016 | UC012 |
| Registro de resultados | RF017–RF019 | UC017 |
| Classificação individual | RF020–RF022 | UC020 |
| Identificação dos classificados | RF022–RF023 | UC020, UC023 |
| Formação das duplas | RF024–RF025 | UC023 |
| Semifinais | RF026–RF027 | UC025 |
| Final | RF028–RF030 | UC027, UC028 |
| Consulta do campeonato | RF031–RF033 | UC030, UC031 |

## 21. Pontos que dependem de definição

Os seguintes aspectos precisam estar definidos nas regras de negócio ou nas decisões técnicas antes da implementação:

1. Método definitivo de organização dos participantes.
2. Regra exata de rotação das duplas na etapa classificatória.
3. Cálculo detalhado dos pontos individuais.
4. Critérios completos de desempate.
5. Condições para considerar a classificação definitiva.
6. Regra exata de seleção dos classificados.
7. Aplicação da combinação entre primeiro e terceiro, segundo e quarto colocados.
8. Tratamento de desistências, ausências e substituições.
9. Possibilidade de alterar sorteios e partidas já confirmados.
10. Permissões para corrigir resultados.
11. Regras para suspensão ou cancelamento de campeonatos.

Esses pontos não devem ser resolvidos por decisões implícitas durante a programação. Devem ser documentados e aprovados antes de implementar os comportamentos correspondentes.

## 22. Relação com os demais documentos

Este documento complementa:

- `01-visao-do-produto.md`: apresenta o propósito e os objetivos do sistema.
- `02-regras-de-negocio.md`: define as regras que determinam o comportamento dos fluxos.
- `03-requisitos-funcionais.md`: identifica as funcionalidades necessárias.
- `04-requisitos-nao-funcionais.md`: estabelece critérios de qualidade.
- `05-atores-e-casos-de-uso.md`: descreve os atores e suas interações.

Os próximos documentos aprofundarão a estrutura dos dados e a organização técnica necessária para implementar esses processos.

---

**Fim do documento 06 — Fluxos do Sistema.**
