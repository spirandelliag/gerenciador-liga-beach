# 05 — Atores e Casos de Uso

**Projeto:** Liga Beach Tennis  
**Arquivo:** `docs/05-atores-e-casos-de-uso.md`  
**Versão:** 1.0  
**Status:** Em elaboração

---

## 1. Introdução

Este documento identifica os atores que interagem com o sistema Liga Beach Tennis e descreve os casos de uso associados a cada um deles.

O objetivo é representar as interações entre os usuários e a aplicação, identificando suas responsabilidades, permissões e operações disponíveis.

Os casos de uso são derivados dos requisitos funcionais definidos em `03-requisitos-funcionais.md`.

## 2. Atores do sistema

Um ator representa uma entidade externa que interage com o sistema para realizar alguma operação ou obter informações.

Foram identificados dois atores principais.

### 2.1. Administrador

**Descrição:** Pessoa responsável pela organização e administração dos campeonatos.

O administrador possui acesso às funcionalidades administrativas da aplicação e é responsável por controlar o andamento das competições.

**Responsabilidades:**
- Criar e configurar campeonatos.
- Cadastrar e gerenciar jogadores.
- Gerenciar inscrições.
- Encerrar inscrições.
- Realizar sorteios.
- Organizar partidas.
- Registrar e corrigir resultados.
- Acompanhar classificações.
- Gerar duplas eliminatórias.
- Gerenciar semifinais e finais.
- Consultar o histórico dos campeonatos.

**Permissões:**

O administrador possui autorização para executar operações administrativas, respeitando as restrições de cada etapa do campeonato.

### 2.2. Participante

**Descrição:** Jogador inscrito em um campeonato.

O participante representa o usuário interessado em acompanhar sua participação e consultar as informações da competição.

**Responsabilidades:**
- Consultar informações do campeonato.
- Visualizar participantes inscritos.
- Consultar grupos.
- Visualizar partidas.
- Consultar resultados.
- Acompanhar a classificação.
- Visualizar as duplas eliminatórias.
- Acompanhar semifinais e finais.
- Consultar o campeão.

**Permissões:**

Na versão inicial, o participante possui acesso de consulta às informações disponibilizadas pelo sistema.

Não é necessário que cada participante possua uma conta individual para que essas informações sejam consultadas.

A implementação de autenticação individual poderá ser considerada futuramente.

## 3. Limites de atuação dos atores

| Funcionalidade | Administrador | Participante |
|---|:---:|:---:|
| Criar campeonato | Sim | Não |
| Editar campeonato | Sim | Não |
| Cadastrar jogadores | Sim | Não |
| Editar jogadores | Sim | Não |
| Inscrever jogadores | Sim | Não |
| Cancelar inscrições | Sim | Não |
| Encerrar inscrições | Sim | Não |
| Realizar sorteio | Sim | Não |
| Ajustar grupos | Sim | Não |
| Visualizar grupos | Sim | Sim |
| Visualizar partidas | Sim | Sim |
| Registrar resultados | Sim | Não |
| Editar resultados | Sim | Não |
| Consultar classificação | Sim | Sim |
| Formar duplas eliminatórias | Sim | Não |
| Visualizar duplas | Sim | Sim |
| Gerar semifinais | Sim | Não |
| Gerar final | Sim | Não |
| Consultar campeão | Sim | Sim |
| Consultar histórico | Sim | Sim |

A tabela representa as permissões previstas para o escopo inicial do sistema.

## 4. Diagrama UML de casos de uso

O diagrama abaixo representa as principais interações entre os atores e o sistema.

```mermaid
flowchart LR
    A[Administrador]
    P[Participante]

    subgraph S["Sistema Liga Beach Tennis"]
        UC1((Gerenciar campeonatos))
        UC2((Gerenciar jogadores))
        UC3((Gerenciar inscrições))
        UC4((Realizar sorteio))
        UC5((Gerenciar partidas))
        UC6((Registrar resultados))
        UC7((Gerenciar classificação))
        UC8((Formar duplas))
        UC9((Gerenciar eliminatórias))
        UC10((Consultar campeonato))
        UC11((Consultar partidas))
        UC12((Consultar resultados))
        UC13((Consultar classificação))
        UC14((Consultar campeão))
        UC15((Consultar histórico))
    end

    A --- UC1
    A --- UC2
    A --- UC3
    A --- UC4
    A --- UC5
    A --- UC6
    A --- UC7
    A --- UC8
    A --- UC9
    A --- UC10
    A --- UC11
    A --- UC12
    A --- UC13
    A --- UC14
    A --- UC15

    P --- UC10
    P --- UC11
    P --- UC12
    P --- UC13
    P --- UC14
    P --- UC15
```

**Observação:** O diagrama representa as associações entre atores e funcionalidades em nível geral. Os relacionamentos UML de inclusão e extensão serão detalhados caso sejam necessários na modelagem dos fluxos.

## 5. Catálogo de casos de uso

Os casos de uso serão identificados pelo prefixo `UC`, seguido de um número sequencial.

### 5.1. Gerenciamento de campeonatos

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC001 | Criar campeonato | Administrador |
| UC002 | Editar campeonato | Administrador |
| UC003 | Listar campeonatos | Administrador |
| UC004 | Consultar detalhes do campeonato | Administrador / Participante |

### 5.2. Gerenciamento de jogadores

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC005 | Cadastrar jogador | Administrador |
| UC006 | Editar jogador | Administrador |
| UC007 | Remover jogador | Administrador |

### 5.3. Gerenciamento de inscrições

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC008 | Inscrever jogador | Administrador |
| UC009 | Consultar inscritos | Administrador / Participante |
| UC010 | Cancelar inscrição | Administrador |
| UC011 | Encerrar inscrições | Administrador |

### 5.4. Sorteio e organização

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC012 | Realizar sorteio | Administrador |
| UC013 | Consultar grupos | Administrador / Participante |
| UC014 | Ajustar distribuição dos participantes | Administrador |
| UC015 | Gerar partidas classificatórias | Administrador |
| UC016 | Consultar partidas | Administrador / Participante |

### 5.5. Partidas e resultados

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC017 | Registrar resultado | Administrador |
| UC018 | Corrigir resultado | Administrador |
| UC019 | Consultar resultados | Administrador / Participante |

### 5.6. Classificação

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC020 | Calcular classificação | Sistema |
| UC021 | Consultar classificação | Administrador / Participante |
| UC022 | Identificar classificados | Sistema |

### 5.7. Formação de duplas

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC023 | Gerar duplas eliminatórias | Administrador |
| UC024 | Consultar duplas | Administrador / Participante |

### 5.8. Eliminatórias

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC025 | Gerar semifinais | Administrador |
| UC026 | Registrar resultados das semifinais | Administrador |
| UC027 | Gerar final | Administrador |
| UC028 | Registrar resultado da final | Administrador |
| UC029 | Identificar campeão | Sistema |

### 5.9. Consulta e histórico

| Código | Caso de uso | Ator principal |
|---|---|---|
| UC030 | Acompanhar campeonato | Administrador / Participante |
| UC031 | Consultar histórico | Administrador / Participante |

## 6. Especificação detalhada dos casos de uso

### UC001 — Criar campeonato

**Ator principal:** Administrador.

**Objetivo:** Criar uma nova competição no sistema.

**Pré-condições:**
- O administrador possui autorização para gerenciar campeonatos.

**Fluxo principal:**
1. O administrador acessa a área de campeonatos.
2. Seleciona a opção de criar campeonato.
3. O sistema apresenta o formulário.
4. O administrador informa os dados necessários.
5. O administrador confirma a criação.
6. O sistema valida as informações.
7. O sistema armazena o campeonato.
8. O sistema apresenta a confirmação da operação.

**Fluxos alternativos:**
- Se houver campos obrigatórios não preenchidos, o sistema informa quais precisam ser corrigidos.
- Se ocorrer uma falha no armazenamento, o sistema informa que o campeonato não pôde ser criado.

**Pós-condições:**
- O campeonato fica registrado e disponível para gerenciamento.

### UC005 — Cadastrar jogador

**Ator principal:** Administrador.

**Objetivo:** Registrar um novo jogador no sistema.

**Pré-condições:**
- O administrador possui autorização.

**Fluxo principal:**
1. O administrador acessa o gerenciamento de jogadores.
2. Seleciona a opção de cadastro.
3. Informa os dados do jogador.
4. Confirma o cadastro.
5. O sistema valida as informações.
6. O sistema registra o jogador.
7. O sistema apresenta a confirmação.

**Fluxos alternativos:**
- Se os dados forem inválidos, o sistema apresenta os erros.
- Se o jogador já estiver cadastrado, o sistema permite identificá-lo e evitar duplicidade desnecessária.

**Pós-condições:**
- O jogador fica disponível para inscrição em campeonatos.

### UC008 — Inscrever jogador

**Ator principal:** Administrador.

**Objetivo:** Adicionar um jogador a determinado campeonato.

**Pré-condições:**
- O campeonato existe.
- As inscrições estão abertas.
- O jogador está cadastrado.

**Fluxo principal:**
1. O administrador acessa o campeonato.
2. Seleciona o gerenciamento de inscrições.
3. Seleciona o jogador.
4. Confirma a inscrição.
5. O sistema verifica a validade da operação.
6. O sistema registra a inscrição.
7. A quantidade de inscritos é atualizada.

**Fluxos alternativos:**
- Se o jogador já estiver inscrito, o sistema informa a duplicidade.
- Se as inscrições estiverem encerradas, a operação é recusada.

**Pós-condições:**
- O jogador passa a integrar a relação de inscritos.

### UC011 — Encerrar inscrições

**Ator principal:** Administrador.

**Objetivo:** Finalizar o período de inscrição de participantes.

**Pré-condições:**
- O campeonato existe.
- As inscrições estão abertas.

**Fluxo principal:**
1. O administrador acessa o campeonato.
2. Seleciona a opção de encerrar inscrições.
3. O sistema apresenta a quantidade de inscritos.
4. O administrador confirma a operação.
5. O sistema encerra as inscrições.
6. O sistema atualiza o status do campeonato.

**Fluxos alternativos:**
- Se as condições necessárias para prosseguir não forem atendidas, o sistema informa a situação.
- Se o administrador cancelar a confirmação, nenhuma alteração será realizada.

**Pós-condições:**
- Novas inscrições não poderão ser realizadas enquanto as inscrições estiverem encerradas.

### UC012 — Realizar sorteio

**Ator principal:** Administrador.

**Objetivo:** Distribuir os participantes conforme as regras de sorteio da competição.

**Pré-condições:**
- As inscrições foram encerradas.
- Os participantes atendem às condições estabelecidas nas regras de negócio.

**Fluxo principal:**
1. O administrador acessa a etapa de sorteio.
2. Solicita a realização do sorteio.
3. O sistema verifica os participantes inscritos.
4. O sistema executa o algoritmo de distribuição.
5. O sistema apresenta o resultado.
6. O administrador confere a distribuição.
7. O administrador confirma o resultado.
8. O sistema registra a distribuição.

**Fluxos alternativos:**
- Se a quantidade de participantes for incompatível com o formato configurado, o sistema informa o problema.
- Se ocorrer uma falha no processamento, o sorteio não será confirmado.
- Caso seja permitido realizar um novo sorteio, o sistema deverá respeitar as restrições de integridade da competição.

**Pós-condições:**
- A distribuição confirmada fica registrada no campeonato.

### UC017 — Registrar resultado

**Ator principal:** Administrador.

**Objetivo:** Registrar o resultado de uma partida.

**Pré-condições:**
- A partida existe.
- A partida está apta a receber um resultado.
- O administrador possui autorização.

**Fluxo principal:**
1. O administrador acessa a lista de partidas.
2. Seleciona a partida desejada.
3. Informa a pontuação dos dois lados.
4. Confirma o registro.
5. O sistema valida os valores.
6. O sistema armazena o resultado.
7. O sistema identifica o vencedor.
8. O sistema atualiza as informações dependentes.
9. O sistema apresenta a confirmação.

**Fluxos alternativos:**
- Se os valores forem inválidos, o sistema solicita correção.
- Se a partida já possuir resultado, o sistema deverá utilizar o procedimento de correção.
- Se ocorrer uma falha no armazenamento, o resultado não deverá ser parcialmente registrado.

**Pós-condições:**
- O resultado fica registrado e disponível para consulta.
- A classificação é atualizada conforme as regras de negócio.

### UC020 — Calcular classificação

**Ator principal:** Sistema.

**Objetivo:** Calcular a classificação individual dos participantes.

**Pré-condições:**
- Existem resultados válidos registrados.

**Fluxo principal:**
1. O sistema identifica os resultados válidos do campeonato.
2. Consolida os dados de cada jogador.
3. Calcula vitórias e derrotas.
4. Calcula pontos feitos e sofridos.
5. Calcula o saldo de pontos.
6. Aplica os critérios de ordenação.
7. Disponibiliza a classificação atualizada.

**Fluxos alternativos:**
- Se houver resultados inconsistentes, o sistema não deverá apresentar uma classificação incorreta como definitiva.
- Se houver empate, o sistema aplicará os critérios de desempate definidos nas regras de negócio.

**Pós-condições:**
- A classificação corresponde aos resultados válidos registrados.

### UC023 — Gerar duplas eliminatórias

**Ator principal:** Administrador.

**Objetivo:** Formar as duplas que disputarão a etapa eliminatória.

**Pré-condições:**
- A etapa classificatória foi concluída.
- A classificação foi calculada.
- Os jogadores classificados foram identificados.

**Fluxo principal:**
1. O administrador acessa a etapa de formação das duplas.
2. Solicita a geração das duplas.
3. O sistema consulta a classificação.
4. O sistema aplica a regra de formação de duplas.
5. O sistema apresenta as quatro duplas.
6. O administrador confere a formação.
7. O administrador confirma.
8. O sistema registra as duplas.

**Fluxos alternativos:**
- Se não houver jogadores suficientes, o sistema informa a impossibilidade.
- Se a classificação estiver incompleta, o sistema impede a operação.
- Se a formação resultar em jogadores repetidos, o sistema rejeita o resultado.

**Pós-condições:**
- As quatro duplas ficam registradas para a etapa eliminatória.

### UC025 — Gerar semifinais

**Ator principal:** Administrador.

**Objetivo:** Criar os dois confrontos da etapa semifinal.

**Pré-condições:**
- As quatro duplas foram confirmadas.
- A etapa eliminatória está habilitada.

**Fluxo principal:**
1. O administrador acessa a etapa eliminatória.
2. Solicita a geração das semifinais.
3. O sistema identifica as quatro duplas.
4. O sistema organiza os dois confrontos.
5. O sistema apresenta os confrontos.
6. O administrador confirma a geração.
7. O sistema registra as semifinais.

**Pós-condições:**
- Existem dois confrontos registrados para a etapa semifinal.

### UC027 — Gerar final

**Ator principal:** Administrador.

**Objetivo:** Criar o confronto final do campeonato.

**Pré-condições:**
- As duas semifinais foram realizadas.
- Os resultados das duas semifinais foram registrados.
- Os vencedores foram identificados.

**Fluxo principal:**
1. O administrador acessa a etapa eliminatória.
2. Solicita a geração da final.
3. O sistema identifica os vencedores das semifinais.
4. O sistema cria o confronto final.
5. O sistema apresenta as duplas finalistas.
6. O administrador confirma a operação.
7. O sistema registra a final.

**Fluxos alternativos:**
- Se uma das semifinais não possuir resultado válido, a final não poderá ser gerada.

**Pós-condições:**
- A partida final fica registrada e disponível para realização.

### UC028 — Registrar resultado da final

**Ator principal:** Administrador.

**Objetivo:** Registrar o resultado da partida que define o campeão.

**Pré-condições:**
- A final foi gerada.
- A partida final foi realizada.

**Fluxo principal:**
1. O administrador acessa a final.
2. Informa a pontuação das duas duplas.
3. Confirma o resultado.
4. O sistema valida os valores.
5. O sistema registra o resultado.
6. O sistema identifica a dupla vencedora.
7. O sistema finaliza o campeonato.
8. O sistema apresenta o campeão.

**Pós-condições:**
- O campeonato passa a constar como finalizado.
- O campeão fica registrado.

### UC030 — Acompanhar campeonato

**Ator principal:** Administrador ou Participante.

**Objetivo:** Consultar o andamento de uma competição.

**Pré-condições:**
- O campeonato está cadastrado.

**Fluxo principal:**
1. O usuário acessa a lista de campeonatos.
2. Seleciona a competição desejada.
3. O sistema apresenta suas informações.
4. O usuário consulta as etapas disponíveis.
5. O sistema apresenta os dados atualizados.

**Pós-condições:**
- Nenhuma alteração é realizada nos dados do campeonato.

### UC031 — Consultar histórico

**Ator principal:** Administrador ou Participante.

**Objetivo:** Consultar informações de campeonatos anteriores.

**Pré-condições:**
- Existem campeonatos registrados.

**Fluxo principal:**
1. O usuário acessa o histórico.
2. O sistema apresenta os campeonatos disponíveis.
3. O usuário seleciona uma competição.
4. O sistema apresenta seus resultados e informações finais.

**Pós-condições:**
- O histórico é apresentado sem modificar os registros originais.

## 7. Regras gerais de autorização

As operações administrativas deverão ser protegidas por mecanismos de autorização.

O sistema deverá:

- Verificar as permissões antes de executar operações administrativas.
- Impedir que participantes executem operações exclusivas do administrador.
- Permitir consultas públicas somente às informações disponibilizadas para visualização.
- Não confiar exclusivamente na interface para controlar permissões.

A estratégia de autenticação e autorização será detalhada nos documentos de arquitetura e decisões técnicas.

## 8. Relação com os requisitos funcionais

Os casos de uso deverão manter rastreabilidade com os requisitos funcionais.

Exemplo:

| Caso de uso | Requisitos funcionais relacionados |
|---|---|
| UC001 | RF001 |
| UC005 | RF005 |
| UC008 | RF008 |
| UC012 | RF012 |
| UC017 | RF017 |
| UC020 | RF020, RF021 |
| UC023 | RF024 |
| UC025 | RF026 |
| UC027 | RF028 |
| UC028 | RF029, RF030 |
| UC030 | RF031, RF032 |
| UC031 | RF033 |

A rastreabilidade completa deverá ser mantida conforme os documentos evoluírem.

## 9. Dependências com outros documentos

| Documento | Relação |
|---|---|
| 01 — Visão do produto | Define o propósito do sistema. |
| 02 — Regras de negócio | Define as regras que os casos de uso devem respeitar. |
| 03 — Requisitos funcionais | Define as funcionalidades do sistema. |
| 04 — Requisitos não funcionais | Define os critérios de qualidade. |
| 06 — Fluxos do sistema | Detalha visualmente os processos e suas sequências. |
| 07 — Modelagem de dados | Define as estruturas utilizadas pelos casos de uso. |
| 08 — Arquitetura | Define a implementação técnica. |
| 09 — Protótipos | Representa visualmente as interfaces. |
| 10 — Plano de testes | Define a validação dos casos de uso. |
| 11 — Decisões técnicas | Registra escolhas tecnológicas. |

---

**Fim do documento 05 — Atores e Casos de Uso.**
