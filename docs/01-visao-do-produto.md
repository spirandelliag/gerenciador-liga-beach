# Documento de Visão do Produto
## Sistema de Gerenciamento de Liga de Beach Tennis

**Versão:** 0.1  
**Status:** Em elaboração  
**Tipo de projeto:** Aplicação web  
**Metodologia:** Desenvolvimento iterativo com apoio de Inteligência Artificial

---

## 1. Introdução

Este projeto consiste no desenvolvimento de um sistema para gerenciamento de ligas de Beach Tennis que utilizam o formato de competição conhecido como Reizinho.

Atualmente, parte da organização da liga é realizada manualmente, utilizando grupos de WhatsApp e ferramentas de Inteligência Artificial para auxiliar na distribuição dos participantes e na organização da competição.

A proposta é centralizar esse gerenciamento em uma aplicação web, automatizando processos, reduzindo o trabalho administrativo e proporcionando aos participantes uma maneira simples de acompanhar a competição.

## 2. Problema

A organização manual de uma liga envolve diversas atividades:

- Coleta e controle das inscrições.
- Organização e sorteio dos grupos.
- Sorteio e rotação das duplas.
- Organização das partidas.
- Registro dos resultados.
- Cálculo de vitórias e saldo de pontos.
- Classificação dos participantes.
- Seleção dos classificados.
- Formação das duplas eliminatórias.
- Organização da chave final.

A execução manual dessas atividades pode gerar trabalho repetitivo, erros de cálculo, dificuldades de acompanhamento e dependência de ferramentas externas.

## 3. Objetivo geral

Desenvolver uma aplicação web capaz de gerenciar todas as etapas de uma liga de Beach Tennis no formato Reizinho, desde as inscrições até a conclusão da fase eliminatória, automatizando os processos administrativos e os cálculos da competição.

## 4. Objetivos específicos

1. Centralizar o cadastro e o gerenciamento dos jogadores.
2. Permitir a criação e configuração de edições da liga.
3. Gerenciar as inscrições dos participantes.
4. Automatizar o sorteio e a distribuição dos grupos.
5. Gerar as partidas e rotações de duplas.
6. Permitir o registro e a alteração de resultados pelo administrador.
7. Calcular automaticamente vitórias, pontos feitos, pontos sofridos e saldo.
8. Gerar classificações individuais dos grupos.
9. Selecionar os participantes classificados para a fase eliminatória.
10. Formar automaticamente as duplas eliminatórias.
11. Gerenciar a chave de confrontos até a final.
12. Disponibilizar informações da competição aos participantes.

## 5. Público-alvo

**Administradores:** responsáveis pela organização da liga, gerenciamento dos participantes, registro dos resultados e condução da competição.

**Jogadores:** participantes interessados em consultar grupos, partidas, resultados, classificações e andamento da competição.

## 6. Funcionamento geral da competição

A competição é organizada em duas etapas principais.

### 6.1. Fase de grupos

Os participantes realizam suas inscrições e são distribuídos aleatoriamente em grupos.

A configuração mais comum utiliza 16 jogadores, distribuídos em quatro grupos de quatro participantes.

Dentro de cada grupo, são realizadas partidas de um set, com rotação de parceiros. Em um grupo de quatro jogadores, cada participante realiza normalmente três partidas e forma dupla com cada um dos outros participantes uma vez.

Os resultados são contabilizados individualmente.

A classificação considera:
1. Número de vitórias.
2. Saldo de pontos (pontos feitos menos pontos sofridos).

O quarto colocado de cada grupo é eliminado, considerando grupos com quatro participantes.

### 6.2. Fase eliminatória

Os participantes classificados são organizados em duplas fixas.

A formação das duplas considera o desempenho dos participantes na fase de grupos:

- Os quatro primeiros colocados dos grupos são ordenados pelo desempenho e formam duas duplas: primeiro melhor com terceiro melhor; segundo melhor com quarto melhor.
- Os dois melhores segundos colocados são associados aos dois melhores terceiros colocados, respectivamente.

As duplas formadas disputam a fase eliminatória, organizada em semifinais e final, conforme as regras da competição.

A ordenação considera número de vitórias e saldo de pontos.

## 7. Escopo inicial do produto

A primeira versão do sistema deverá contemplar:

- Gerenciamento de jogadores.
- Gerenciamento de inscrições.
- Criação de edições da liga.
- Sorteio de grupos.
- Geração de partidas.
- Controle da rotação de duplas.
- Registro e edição de resultados.
- Cálculo automático das estatísticas.
- Classificação dos grupos.
- Seleção dos classificados.
- Formação das duplas eliminatórias.
- Gerenciamento da chave eliminatória.
- Consulta de resultados e classificações.

## 8. Premissas

- A competição será administrada por usuários com permissões administrativas.
- Somente administradores poderão registrar e alterar resultados.
- A quantidade de participantes poderá variar.
- A configuração mais comum será de quatro jogadores por grupo.
- O sistema deverá permitir ajustes na distribuição dos grupos.
- As regras esportivas deverão ser configuráveis ou documentadas de maneira explícita.

## 9. Restrições e pontos pendentes

Algumas regras ainda precisam ser validadas com o responsável pela organização da liga:

- Procedimento exato para sorteio das duplas iniciais.
- Algoritmo de rotação para grupos com quantidades diferentes de participantes.
- Critérios adicionais de desempate.
- Procedimento de classificação quando os grupos possuem quantidades diferentes.
- Regras específicas para desistências e ausências.
- Detalhamento da formação dos confrontos das semifinais.
- Procedimento para resultados corrigidos após o encerramento de uma fase.

## 10. Critério de sucesso do produto

O produto será considerado inicialmente bem-sucedido quando conseguir administrar uma edição real da liga, desde as inscrições até a finalização da competição, executando corretamente as regras esportivas e permitindo que administradores e jogadores acompanhem as informações necessárias.

---

**Fim do documento — Documento de Visão do Produto (DVP).**
