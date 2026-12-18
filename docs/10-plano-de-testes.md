# 10. Plano de Testes

**Projeto:** Liga Beach Tennis  
**Arquivo:** `docs/10-plano-de-testes.md`  
**Versão:** 1.0  
**Status:** Em revisão

---

## 1. Objetivo

Este documento define a estratégia de testes do sistema Liga Beach Tennis, estabelecendo os critérios utilizados para verificar se as funcionalidades implementadas atendem aos requisitos funcionais, não funcionais e às regras de negócio do projeto.

Os testes têm como objetivos:

- Verificar se as funcionalidades funcionam conforme especificado.
- Identificar erros antes da disponibilização do sistema.
- Garantir a integridade dos dados dos campeonatos.
- Validar os cálculos de resultados e classificações.
- Verificar se as regras do formato Reizinho são aplicadas corretamente.
- Garantir que alterações nos resultados atualizem os dados dependentes.
- Verificar a segurança e as permissões de acesso.
- Reduzir o risco de regressões durante a evolução do sistema.

## 2. Escopo dos testes

Os testes contemplam os seguintes módulos:

| Módulo | O que será testado |
|---|---|
| Campeonatos | Criação, edição, consulta e gerenciamento de status. |
| Jogadores | Cadastro, edição, remoção e consulta. |
| Inscrições | Inscrição, cancelamento e encerramento. |
| Organização | Sorteio, distribuição e geração das partidas. |
| Partidas | Consulta, registro e edição de resultados. |
| Classificação | Cálculo de vitórias, saldo de pontos e ordenação. |
| Duplas | Formação e consulta das duplas eliminatórias. |
| Eliminatórias | Geração das semifinais, final e identificação do campeão. |
| Consulta pública | Visualização das informações dos campeonatos. |
| Administração | Controle de acesso às funcionalidades administrativas. |

## 3. Estratégia de testes

A estratégia será dividida em diferentes níveis, permitindo verificar o sistema desde suas operações mais simples até os fluxos completos.

### 3.1. Testes unitários

Verificam unidades isoladas do sistema, principalmente funções responsáveis por aplicar regras de negócio e realizar cálculos.

Exemplos:

- Calcular o saldo de pontos de um jogador.
- Contabilizar vitórias.
- Ordenar jogadores na classificação.
- Validar os dados de uma partida.
- Verificar se um jogador já está inscrito.
- Validar a formação das duplas eliminatórias.

Esses testes devem ser executados durante o desenvolvimento e sempre que houver alterações nas regras de negócio.

### 3.2. Testes de integração

Verificam se diferentes partes do sistema funcionam corretamente em conjunto.

Exemplos:

- Criar um campeonato e cadastrar seus participantes.
- Encerrar inscrições e iniciar a organização.
- Registrar um resultado e atualizar a classificação.
- Editar um resultado e verificar o recálculo da classificação.
- Gerar as semifinais utilizando os classificados.

### 3.3. Testes ponta a ponta (E2E)

Verificam os fluxos completos do ponto de vista de quem utiliza o sistema.

Exemplo de fluxo:

1. Administrador acessa o sistema.
2. Cria um campeonato.
3. Cadastra os jogadores.
4. Realiza as inscrições.
5. Encerra as inscrições.
6. Organiza as partidas.
7. Registra os resultados.
8. Consulta a classificação.
9. Gera as duplas eliminatórias.
10. Registra os resultados das semifinais.
11. Registra o resultado da final.
12. Consulta o campeão.

O objetivo é verificar se o fluxo completo funciona sem inconsistências.

### 3.4. Testes de regressão

Verificam se alterações no código não prejudicaram funcionalidades que já estavam funcionando.

Devem ser executados especialmente após alterações em:

- Regras de pontuação.
- Cálculos de classificação.
- Organização das partidas.
- Formação das duplas.
- Registro e edição de resultados.
- Fluxo das eliminatórias.

### 3.5. Testes de usabilidade

Verificam se o sistema pode ser utilizado de maneira clara e intuitiva.

Serão observados:

- Facilidade para cadastrar campeonatos.
- Facilidade para cadastrar e inscrever jogadores.
- Clareza na visualização das partidas.
- Facilidade para registrar resultados.
- Compreensão da classificação.
- Facilidade para acompanhar as eliminatórias.
- Clareza das mensagens de erro e confirmação.

### 3.6. Testes de compatibilidade e responsividade

Verificam o funcionamento do sistema em diferentes dispositivos e navegadores.

Serão considerados:

- Computadores e notebooks.
- Smartphones.
- Tablets.
- Navegadores modernos, como Chrome, Firefox, Edge e Safari.

A interface deverá manter suas funcionalidades e legibilidade em diferentes tamanhos de tela.

### 3.7. Testes de acessibilidade

Verificam se os principais recursos podem ser utilizados por pessoas com diferentes necessidades de acesso.

Serão observados:

- Contraste entre texto e fundo.
- Navegação por teclado.
- Identificação adequada dos campos.
- Textos alternativos para imagens relevantes.
- Hierarquia de títulos.
- Mensagens de erro compreensíveis.

A WCAG 2.2 nível AA será utilizada como referência.

### 3.8. Testes de segurança

Verificam os mecanismos básicos de proteção do sistema.

Serão observados:

- Proteção das funcionalidades administrativas.
- Impedimento de alterações por usuários sem autorização.
- Validação dos dados enviados.
- Proteção contra operações indevidas.
- Tratamento seguro de informações armazenadas.

## 4. Ambiente de testes

Os testes deverão ser executados em ambiente separado do ambiente de produção.

O ambiente deverá possuir:

- Aplicação configurada para testes.
- Banco de dados independente.
- Dados fictícios de jogadores e campeonatos.
- Possibilidade de limpar e recriar os dados.
- Registro de erros e resultados dos testes.

### 4.1. Dados de teste

Serão utilizados jogadores fictícios, evitando a exposição de informações reais.

Exemplo de conjunto inicial:

| Identificador | Nome fictício |
|---|---|
| J001 | Jogador 01 |
| J002 | Jogador 02 |
| J003 | Jogador 03 |
| J004 | Jogador 04 |
| J005 | Jogador 05 |
| J006 | Jogador 06 |
| J007 | Jogador 07 |
| J008 | Jogador 08 |

Outros conjuntos poderão ser criados para testar diferentes quantidades de participantes e situações excepcionais.

## 5. Casos de teste

Cada caso de teste deverá possuir um identificador único, descrição, pré-condições, passos, resultado esperado e requisitos relacionados.

Os casos abaixo representam a primeira versão do catálogo de testes.

### 5.1. Gerenciamento de campeonatos

| ID | Caso de teste | Resultado esperado | Prioridade |
|---|---|---|---|
| CT001 | Criar campeonato com dados válidos. | Campeonato criado corretamente. | Alta |
| CT002 | Criar campeonato sem preencher campo obrigatório. | Sistema informa os campos pendentes. | Alta |
| CT003 | Editar informações de um campeonato. | Alterações salvas corretamente. | Média |
| CT004 | Consultar campeonato existente. | Informações apresentadas corretamente. | Média |
| CT005 | Consultar campeonato inexistente. | Sistema informa que o campeonato não foi encontrado. | Média |

### 5.2. Jogadores e inscrições

| ID | Caso de teste | Resultado esperado | Prioridade |
|---|---|---|---|
| CT006 | Cadastrar jogador com dados válidos. | Jogador cadastrado. | Alta |
| CT007 | Cadastrar jogador com dados obrigatórios ausentes. | Sistema rejeita o cadastro e informa o problema. | Alta |
| CT008 | Editar dados de um jogador. | Dados atualizados corretamente. | Média |
| CT009 | Inscrever jogador em campeonato. | Inscrição registrada. | Alta |
| CT010 | Inscrever novamente o mesmo jogador no mesmo campeonato. | Sistema impede inscrição duplicada. | Alta |
| CT011 | Cancelar inscrição. | Inscrição cancelada corretamente. | Média |
| CT012 | Tentar realizar inscrição após o encerramento. | Sistema impede a inscrição. | Alta |

### 5.3. Organização e partidas classificatórias

| ID | Caso de teste | Resultado esperado | Prioridade |
|---|---|---|---|
| CT013 | Realizar a organização de um campeonato com inscrições encerradas. | Organização realizada conforme as regras definidas. | Alta |
| CT014 | Tentar organizar campeonato sem participantes suficientes. | Sistema impede a operação e informa o motivo. | Alta |
| CT015 | Gerar partidas classificatórias. | Partidas geradas conforme a organização estabelecida. | Alta |
| CT016 | Verificar a quantidade de partidas de cada jogador. | Cada jogador participa de três partidas na etapa classificatória. | Alta |
| CT017 | Verificar a rotação das duplas. | As duplas respeitam as regras de rotação definidas para o campeonato. | Alta |
| CT018 | Verificar a quantidade de sets por partida. | Cada partida classificatória corresponde a um set. | Alta |
| CT019 | Tentar gerar partidas novamente sem autorização ou necessidade. | Sistema evita duplicação indevida de partidas. | Alta |

**Observação:** os testes de organização e rotação dependem da formalização completa do algoritmo de distribuição dos jogadores e das duplas no documento de regras de negócio.

### 5.4. Registro e edição de resultados

| ID | Caso de teste | Resultado esperado | Prioridade |
|---|---|---|---|
| CT020 | Registrar resultado válido de uma partida. | Resultado armazenado corretamente. | Alta |
| CT021 | Registrar resultado com dados ausentes. | Sistema rejeita o registro. | Alta |
| CT022 | Registrar resultado com valores inválidos. | Sistema informa a inconsistência. | Alta |
| CT023 | Editar resultado de uma partida. | Resultado atualizado corretamente. | Alta |
| CT024 | Consultar resultado registrado. | Resultado apresentado corretamente. | Média |
| CT025 | Tentar registrar resultado em partida inexistente. | Sistema informa que a partida não foi encontrada. | Média |

### 5.5. Classificação individual

| ID | Caso de teste | Resultado esperado | Prioridade |
|---|---|---|---|
| CT026 | Calcular classificação após registrar os resultados. | Classificação calculada corretamente. | Alta |
| CT027 | Contabilizar vitórias de um jogador. | Quantidade de vitórias corresponde aos resultados registrados. | Alta |
| CT028 | Calcular saldo de pontos. | Saldo corresponde aos pontos obtidos menos os pontos sofridos, conforme a regra definida. | Alta |
| CT029 | Ordenar jogadores por número de vitórias. | Jogadores ordenados conforme o critério principal. | Alta |
| CT030 | Aplicar critérios de desempate. | Classificação respeita a ordem de desempate definida. | Alta |
| CT031 | Editar resultado de partida já contabilizada. | Classificação é recalculada corretamente. | Alta |
| CT032 | Consultar classificação sem todas as partidas concluídas. | Sistema apresenta o estado da classificação de maneira coerente com as regras definidas. | Média |

**Observação:** o critério de desempate além de vitórias e saldo de pontos ainda precisa ser formalizado. O CT030 não poderá ser validado definitivamente antes dessa definição.

### 5.6. Duplas e eliminatórias

| ID | Caso de teste | Resultado esperado | Prioridade |
|---|---|---|---|
| CT033 | Identificar os jogadores classificados. | Sistema identifica os classificados conforme as regras do campeonato. | Alta |
| CT034 | Formar as quatro duplas eliminatórias. | Duplas formadas conforme o critério oficial de classificação. | Alta |
| CT035 | Verificar se todos os classificados foram utilizados corretamente. | Nenhum jogador é duplicado ou omitido indevidamente. | Alta |
| CT036 | Gerar as duas semifinais. | Duas semifinais são criadas com as duplas classificadas. | Alta |
| CT037 | Registrar resultado de semifinal. | Resultado registrado corretamente. | Alta |
| CT038 | Identificar as duplas finalistas. | Vencedoras das semifinais avançam para a final. | Alta |
| CT039 | Gerar a final. | Partida final criada com as duas duplas vencedoras. | Alta |
| CT040 | Registrar resultado da final. | Resultado final armazenado corretamente. | Alta |
| CT041 | Identificar o campeão. | Sistema identifica corretamente a dupla campeã. | Alta |

**Observação:** a regra de formação das quatro duplas precisa estar expressa sem ambiguidades antes da validação do CT034. Também deverá ser confirmado como os resultados das semifinais e da final serão representados.

### 5.7. Consulta e permissões

| ID | Caso de teste | Resultado esperado | Prioridade |
|---|---|---|---|
| CT042 | Consultar campeonato pela interface pública. | Informações disponibilizadas corretamente. | Alta |
| CT043 | Consultar partidas e resultados. | Dados apresentados corretamente. | Média |
| CT044 | Consultar histórico de campeonatos. | Campeonatos anteriores apresentados corretamente. | Média |
| CT045 | Acessar funcionalidade administrativa sem autorização. | Acesso negado. | Alta |
| CT046 | Realizar operação administrativa com autorização. | Operação permitida. | Alta |
| CT047 | Tentar alterar dados por meio de requisição não autorizada. | Sistema impede a alteração. | Alta |

## 6. Testes de regras de negócio

Além dos casos de teste funcionais, as regras específicas do campeonato devem receber atenção especial.

As seguintes condições deverão ser verificadas:

| Regra | Verificação |
|---|---|
| Três partidas por jogador | Cada participante deve ter exatamente três partidas classificatórias. |
| Um set por partida | Cada partida classificatória deve representar um set. |
| Duplas rotativas | A formação das duplas deve respeitar o algoritmo definido. |
| Pontuação individual | Os pontos devem ser contabilizados corretamente para cada jogador. |
| Classificação | A ordenação deve respeitar os critérios oficiais. |
| Quatro duplas eliminatórias | A quantidade de duplas formadas deve ser quatro. |
| Semifinais | Devem existir duas semifinais. |
| Final | Deve ser disputada pelas vencedoras das semifinais. |
| Campeão | Deve ser identificado a partir do resultado da final. |

### 6.1. Situações excepcionais

Também deverão ser testadas situações que podem comprometer a integridade do campeonato:

- Jogador que desiste após o encerramento das inscrições.
- Jogador ausente no dia da competição.
- Resultado registrado incorretamente.
- Resultado alterado após o cálculo da classificação.
- Tentativa de excluir jogador que já participou de partidas.
- Tentativa de gerar novamente uma etapa já iniciada.
- Falha durante o registro de um resultado.
- Tentativa de iniciar uma etapa sem concluir a etapa anterior.

O comportamento esperado para cada situação deverá ser definido nas regras de negócio antes da implementação dos respectivos testes.

## 7. Critérios de entrada e saída

### 7.1. Critérios de entrada

Os testes poderão começar quando:

- Os requisitos da funcionalidade estiverem documentados.
- As regras de negócio necessárias estiverem definidas.
- A funcionalidade estiver implementada no ambiente de testes.
- O banco de dados de testes estiver disponível.
- Os dados necessários para execução estiverem preparados.

### 7.2. Critérios de saída

Uma funcionalidade poderá ser considerada aprovada quando:

- Todos os casos de teste de alta prioridade relacionados forem executados.
- Os resultados estiverem de acordo com o esperado.
- Não houver erros críticos ou de alta severidade em aberto.
- Os dados permanecerem consistentes após as operações.
- As regras de negócio correspondentes forem respeitadas.

A conclusão geral dos testes deverá ser registrada antes da disponibilização da versão.

## 8. Classificação de defeitos

Os problemas encontrados durante os testes serão classificados conforme sua gravidade.

| Severidade | Descrição | Exemplo |
|---|---|---|
| Crítica | Compromete o funcionamento geral ou causa perda grave de dados. | Corrupção dos dados de um campeonato. |
| Alta | Compromete uma funcionalidade essencial ou gera resultados incorretos. | Classificação calculada incorretamente. |
| Média | Afeta uma funcionalidade, mas existe alternativa temporária. | Filtro de consulta não funciona. |
| Baixa | Problema visual ou de pequena relevância funcional. | Alinhamento incorreto de um elemento. |

Cada defeito deverá conter:

- Identificador.
- Descrição.
- Passos para reprodução.
- Resultado esperado.
- Resultado obtido.
- Severidade.
- Evidências, quando disponíveis.
- Situação da correção.

## 9. Automação dos testes

Sempre que possível, os testes deverão ser automatizados.

A automação será especialmente importante para:

- Cálculos de classificação.
- Contabilização de vitórias e pontos.
- Validação de resultados.
- Formação das duplas.
- Geração das semifinais e final.
- Integridade dos dados.
- Regressão das regras de negócio.

Os testes automatizados deverão ser executados durante o desenvolvimento e antes de alterações relevantes serem integradas ao projeto.

A escolha das ferramentas e dos frameworks de testes será registrada no documento de decisões técnicas.

## 10. Evidências e documentação

Os resultados dos testes deverão ser registrados para permitir acompanhamento e reprodução dos problemas.

O registro poderá conter:

| Campo | Descrição |
|---|---|
| ID do teste | Identificador do caso executado. |
| Data | Data da execução. |
| Versão | Versão do sistema testada. |
| Responsável | Pessoa que executou o teste. |
| Resultado | Aprovado, reprovado ou bloqueado. |
| Evidência | Captura de tela, log ou outro registro. |
| Observações | Informações adicionais. |

### 10.1. Situação dos casos de teste

Cada caso de teste poderá apresentar uma das seguintes situações:

- **Não executado:** ainda não foi testado.
- **Aprovado:** apresentou o resultado esperado.
- **Reprovado:** apresentou comportamento diferente do esperado.
- **Bloqueado:** depende de regra, funcionalidade ou ambiente ainda indisponível.

Os testes bloqueados deverão possuir uma justificativa registrada.

## 11. Dependências e pendências

Alguns testes dependem de definições que ainda precisam ser consolidadas nos documentos anteriores.

| Pendência | Documento relacionado | Impacto nos testes |
|---|---|---|
| Algoritmo de rotação das duplas | 02 — Regras de negócio | Impede validar completamente o CT017. |
| Organização dos participantes | 02 — Regras de negócio | Impede validar completamente os CT013 e CT015. |
| Critérios completos de pontuação | 02 — Regras de negócio | Impede validar completamente os CT027 e CT028. |
| Critérios de desempate | 02 — Regras de negócio | Impede validar completamente o CT030. |
| Formação das quatro duplas eliminatórias | 02 — Regras de negócio | Impede validar completamente o CT034 e CT035. |
| Tratamento de ausências e desistências | 02 — Regras de negócio | Impede validar os cenários excepcionais correspondentes. |
| Autenticação e permissões administrativas | 08 e 11 — Arquitetura e decisões técnicas | Impede definir integralmente os testes de autorização. |
| Ambiente de implantação e recuperação | 08 e 11 — Arquitetura e decisões técnicas | Impede definir testes operacionais definitivos. |

Os casos de teste dependentes dessas definições não deverão ser considerados aprovados por suposição.

## 12. Rastreabilidade

Os casos de teste devem estar associados aos requisitos funcionais e casos de uso correspondentes.

A relação será mantida para garantir que cada funcionalidade importante possua uma forma de validação.

Exemplos:

| Requisito | Casos de teste relacionados |
|---|---|
| RF001 — Criar campeonato | CT001, CT002 |
| RF005 — Cadastrar jogador | CT006, CT007 |
| RF008 — Inscrever jogador | CT009, CT010 |
| RF012 — Realizar sorteio | CT013, CT014 |
| RF015 — Gerar partidas | CT015, CT016, CT017 |
| RF017 — Registrar resultado | CT020, CT021, CT022 |
| RF018 — Editar resultado | CT023, CT031 |
| RF020 — Calcular classificação | CT026, CT027, CT028, CT029, CT030 |
| RF024 — Gerar duplas | CT033, CT034, CT035 |
| RF026 — Gerar semifinais | CT036 |
| RF028 — Gerar final | CT038, CT039 |
| RF030 — Identificar campeão | CT040, CT041 |
| RF032 — Acompanhar campeonato | CT042, CT043 |

A rastreabilidade deverá ser atualizada sempre que novos requisitos ou casos de uso forem adicionados.

## 13. Considerações finais

O plano de testes estabelece uma estratégia para verificar tanto o funcionamento técnico do sistema quanto a aplicação correta das regras do campeonato.

A prioridade será garantir a confiabilidade dos cálculos, a integridade dos resultados e a correta execução das etapas classificatórias e eliminatórias.

A implementação dos testes deverá acompanhar o desenvolvimento do sistema, evitando que a validação seja deixada apenas para o final do projeto.

As regras ainda pendentes deverão ser formalizadas antes da aprovação definitiva dos respectivos testes.
