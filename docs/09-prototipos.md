# 09 — Protótipos

**Projeto:** Liga Beach Tennis  
**Arquivo:** `docs/09-prototipos.md`  
**Versão:** 1.0  
**Status:** Em revisão

---

## 1. Objetivo

Este documento apresenta a proposta de interface do sistema Liga Beach Tennis.

Seu objetivo é definir as principais telas, a organização dos elementos visuais, os caminhos de navegação e as interações disponíveis para administradores e participantes.

Os protótipos apresentados são wireframes conceituais. Eles representam a estrutura e a disposição dos componentes, sem estabelecer uma identidade visual definitiva.

A interface deverá priorizar:

- Facilidade de utilização.
- Clareza das informações.
- Navegação intuitiva.
- Boa visualização de partidas e classificações.
- Compatibilidade com dispositivos móveis.
- Separação entre funcionalidades administrativas e consulta pública.

## 2. Diretrizes gerais da interface

### 2.1 Simplicidade

A interface deverá apresentar somente as informações necessárias para cada contexto.

As operações mais frequentes devem ser facilmente identificáveis, evitando excesso de menus e elementos visuais.

### 2.2 Consistência

Elementos semelhantes deverão manter o mesmo padrão visual e de interação em todas as telas.

Exemplos:

- Botões de confirmação.
- Botões de cancelamento.
- Campos de formulário.
- Indicadores de situação.
- Tabelas.
- Mensagens de erro e sucesso.

### 2.3 Responsividade

O sistema deverá funcionar em computadores, tablets e smartphones.

A interface deverá adaptar sua organização conforme a largura disponível.

Em dispositivos móveis, tabelas extensas poderão ser apresentadas como listas ou cartões, desde que as informações essenciais permaneçam acessíveis.

### 2.4 Hierarquia das informações

As informações mais importantes deverão receber maior destaque.

No contexto do campeonato, devem ter destaque:

- Nome e situação do campeonato.
- Partidas e resultados.
- Classificação individual.
- Duplas eliminatórias.
- Semifinais e final.
- Campeão.

### 2.5 Feedback das operações

Toda operação importante deverá apresentar um retorno ao usuário.

Exemplos:

- Campeonato criado com sucesso.
- Inscrição registrada.
- Resultado salvo.
- Classificação atualizada.
- Dados inválidos.
- Operação não permitida.

Operações que possam alterar significativamente a estrutura do campeonato deverão solicitar confirmação.

## 3. Tipos de usuários e interfaces

O sistema deverá apresentar interfaces adequadas aos diferentes tipos de acesso.

### 3.1 Administrador

Possui acesso às funcionalidades de gerenciamento.

Poderá:

- Criar e editar campeonatos.
- Cadastrar jogadores.
- Gerenciar inscrições.
- Organizar participantes.
- Gerar partidas.
- Registrar resultados.
- Consultar e atualizar classificações.
- Formar duplas eliminatórias.
- Gerenciar semifinais e final.

### 3.2 Participante ou visitante

Possui acesso às informações disponibilizadas publicamente.

Poderá:

- Consultar campeonatos.
- Visualizar participantes.
- Acompanhar partidas.
- Consultar resultados.
- Visualizar a classificação.
- Consultar as duplas eliminatórias.
- Acompanhar semifinais e final.
- Consultar o campeão.

Não será exigida uma conta individual de participante na proposta inicial.

## 4. Mapa de navegação

O sistema deverá organizar a navegação em duas áreas principais:

1. Área pública.
2. Área administrativa.

### 4.1 Diagrama de navegação

```mermaid
flowchart TD
    A[Página inicial] --> B[Lista de campeonatos]
    B --> C[Detalhes do campeonato]

    C --> D[Participantes]
    C --> E[Partidas]
    C --> F[Classificação]
    C --> G[Eliminatórias]
    C --> H[Campeão]

    A --> I[Acesso administrativo]
    I --> J[Painel administrativo]

    J --> K[Gerenciar campeonatos]
    J --> L[Gerenciar jogadores]
    J --> M[Gerenciar inscrições]

    K --> N[Criar ou editar campeonato]
    K --> O[Gerenciar etapas]

    O --> P[Organização]
    O --> Q[Partidas classificatórias]
    O --> R[Resultados]
    O --> S[Classificação]
    O --> T[Duplas eliminatórias]
    O --> U[Semifinais e final]
```

O acesso administrativo deverá possuir mecanismo de autenticação e autorização, conforme definido na arquitetura e nas decisões técnicas.

## 5. Estrutura visual geral

### 5.1 Cabeçalho

O cabeçalho deverá conter:

- Nome ou logotipo do sistema.
- Acesso à página inicial.
- Acesso à lista de campeonatos.
- Acesso administrativo, quando aplicável.

Em dispositivos móveis, os elementos poderão ser reorganizados em um menu compacto.

### 5.2 Navegação do campeonato

Ao acessar um campeonato, o usuário deverá encontrar uma navegação interna que facilite a consulta de suas informações.

Seções previstas:

- Visão geral.
- Participantes.
- Partidas.
- Classificação.
- Eliminatórias.

A seção do campeão poderá aparecer em destaque quando a competição estiver finalizada.

### 5.3 Rodapé

O rodapé poderá apresentar:

- Nome do sistema.
- Informações institucionais.
- Versão da aplicação, caso pertinente.

Não deverá competir visualmente com as informações principais.

## 6. Tela 01 — Página inicial

**Objetivo:** apresentar o sistema e permitir o acesso aos campeonatos disponíveis.

### Elementos

- Identificação do sistema.
- Breve apresentação.
- Lista de campeonatos.
- Indicadores de situação.
- Acesso administrativo.

### Wireframe conceitual

```text
+--------------------------------------------------+
| LIGA BEACH TENNIS              Campeonatos  Admin |
+--------------------------------------------------+
|                                                  |
|              LIGA BEACH TENNIS                   |
|       Acompanhe os campeonatos e resultados      |
|                                                  |
+--------------------------------------------------+
| CAMPEONATOS                                      |
|                                                  |
| +----------------------------------------------+ |
| | Campeonato de Beach Tennis                   | |
| | Data: --/--/----                             | |
| | Situação: Em andamento                       | |
| |                         [Acompanhar]         | |
| +----------------------------------------------+ |
|                                                  |
| +----------------------------------------------+ |
| | Outro campeonato                             | |
| | Data: --/--/----                             | |
| | Situação: Finalizado                         | |
| |                         [Ver resultados]     | |
| +----------------------------------------------+ |
|                                                  |
+--------------------------------------------------+
|                    Rodapé                        |
+--------------------------------------------------+
```

### Comportamentos

- Ao selecionar um campeonato, abrir sua página de detalhes.
- Apresentar os campeonatos conforme sua disponibilidade.
- Diferenciar visualmente campeonatos em preparação, em andamento e finalizados.
- Caso não existam campeonatos cadastrados, apresentar uma mensagem informativa.

## 7. Tela 02 — Lista de campeonatos

**Objetivo:** permitir a consulta dos campeonatos cadastrados.

### Elementos

- Título da página.
- Lista de campeonatos.
- Nome.
- Data.
- Local, quando disponível.
- Situação.
- Ação para visualizar detalhes.

### Comportamentos

- Permitir acessar qualquer campeonato disponível para consulta.
- Identificar claramente campeonatos finalizados.
- Apresentar uma mensagem quando a lista estiver vazia.

## 8. Tela 03 — Detalhes do campeonato

**Objetivo:** apresentar as informações gerais e permitir navegar pelas etapas da competição.

### Elementos

- Nome do campeonato.
- Descrição.
- Data e local.
- Situação atual.
- Quantidade de participantes, quando disponível.
- Navegação interna.
- Informações resumidas da etapa atual.

### Wireframe conceitual

```text
+--------------------------------------------------+
| LIGA BEACH TENNIS                                |
+--------------------------------------------------+
|                                                  |
| CAMPEONATO DE BEACH TENNIS                       |
|                                                  |
| Data: --/--/----                                 |
| Local: Local do evento                           |
| Situação: Em andamento                           |
|                                                  |
+--------------------------------------------------+
| VISÃO GERAL | PARTICIPANTES | PARTIDAS           |
| CLASSIFICAÇÃO | ELIMINATÓRIAS                    |
+--------------------------------------------------+
|                                                  |
| ETAPA ATUAL                                      |
|                                                  |
| Etapa classificatória                            |
|                                                  |
| Partidas realizadas: --                          |
| Partidas pendentes: --                           |
|                                                  |
| [Consultar partidas]                             |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Apresentar a etapa atual.
- Permitir acessar as demais seções.
- Ocultar ou identificar informações ainda não disponíveis.
- Apresentar o campeão em destaque quando o campeonato estiver finalizado.

## 9. Tela 04 — Participantes

**Objetivo:** apresentar os jogadores inscritos no campeonato.

### Elementos

- Nome do campeonato.
- Quantidade de participantes.
- Lista de jogadores.
- Situação da inscrição, quando pertinente.

### Wireframe conceitual

```text
+--------------------------------------------------+
| CAMPEONATO > PARTICIPANTES                       |
+--------------------------------------------------+
| Participantes                                    |
|                                                  |
| Total de inscritos: --                           |
|                                                  |
| 01. Jogador A                                    |
| 02. Jogador B                                    |
| 03. Jogador C                                    |
| 04. Jogador D                                    |
| 05. Jogador E                                    |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Exibir os participantes inscritos.
- Atualizar a lista conforme as alterações permitidas.
- Não expor informações pessoais desnecessárias, como telefone ou contato.

## 10. Tela 05 — Partidas classificatórias

**Objetivo:** apresentar as partidas da etapa classificatória.

### Elementos

- Identificação da etapa.
- Número da partida.
- Participantes de cada lado.
- Resultado, quando registrado.
- Situação da partida.

### Wireframe conceitual

```text
+--------------------------------------------------+
| CAMPEONATO > PARTIDAS                            |
+--------------------------------------------------+
| ETAPA CLASSIFICATÓRIA                            |
|                                                  |
| PARTIDA 01                                       |
|                                                  |
| Lado A                 Lado B                    |
| Jogador A              Jogador C                 |
| Jogador B              Jogador D                 |
|                                                  |
| Resultado: 6 x 4                                 |
| Situação: Finalizada                             |
|                                                  |
+--------------------------------------------------+
| PARTIDA 02                                       |
|                                                  |
| Lado A                 Lado B                    |
| Jogador A              Jogador D                 |
| Jogador C              Jogador B                 |
|                                                  |
| Resultado: Pendente                              |
| Situação: Aguardando resultado                   |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Exibir os jogadores de cada lado.
- Exibir os resultados registrados.
- Diferenciar partidas pendentes e concluídas.
- Permitir consulta das partidas sem exigir acesso administrativo.

A composição apresentada deve refletir exatamente os participantes registrados na partida, preservando a rotação das duplas.

## 11. Tela 06 — Classificação individual

**Objetivo:** apresentar a posição dos participantes na etapa classificatória.

Essa é uma das telas mais importantes do sistema.

A classificação deverá destacar os critérios utilizados para ordenar os jogadores.

### Elementos

- Posição.
- Nome do jogador.
- Número de vitórias.
- Saldo de pontos.
- Indicador de classificação, quando aplicável.

### Wireframe conceitual

```text
+--------------------------------------------------+
| CAMPEONATO > CLASSIFICAÇÃO                       |
+--------------------------------------------------+
| CLASSIFICAÇÃO INDIVIDUAL                         |
|                                                  |
| POS | JOGADOR       | VITÓRIAS | SALDO           |
|--------------------------------------------------|
|  1  | Jogador A     |    3     |  +12            |
|  2  | Jogador B     |    2     |   +8            |
|  3  | Jogador C     |    2     |   +4            |
|  4  | Jogador D     |    1     |   -2            |
|--------------------------------------------------|
|                                                  |
| Critérios: vitórias e saldo de pontos            |
|                                                  |
| Situação: Classificação parcial ou definitiva    |
+--------------------------------------------------+
```

### Comportamentos

- Ordenar os jogadores conforme as regras de negócio.
- Exibir vitórias e saldo de pontos.
- Identificar se a classificação é parcial ou definitiva.
- Atualizar os dados quando novos resultados forem registrados.
- Destacar os classificados somente quando a definição estiver concluída.

Os valores apresentados no wireframe são fictícios e servem apenas para demonstrar a organização visual.

## 12. Tela 07 — Eliminatórias

**Objetivo:** apresentar a composição das duplas e os confrontos da etapa eliminatória.

### Elementos

- Duplas classificadas.
- Integrantes de cada dupla.
- Semifinais.
- Resultados.
- Final.
- Campeão, quando definido.

### Wireframe conceitual

```text
+--------------------------------------------------+
| CAMPEONATO > ELIMINATÓRIAS                       |
+--------------------------------------------------+
| DUPLAS CLASSIFICADAS                             |
|                                                  |
| DUPLA 01                 DUPLA 02                |
| Jogador A               Jogador B                |
| Jogador C               Jogador D                |
|                                                  |
| DUPLA 03                 DUPLA 04                |
| Jogador E               Jogador F                |
| Jogador G               Jogador H                |
|                                                  |
+--------------------------------------------------+
| SEMIFINAIS                                       |
|                                                  |
| SEMIFINAL 01                                     |
| Dupla 01       x       Dupla 02                  |
| Resultado: --                                 |
|                                                  |
| SEMIFINAL 02                                     |
| Dupla 03       x       Dupla 04                  |
| Resultado: --                                 |
|                                                  |
+--------------------------------------------------+
| FINAL                                            |
|                                                  |
| Vencedor SF01    x    Vencedor SF02              |
| Resultado: --                                 |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Apresentar a composição das duplas.
- Mostrar os confrontos das semifinais.
- Identificar os vencedores.
- Apresentar a final após a definição dos finalistas.
- Exibir o campeão após o registro do resultado final.

## 13. Tela 08 — Resultado e campeão

**Objetivo:** apresentar o encerramento do campeonato.

### Elementos

- Nome do campeonato.
- Identificação da dupla campeã.
- Integrantes.
- Resultado da final.
- Histórico dos confrontos eliminatórios.

### Wireframe conceitual

```text
+--------------------------------------------------+
| CAMPEONATO FINALIZADO                            |
+--------------------------------------------------+
|                                                  |
|                  CAMPEÕES                        |
|                                                  |
|                  DUPLA 01                        |
|                                                  |
|                Jogador A                         |
|                Jogador B                         |
|                                                  |
|               FINAL: 6 x 3                       |
|                                                  |
+--------------------------------------------------+
|                  RESULTADOS                      |
|                                                  |
| Semifinal 01: Dupla 01 venceu                    |
| Semifinal 02: Dupla 03 venceu                    |
| Final: Dupla 01 venceu                           |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Destacar a dupla campeã.
- Apresentar os integrantes.
- Exibir o resultado da final.
- Manter as informações disponíveis para consulta histórica.

## 14. Tela 09 — Acesso administrativo

**Objetivo:** permitir que o administrador acesse as funcionalidades de gerenciamento.

### Elementos

- Formulário de autenticação.
- Campo de identificação.
- Campo de senha.
- Botão de acesso.
- Mensagens de validação.

### Wireframe conceitual

```text
+--------------------------------------------------+
| LIGA BEACH TENNIS                                |
+--------------------------------------------------+
|                                                  |
|             ACESSO ADMINISTRATIVO                |
|                                                  |
| Identificação:                                   |
| +----------------------------------------------+ |
| |                                              | |
| +----------------------------------------------+ |
|                                                  |
| Senha:                                           |
| +----------------------------------------------+ |
| |                                              | |
| +----------------------------------------------+ |
|                                                  |
|              [ ENTRAR ]                          |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Validar as credenciais.
- Informar erros de autenticação.
- Permitir acesso somente a administradores autorizados.
- Não revelar se a identificação ou a senha está incorreta de maneira que facilite ataques.

O mecanismo de autenticação será definido nas decisões técnicas.

## 15. Tela 10 — Painel administrativo

**Objetivo:** apresentar uma visão geral do gerenciamento do sistema.

### Elementos

- Identificação do administrador.
- Lista de campeonatos.
- Ação para criar campeonato.
- Atalhos para gerenciamento.
- Indicadores resumidos.

### Wireframe conceitual

```text
+--------------------------------------------------+
| LIGA BEACH TENNIS              ADMINISTRAÇÃO     |
+--------------------------------------------------+
|                                                  |
| PAINEL ADMINISTRATIVO                            |
|                                                  |
| [ Criar campeonato ]                             |
|                                                  |
+--------------------------------------------------+
| CAMPEONATOS                                      |
|                                                  |
| Campeonato A                                     |
| Situação: Inscrições abertas                     |
| [Gerenciar]                                      |
|                                                  |
| Campeonato B                                     |
| Situação: Em andamento                           |
| [Gerenciar]                                      |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Listar campeonatos.
- Permitir criar um novo campeonato.
- Acessar o gerenciamento de cada competição.
- Apresentar a situação atual de cada campeonato.

## 16. Tela 11 — Gerenciamento do campeonato

**Objetivo:** centralizar as operações administrativas de uma competição.

### Elementos

- Informações gerais.
- Situação do campeonato.
- Gerenciamento de inscrições.
- Organização.
- Partidas.
- Resultados.
- Classificação.
- Eliminatórias.

### Wireframe conceitual

```text
+--------------------------------------------------+
| ADMINISTRAÇÃO > CAMPEONATO                       |
+--------------------------------------------------+
| Campeonato de Beach Tennis                       |
| Situação: Em andamento                           |
|                                                  |
+--------------------------------------------------+
| GERENCIAMENTO                                    |
|                                                  |
| [ Informações gerais ]                           |
| [ Participantes e inscrições ]                   |
| [ Organização e sorteio ]                        |
| [ Partidas classificatórias ]                    |
| [ Resultados ]                                   |
| [ Classificação ]                                |
| [ Duplas eliminatórias ]                         |
| [ Semifinais e final ]                           |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Permitir navegar entre as áreas administrativas.
- Exibir somente operações disponíveis para a etapa atual.
- Impedir operações incompatíveis com o estado do campeonato.
- Apresentar mensagens explicativas quando uma operação não estiver disponível.

## 17. Tela 12 — Cadastro e edição de campeonato

**Objetivo:** permitir criar ou editar as informações de um campeonato.

### Campos conceituais

- Nome.
- Descrição.
- Data.
- Local.
- Outras informações necessárias definidas nos requisitos.

### Wireframe conceitual

```text
+--------------------------------------------------+
| ADMINISTRAÇÃO > NOVO CAMPEONATO                  |
+--------------------------------------------------+
| Nome:                                            |
| +----------------------------------------------+ |
| |                                              | |
| +----------------------------------------------+ |
|                                                  |
| Descrição:                                       |
| +----------------------------------------------+ |
| |                                              | |
| |                                              | |
| +----------------------------------------------+ |
|                                                  |
| Data:                                            |
| +----------------------------------------------+ |
| |                                              | |
| +----------------------------------------------+ |
|                                                  |
| Local:                                           |
| +----------------------------------------------+ |
| |                                              | |
| +----------------------------------------------+ |
|                                                  |
| [Cancelar]                     [Salvar]          |
+--------------------------------------------------+
```

### Comportamentos

- Validar os campos obrigatórios.
- Informar erros de preenchimento.
- Permitir cancelar a operação.
- Solicitar confirmação antes de salvar quando necessário.

## 18. Tela 13 — Gerenciamento de participantes e inscrições

**Objetivo:** permitir cadastrar jogadores e controlar suas inscrições.

### Elementos

- Lista de participantes inscritos.
- Campo de pesquisa, caso necessário.
- Formulário para cadastrar jogador.
- Ação para inscrever jogador.
- Ação para editar cadastro.
- Ação para cancelar inscrição, quando permitido.

### Wireframe conceitual

```text
+--------------------------------------------------+
| ADMINISTRAÇÃO > PARTICIPANTES                    |
+--------------------------------------------------+
| [ Cadastrar jogador ]                            |
|                                                  |
| PARTICIPANTES                                    |
|                                                  |
| Jogador A                   [Editar] [Cancelar]  |
| Jogador B                   [Editar] [Cancelar]  |
| Jogador C                   [Editar] [Cancelar]  |
| Jogador D                   [Editar] [Cancelar]  |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Permitir cadastrar novos jogadores.
- Permitir utilizar um jogador já cadastrado.
- Validar duplicidades.
- Controlar o estado das inscrições.
- Impedir novas inscrições após o encerramento.

## 19. Tela 14 — Organização e sorteio

**Objetivo:** permitir gerar e conferir a organização dos participantes.

### Elementos

- Lista de participantes.
- Quantidade de inscritos.
- Ação para gerar organização.
- Visualização da distribuição.
- Ação para confirmar.
- Ação para cancelar ou refazer, quando permitido.

### Wireframe conceitual

```text
+--------------------------------------------------+
| ADMINISTRAÇÃO > ORGANIZAÇÃO                      |
+--------------------------------------------------+
| Participantes inscritos: --                     |
|                                                  |
| [ Gerar organização ]                            |
|                                                  |
+--------------------------------------------------+
| RESULTADO DA ORGANIZAÇÃO                         |
|                                                  |
| Distribuição gerada pelo sistema                 |
|                                                  |
| [Visualizar distribuição]                        |
|                                                  |
| [Gerar novamente]             [Confirmar]         |
+--------------------------------------------------+
```

### Comportamentos

- Gerar a organização conforme as regras do campeonato.
- Apresentar o resultado antes da confirmação.
- Impedir confirmação caso existam inconsistências.
- Evitar gerar partidas duplicadas.

A representação concreta da distribuição dependerá do formato de organização definido nas regras de negócio.

## 20. Tela 15 — Gerenciamento de partidas e resultados

**Objetivo:** permitir acompanhar partidas e registrar resultados.

### Elementos

- Lista de partidas.
- Participantes de cada lado.
- Situação.
- Campos de pontuação.
- Ação para salvar resultado.
- Ação para corrigir resultado, quando autorizada.

### Wireframe conceitual

```text
+--------------------------------------------------+
| ADMINISTRAÇÃO > PARTIDAS                         |
+--------------------------------------------------+
| PARTIDA 01                                       |
|                                                  |
| Lado A                  Lado B                   |
| Jogador A               Jogador C                |
| Jogador B               Jogador D                |
|                                                  |
| Pontos lado A: [  6  ]                           |
| Pontos lado B: [  4  ]                           |
|                                                  |
|                  [Salvar resultado]              |
|                                                  |
+--------------------------------------------------+
```

### Comportamentos

- Apresentar os participantes corretos.
- Validar a pontuação.
- Permitir salvar o resultado.
- Permitir corrigir resultados conforme as permissões.
- Solicitar confirmação para alterações relevantes.
- Atualizar as informações dependentes após a operação.

## 21. Estados visuais das operações

A interface deverá apresentar estados distintos para as principais operações.

| Estado | Representação |
|---|---|
| Carregando | Indicador de processamento. |
| Sucesso | Mensagem de confirmação. |
| Erro | Mensagem explicando o problema. |
| Vazio | Mensagem informando ausência de dados. |
| Pendente | Indicação de que a operação ainda não foi concluída. |
| Bloqueado | Indicação de que a operação não está disponível. |
| Parcial | Indicação de informações ainda incompletas. |
| Concluído | Indicação de que a operação foi finalizada. |

As mensagens deverão utilizar linguagem simples e orientar o usuário sobre o que fazer.

## 22. Responsividade

A interface deverá adaptar-se a diferentes dimensões de tela.

### 22.1 Computadores

- Utilizar melhor o espaço horizontal.
- Apresentar tabelas completas.
- Permitir menus laterais ou superiores.
- Organizar informações em colunas quando adequado.

### 22.2 Tablets

- Reduzir a quantidade de colunas quando necessário.
- Adaptar menus e formulários.
- Preservar a legibilidade.

### 22.3 Smartphones

- Priorizar uma única coluna.
- Apresentar navegação compacta.
- Utilizar cartões para informações extensas.
- Evitar tabelas que exijam rolagem horizontal desnecessária.
- Manter botões e campos adequados para interação por toque.

## 23. Acessibilidade

A interface deverá considerar boas práticas de acessibilidade.

Requisitos:

- Contraste adequado entre texto e fundo.
- Identificação clara dos campos.
- Navegação por teclado.
- Textos alternativos para imagens relevantes.
- Não utilizar somente cores para comunicar situações.
- Mensagens de erro compreensíveis.
- Hierarquia correta de títulos.
- Componentes com nomes acessíveis.

As diretrizes de acessibilidade estão relacionadas aos requisitos não funcionais definidos em `04-requisitos-nao-funcionais.md`.

## 24. Relação entre telas e requisitos

| Tela | Requisitos funcionais relacionados |
|---|---|
| Página inicial | RF032, RF033 |
| Lista de campeonatos | RF003, RF032, RF033 |
| Detalhes do campeonato | RF031 |
| Participantes | RF007, RF009 |
| Partidas classificatórias | RF016 |
| Classificação individual | RF020, RF021, RF022 |
| Eliminatórias | RF024, RF025, RF026, RF027 |
| Resultado e campeão | RF028, RF029, RF030 |
| Acesso administrativo | Controle de acesso relacionado aos RNFs |
| Painel administrativo | RF003, RF004 |
| Cadastro de campeonato | RF001, RF002 |
| Participantes e inscrições | RF005–RF010 |
| Organização e sorteio | RF012–RF015 |
| Partidas e resultados | RF016–RF019 |

## 25. Decisões visuais pendentes

Os seguintes aspectos serão definidos durante a etapa de implementação visual:

1. Nome definitivo apresentado na interface e identidade visual.
2. Logotipo.
3. Paleta de cores.
4. Tipografia.
5. Estilo de botões e campos.
6. Estilo de cartões e tabelas.
7. Ícones.
8. Animações e transições.
9. Organização definitiva dos menus.
10. Breakpoints de responsividade.

Essas decisões não devem comprometer a clareza e a simplicidade da interface.

## 26. Relação com os demais documentos

Este documento utiliza como referência:

- `01-visao-do-produto.md`: propósito e público do sistema.
- `02-regras-de-negocio.md`: regras que determinam o comportamento das telas.
- `03-requisitos-funcionais.md`: funcionalidades disponíveis.
- `04-requisitos-nao-funcionais.md`: requisitos de qualidade e acessibilidade.
- `05-atores-e-casos-de-uso.md`: atores e permissões.
- `06-fluxos-do-sistema.md`: processos e sequência das operações.
- `07-modelagem-de-dados.md`: informações apresentadas e armazenadas.
- `08-arquitetura.md`: organização técnica da aplicação.

Os protótipos servirão de referência para o desenvolvimento do frontend.

---

**Fim do documento 09 — Protótipos.**
