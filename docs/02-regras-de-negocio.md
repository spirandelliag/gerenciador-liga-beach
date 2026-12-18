# Regras de Negócio — Liga de Beach Tennis

**Projeto:** Liga de Beach Tennis  
**Documento:** Regras de Negócio  
**Versão:** 0.1.0  
**Status:** Em elaboração

---

## 1. Objetivo

Este documento define as regras que determinam o funcionamento da Liga de Beach Tennis, desde a organização dos participantes até a definição das duplas classificadas para a fase eliminatória.

As regras aqui descritas servirão como referência para a implementação do sistema e para a elaboração dos testes.

Cada regra possui um identificador único, facilitando sua referência durante o desenvolvimento.

### 1.1 Classificação das regras

As regras são classificadas em:

- **Confirmada:** informação já fornecida e validada sobre o funcionamento da liga.
- **Pendente:** informação que ainda precisa ser esclarecida com a administração.

---

## 2. Organização da competição

### RN-001 — Organização por edições
**Status:** Confirmada

A liga deverá ser organizada em edições independentes. Cada edição terá seus próprios participantes, grupos, partidas, resultados e classificações.

### RN-002 — Registro de participantes
**Status:** Confirmada

Os participantes interessados em disputar uma edição deverão ser registrados antes da formação dos grupos.

### RN-003 — Quantidade de participantes
**Status:** Confirmada

A quantidade de participantes não precisa ser necessariamente 16. Entretanto, busca-se preferencialmente uma quantidade que permita a formação de grupos equilibrados, normalmente com quatro jogadores.

### RN-004 — Ajustes na lista de participantes
**Status:** Confirmada

A administração poderá ajustar a lista de participantes em caso de ausências ou desistências, inclusive realizando alterações na distribuição dos grupos.

---

## 3. Formação dos grupos

### RN-005 — Distribuição dos participantes
**Status:** Confirmada

Os participantes deverão ser distribuídos em grupos para disputar a fase inicial da competição.

Quando houver 16 participantes, a distribuição normalmente será de quatro grupos com quatro jogadores cada.

### RN-006 — Sorteio dos grupos
**Status:** Pendente

A distribuição dos participantes entre os grupos deverá seguir um procedimento de sorteio. É necessário confirmar se o sorteio é sempre completamente aleatório ou se existem critérios adicionais.

### RN-007 — Grupos com quantidades diferentes de jogadores
**Status:** Pendente

Quando a quantidade de participantes não permitir grupos de quatro jogadores, poderão ser formados grupos de tamanhos diferentes.

O funcionamento do Reizinho nesses grupos deverá ser especificado, incluindo a quantidade de partidas por jogador e a forma de comparação entre grupos.

### RN-008 — Alteração dos grupos
**Status:** Confirmada

A administração poderá modificar a composição dos grupos antes ou durante a organização da competição, especialmente quando houver ausências.

É necessário definir como alterações após o início das partidas afetam os resultados já registrados.

---

## 4. Fase de grupos — Reizinho

### RN-009 — Formação das duplas
**Status:** Confirmada

As duplas da fase de grupos serão formadas por sorteio e deverão seguir um sistema de rotação.

### RN-010 — Rotação das duplas em grupos de quatro
**Status:** Confirmada

Em um grupo de quatro participantes, cada jogador deverá formar dupla com cada um dos outros três participantes uma vez.

Consequentemente, serão realizadas três partidas por grupo.

Exemplo ilustrativo:

| Partida | Dupla 1 | Dupla 2 |
|---|---|---|
| 1 | Ana e Bruno | Carlos e Daniela |
| 2 | Ana e Carlos | Bruno e Daniela |
| 3 | Ana e Daniela | Bruno e Carlos |

Essa rotação permite que todos os participantes joguem juntos uma vez e enfrentem os demais como adversários.

### RN-011 — Quantidade de partidas
**Status:** Confirmada

Em grupos de quatro participantes, cada jogador disputará três partidas, participando de todas as combinações de duplas possíveis.

### RN-012 — Estatísticas individuais
**Status:** Confirmada

Embora as partidas sejam disputadas em duplas, as estatísticas serão registradas individualmente.

Cada participante deverá receber os pontos feitos e sofridos por sua dupla em cada partida disputada.

### RN-013 — Registro de vitórias
**Status:** Confirmada

Quando uma dupla vencer uma partida, os dois participantes que a compõem receberão uma vitória em suas estatísticas individuais.

### RN-014 — Registro de pontos feitos
**Status:** Confirmada

Cada participante receberá individualmente a quantidade de pontos marcados por sua dupla na partida.

### RN-015 — Registro de pontos sofridos
**Status:** Confirmada

Cada participante receberá individualmente a quantidade de pontos marcados pela dupla adversária na partida.

---

## 5. Classificação individual

### RN-016 — Número de vitórias
**Status:** Confirmada

A quantidade de vitórias será o primeiro critério utilizado para ordenar os participantes dentro de seus grupos.

### RN-017 — Saldo de pontos
**Status:** Confirmada

O saldo de pontos será o segundo critério de classificação.

O cálculo será:

`Saldo = Pontos feitos - Pontos sofridos`

### RN-018 — Ordem de classificação
**Status:** Confirmada

A classificação individual deverá obedecer à seguinte ordem:

1. Maior número de vitórias.
2. Maior saldo de pontos.

### RN-019 — Critérios adicionais de desempate
**Status:** Pendente

Ainda é necessário definir o que acontece quando dois ou mais participantes possuem a mesma quantidade de vitórias e o mesmo saldo de pontos.

---

## 6. Classificação para a fase eliminatória

### RN-020 — Classificação dos primeiros colocados
**Status:** Confirmada

O primeiro colocado de cada grupo será classificado para a formação das duplas eliminatórias.

Os quatro primeiros colocados serão comparados entre si, considerando:

1. Número de vitórias.
2. Saldo de pontos.

### RN-021 — Formação das duplas com os primeiros colocados
**Status:** Confirmada

Os quatro primeiros colocados serão ordenados conforme seu desempenho geral.

As duplas serão formadas da seguinte maneira:

| Dupla | Composição |
|---|---|
| Dupla 1 | 1º melhor primeiro colocado + 3º melhor primeiro colocado |
| Dupla 2 | 2º melhor primeiro colocado + 4º melhor primeiro colocado |

### RN-022 — Classificação dos segundos colocados
**Status:** Confirmada

Os segundos colocados dos grupos serão comparados entre si, considerando o número de vitórias e o saldo de pontos.

Os dois melhores segundos colocados serão classificados para a formação das duplas eliminatórias.

### RN-023 — Classificação dos terceiros colocados
**Status:** Confirmada

Os terceiros colocados dos grupos serão comparados entre si, considerando o número de vitórias e o saldo de pontos.

Os dois melhores terceiros colocados serão classificados para a formação das duplas eliminatórias.

### RN-024 — Formação das duplas com segundos e terceiros colocados
**Status:** Confirmada

Os dois melhores segundos colocados serão combinados com os dois melhores terceiros colocados, respeitando a ordem de classificação.

| Dupla | Composição |
|---|---|
| Du
