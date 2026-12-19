# 03 — Requisitos Funcionais

**Projeto:** Liga Beach Tennis  
**Arquivo:** `docs/03-requisitos-funcionais.md`  
**Versão:** 1.0  
**Status:** Em elaboração

---

## 1. Introdução

Este documento especifica os requisitos funcionais do sistema Liga Beach Tennis.

Os requisitos funcionais descrevem os serviços, operações e comportamentos que a aplicação deverá oferecer aos seus usuários.

Cada requisito possui um identificador único, uma descrição e critérios de aceitação que permitem verificar se sua implementação está correta.

Este documento complementa:

- `01-visao-do-produto.md`
- `02-regras-de-negocio.md`

As regras específicas da competição devem ser consultadas no documento de regras de negócio. Este documento não deve estabelecer regras esportivas diferentes daquelas já definidas.

## 2. Convenções

### 2.1. Identificação

Os requisitos funcionais utilizam o prefixo `RF`, seguido de um número sequencial.

Exemplos:

- RF001 — Criar campeonato.
- RF002 — Cadastrar jogador.
- RF003 — Registrar resultado.

### 2.2. Prioridades

Cada requisito possui uma prioridade:

| Prioridade | Significado |
|---|---|
| Essencial | Necessário para o funcionamento do sistema. |
| Importante | Funcionalidade relevante para a experiência e operação. |
| Desejável | Pode ser implementada em uma etapa posterior. |

### 2.3. Critérios de aceitação

Cada requisito deverá possuir condições verificáveis que determinem quando sua implementação pode ser considerada concluída.

## 3. Atores do sistema

Os principais atores considerados neste documento são:

**Administrador**

Responsável pela organização e gerenciamento do campeonato. Possui acesso às operações administrativas, incluindo cadastro de participantes, sorteios, gerenciamento de partidas e registro de resultados.

**Participante**

Jogador inscrito no campeonato. É considerado usuário interessado nas informações da competição, como grupos, partidas, classificação e resultados.

A definição detalhada dos atores e suas permissões será apresentada em `05-atores-e-casos-de-uso.md`.

## 4. Requisitos funcionais

### 4.1. Gerenciamento de campeonatos

**RF001 — Criar campeonato**

O sistema deverá permitir que o administrador crie um novo campeonato, informando os dados necessários para sua identificação e organização.

Prioridade: Essencial.

Critérios de aceitação:
- Permitir informar o nome do campeonato.
- Permitir informar a data de realização.
- Permitir configurar as informações necessárias à competição.
- Impedir a criação de um campeonato sem os campos obrigatórios.
- Disponibilizar o campeonato criado para gerenciamento.

**RF002 — Editar campeonato**

O sistema deverá permitir que o administrador altere as informações de um campeonato existente.

Prioridade: Importante.

Critérios de aceitação:
- Permitir visualizar as informações atuais.
- Permitir modificar os campos editáveis.
- Salvar as alterações.
- Preservar os dados já registrados que não sejam afetados pela alteração.

**RF003 — Listar campeonatos**

O sistema deverá apresentar os campeonatos cadastrados.

Prioridade: Essencial.

Critérios de aceitação:
- Apresentar os campeonatos disponíveis.
- Identificar o status de cada campeonato.
- Permitir acessar os detalhes de um campeonato.

**RF004 — Gerenciar o status do campeonato**

O sistema deverá permitir controlar as etapas do ciclo de vida de um campeonato.

Prioridade: Essencial.

Critérios de aceitação:
- Identificar campeonatos em preparação.
- Identificar campeonatos com inscrições abertas.
- Identificar campeonatos em andamento.
- Identificar campeonatos finalizados.
- Impedir operações incompatíveis com o estado atual da competição.

Os estados e suas transições deverão respeitar as regras estabelecidas na documentação do projeto.

### 4.2. Gerenciamento de jogadores

**RF005 — Cadastrar jogador**

O sistema deverá permitir que o administrador cadastre jogadores para participação nos campeonatos.

Prioridade: Essencial.

Critérios de aceitação:
- Permitir informar o nome do jogador.
- Validar os campos obrigatórios.
- Armazenar os dados cadastrados.
- Permitir localizar jogadores já cadastrados.

**RF006 — Editar jogador**

O sistema deverá permitir alterar os dados de um jogador cadastrado.

Prioridade: Importante.

Critérios de aceitação:
- Permitir selecionar um jogador.
- Permitir alterar suas informações.
- Salvar as modificações.

**RF007 — Remover jogador**

O sistema deverá permitir remover jogadores, respeitando as restrições de integridade dos campeonatos existentes.

Prioridade: Importante.

Critérios de aceitação:
- Permitir solicitar a remoção.
- Solicitar confirmação da operação.
- Impedir a exclusão que comprometa registros históricos.
- Preservar informações de campeonatos já realizados.

### 4.3. Inscrições

**RF008 — Inscrever jogador em campeonato**

O sistema deverá permitir associar jogadores cadastrados a um campeonato.

Prioridade: Essencial.

Critérios de aceitação:
- Permitir selecionar jogadores cadastrados.
- Associar o jogador ao campeonato selecionado.
- Registrar a inscrição.
- Impedir inscrições duplicadas no mesmo campeonato.

**RF009 — Visualizar inscritos**

O sistema deverá apresentar a relação de jogadores inscritos em determinado campeonato.

Prioridade: Essencial.

Critérios de aceitação:
- Exibir os nomes dos participantes.
- Exibir a quantidade total de inscritos.
- Permitir identificar a situação das inscrições.

**RF010 — Cancelar inscrição**

O sistema deverá permitir cancelar a inscrição de um participante.

Prioridade: Importante.

Critérios de aceitação:
- Permitir selecionar o participante.
- Solicitar confirmação.
- Atualizar a relação de inscritos.
- Respeitar as restrições de alteração impostas pelo andamento do campeonato.

**RF011 — Encerrar inscrições**

O sistema deverá permitir que o administrador encerre o período de inscrições.

Prioridade: Essencial.

Critérios de aceitação:
- Disponibilizar uma operação de encerramento.
- Impedir novas inscrições após o encerramento.
- Permitir iniciar as etapas seguintes quando as condições necessárias forem atendidas.

### 4.4. Organização e sorteio

**RF012 — Realizar sorteio de participantes**

O sistema deverá disponibilizar uma funcionalidade para realizar automaticamente a distribuição dos participantes.

Prioridade: Essencial.

Critérios de aceitação:
- Utilizar os participantes inscritos e válidos.
- Executar o procedimento de sorteio.
- Apresentar o resultado da distribuição.
- Evitar a inclusão duplicada de participantes.
- Permitir que o administrador visualize o resultado antes de confirmar sua utilização.

**RF013 — Visualizar grupos**

O sistema deverá apresentar a composição dos grupos gerados.

Prioridade: Essencial.

Critérios de aceitação:
- Identificar cada grupo.
- Apresentar os jogadores pertencentes a cada grupo.
- Permitir visualizar a distribuição completa.

**RF014 — Ajustar distribuição dos participantes**

O sistema deverá permitir que o administrador ajuste a distribuição dos participantes quando necessário.

Prioridade: Importante.

Critérios de aceitação:
- Permitir alterar a distribuição dos jogadores.
- Atualizar a composição dos grupos.
- Validar a consistência da distribuição.
- Preservar a integridade das partidas e resultados existentes.

**RF015 — Gerar partidas da etapa classificatória**

O sistema deverá gerar a relação de partidas da etapa classificatória conforme as regras de negócio.

Prioridade: Essencial.

Critérios de aceitação:
- Considerar a composição dos grupos.
- Gerar as partidas necessárias.
- Identificar os jogadores participantes.
- Identificar as duplas de cada partida.
- Garantir que a programação respeite a quantidade de partidas prevista para cada jogador.

**RF016 — Visualizar partidas**

O sistema deverá permitir consultar todas as partidas de um campeonato.

Prioridade: Essencial.

Critérios de aceitação:
- Apresentar a relação de partidas.
- Identificar os participantes de cada partida.
- Identificar a situação da partida.
- Diferenciar partidas pendentes, realizadas e canceladas, quando aplicável.

### 4.5. Gerenciamento de partidas e resultados

**RF017 — Registrar resultado de partida**

O sistema deverá permitir que o administrador registre o resultado de uma partida.

Prioridade: Essencial.

Critérios de aceitação:
- Identificar a partida correspondente.
- Informar a pontuação dos dois lados.
- Validar os valores informados.
- Armazenar o resultado.
- Identificar o vencedor conforme as regras da competição.
- Impedir que participantes não autorizados registrem resultados.

**RF018 — Editar resultado de partida**

O sistema deverá permitir que o administrador corrija resultados registrados anteriormente.

Prioridade: Essencial.

Critérios de aceitação:
- Permitir selecionar uma partida realizada.
- Permitir alterar a pontuação.
- Solicitar confirmação da alteração.
- Atualizar o resultado armazenado.
- Recalcular as informações dependentes do resultado.
- Manter a consistência da classificação e das fases seguintes.

**RF019 — Consultar resultados**

O sistema deverá apresentar os resultados das partidas realizadas.

Prioridade: Essencial.

Critérios de aceitação:
- Exibir a pontuação registrada.
- Identificar os participantes.
- Identificar o vencedor.
- Permitir consultar resultados de diferentes etapas.

### 4.6. Classificação individual

**RF020 — Calcular classificação individual**

O sistema deverá calcular automaticamente a classificação dos jogadores com base nos resultados registrados.

Prioridade: Essencial.

Critérios de aceitação:
- Considerar as partidas válidas.
- Contabilizar as vitórias.
- Contabilizar as derrotas.
- Calcular os pontos feitos.
- Calcular os pontos sofridos.
- Calcular o saldo de pontos.
- Ordenar os jogadores conforme os critérios definidos em `02-regras-de-negocio.md`.

**RF021 — Atualizar classificação automaticamente**

O sistema deverá atualizar a classificação sempre que um resultado for registrado, corrigido ou invalidado.

Prioridade: Essencial.

Critérios de aceitação:
- Reprocessar os dados afetados.
- Refletir os resultados mais recentes.
- Não duplicar pontuações.
- Manter a classificação consistente.

**RF022 — Consultar classificação**

O sistema deverá disponibilizar a classificação individual do campeonato.

Prioridade: Essencial.

Critérios de aceitação:
- Apresentar os jogadores.
- Exibir vitórias e derrotas.
- Exibir pontos feitos e sofridos.
- Exibir saldo de pontos.
- Exibir a posição de cada jogador.

**RF023 — Identificar jogadores classificados**

O sistema deverá identificar automaticamente os jogadores que avançam para a etapa seguinte.

Prioridade: Essencial.

Critérios de aceitação:
- Aplicar os critérios de classificação definidos nas regras de negócio.
- Identificar os jogadores classificados.
- Identificar os jogadores não classificados.
- Apresentar claramente o resultado da classificação.

### 4.7. Formação de duplas

**RF024 — Gerar duplas da fase eliminatória**

O sistema deverá gerar automaticamente as duplas que participarão da fase eliminatória.

Prioridade: Essencial.

Critérios de aceitação:
- Utilizar a classificação individual como referência.
- Aplicar os critérios de formação de duplas definidos em `02-regras-de-negocio.md`.
- Formar duplas com dois jogadores distintos.
- Apresentar as duplas geradas.
- Permitir que o administrador confira a formação antes de confirmar sua utilização.

**RF025 — Visualizar duplas**

O sistema deverá apresentar as duplas formadas para a etapa eliminatória.

Prioridade: Essencial.

Critérios de aceitação:
- Identificar cada dupla.
- Apresentar os nomes dos dois jogadores.
- Identificar a fase da competição à qual pertencem.

### 4.8. Fase eliminatória

**RF026 — Gerar semifinais**

O sistema deverá gerar automaticamente os confrontos das semifinais a partir das duplas classificadas.

Prioridade: Essencial.

Critérios de aceitação:
- Considerar as quatro duplas classificadas.
- Gerar dois confrontos.
- Identificar os participantes de cada confronto.
- Garantir que cada dupla participe de apenas uma semifinal.

**RF027 — Registrar resultados das semifinais**

O sistema deverá permitir registrar os resultados dos confrontos semifinalistas.

Prioridade: Essencial.

Critérios de aceitação:
- Identificar cada confronto.
- Registrar a pontuação.
- Identificar a dupla vencedora.
- Atualizar o estado da competição.

**RF028 — Gerar final**

O sistema deverá gerar automaticamente a final com as duplas vencedoras das semifinais.

Prioridade: Essencial.

Critérios de aceitação:
- Identificar os vencedores das duas semifinais.
- Criar o confronto final.
- Impedir a geração da final enquanto os resultados necessários não estiverem registrados.

**RF029 — Registrar resultado da final**

O sistema deverá permitir registrar o resultado da partida final.

Prioridade: Essencial.

Critérios de aceitação:
- Registrar a pontuação das duas duplas.
- Identificar a dupla vencedora.
- Atualizar o estado do campeonato para finalizado após a confirmação do resultado válido.

**RF030 — Identificar campeão**

O sistema deverá identificar e apresentar o campeão do campeonato.

Prioridade: Essencial.

Critérios de aceitação:
- Utilizar o resultado oficial da final.
- Identificar os jogadores integrantes da dupla campeã.
- Apresentar o resultado final.
- Disponibilizar a informação na página do campeonato.

### 4.9. Consulta e acompanhamento

**RF031 — Visualizar detalhes do campeonato**

O sistema deverá disponibilizar uma página com as informações gerais do campeonato.

Prioridade: Importante.

Critérios de aceitação:
- Apresentar o nome e a data.
- Apresentar os participantes.
- Apresentar os grupos.
- Apresentar as partidas.
- Apresentar a classificação.
- Apresentar as fases eliminatórias conforme o andamento da competição.

**RF032 — Acompanhar andamento do campeonato**

O sistema deverá permitir acompanhar o progresso da competição.

Prioridade: Importante.

Critérios de aceitação:
- Identificar a etapa atual.
- Apresentar partidas pendentes.
- Apresentar partidas concluídas.
- Apresentar os próximos confrontos, quando disponíveis.
- Apresentar o resultado final quando o campeonato estiver encerrado.

**RF033 — Consultar histórico de campeonatos**

O sistema deverá permitir consultar campeonatos finalizados anteriormente.

Prioridade: Desejável.

Critérios de aceitação:
- Listar campeonatos anteriores.
- Permitir consultar seus resultados.
- Apresentar os campeões.
- Preservar os registros históricos.

---

### 4.10. Área do atleta

**RF034 — Criar conta e inscrever-se em campeonato**

O atleta deverá poder criar uma conta própria e inscrever-se em campeonatos que estejam com as inscrições abertas.

Critérios de aceitação:
- Criar conta com nome, e-mail único e senha protegida por hash.
- Permitir autenticação por e-mail e senha.
- Permitir inscrição somente em campeonatos com inscrições abertas.
- Impedir inscrição duplicada do mesmo atleta no mesmo campeonato.

**RF035 — Acompanhar partidas e resultados próprios**

O atleta deverá consultar, em sua área pessoal, os campeonatos em que está inscrito, suas partidas e os placares registrados.

Critérios de aceitação:
- Listar as inscrições do atleta.
- Apresentar as partidas associadas a cada inscrição.
- Apresentar placares quando registrados e indicar partidas ainda pendentes.
- Permitir navegar para os detalhes e classificação pública do campeonato.

## 5. Resumo dos requisitos

| Categoria | Requisitos | Quantidade |
|---|---|---:|
| Campeonatos | RF001–RF004 | 4 |
| Jogadores | RF005–RF007 | 3 |
| Inscrições | RF008–RF011 | 4 |
| Sorteio e organização | RF012–RF016 | 5 |
| Partidas e resultados | RF017–RF019 | 3 |
| Classificação | RF020–RF023 | 4 |
| Duplas | RF024–RF025 | 2 |
| Eliminatórias | RF026–RF030 | 5 |
| Consulta e acompanhamento | RF031–RF033 | 3 |
| Área do atleta | RF034–RF035 | 2 |
| **Total** | **RF001–RF035** | **35** |

## 6. Regras de implementação

A implementação dos requisitos deverá respeitar as seguintes diretrizes:

1. Os requisitos funcionais deverão ser implementados de maneira modular.
2. As regras de negócio deverão ficar separadas da interface.
3. Os cálculos de classificação deverão ser realizados automaticamente.
4. Os resultados registrados deverão ser a fonte de verdade para os cálculos da competição.
5. Alterações em resultados deverão refletir em todas as informações dependentes.
6. Operações administrativas deverão respeitar as permissões definidas para cada ator.
7. Os dados históricos deverão ser preservados.
8. Cada requisito deverá possuir testes correspondentes.
9. Funcionalidades não especificadas neste documento não deverão ser presumidas como obrigatórias.
10. Alterações nos requisitos deverão ser documentadas e identificadas.

## 7. Dependências com outros documentos

| Documento | Relação |
|---|---|
| 01 — Visão do produto | Define os objetivos e o escopo geral. |
| 02 — Regras de negócio | Define as regras que orientam os requisitos. |
| 04 — Requisitos não funcionais | Define as características de qualidade do sistema. |
| 05 — Atores e casos de uso | Detalha os atores e suas interações. |
| 06 — Fluxos do sistema | Descreve a sequência das operações. |
| 07 — Modelagem de dados | Define como os dados serão estruturados. |
| 08 — Arquitetura | Define a organização técnica da aplicação. |
| 09 — Protótipos | Representa visualmente as funcionalidades. |
| 10 — Plano de testes | Define como validar os requisitos. |
| 11 — Decisões técnicas | Registra as escolhas tecnológicas. |

---

**Fim do documento 03 — Requisitos Funcionais.**
