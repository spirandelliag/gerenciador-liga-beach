# 07 — Modelagem de Dados

**Projeto:** Liga Beach Tennis  
**Arquivo:** `docs/07-modelagem-de-dados.md`  
**Versão:** 1.0  
**Status:** Em revisão

---

## 1. Objetivo

Este documento apresenta a modelagem de dados do sistema Liga Beach Tennis.

Seu objetivo é identificar as principais entidades do domínio, seus atributos, relacionamentos e restrições de integridade, estabelecendo uma estrutura consistente para armazenar as informações dos campeonatos.

A modelagem deve atender às necessidades funcionais do sistema, especialmente:

- Gerenciamento de campeonatos.
- Cadastro e inscrição de participantes.
- Organização da etapa classificatória.
- Formação de duplas rotativas.
- Registro de partidas e resultados.
- Cálculo da classificação individual.
- Formação das duplas eliminatórias.
- Organização das semifinais e da final.
- Consulta ao histórico dos campeonatos.

A estrutura proposta é conceitual e lógica. A escolha dos tipos de dados, tecnologias e estratégias específicas de armazenamento será detalhada nos documentos de arquitetura e decisões técnicas.

## 2. Princípios da modelagem

A modelagem segue os seguintes princípios:

### 2.1 Separação entre participante e inscrição

Um jogador representa uma pessoa cadastrada no sistema. Sua inscrição representa a participação dessa pessoa em um campeonato específico.

Essa separação permite que o mesmo jogador participe de diferentes campeonatos sem precisar ser cadastrado novamente.

### 2.2 Classificação individual

A classificação da etapa classificatória pertence ao jogador, não à dupla.

Como as duplas são rotativas, os resultados das partidas precisam ser associados individualmente aos participantes.

### 2.3 Registro das partidas

Cada partida deve armazenar sua identificação, etapa, situação e resultado.

Também deve ser possível identificar quais jogadores participaram de cada partida e a qual lado ou dupla pertenciam.

### 2.4 Separação entre duplas rotativas e duplas eliminatórias

Na etapa classificatória, as duplas podem mudar a cada partida.

Na etapa eliminatória, as duplas são formadas a partir da classificação individual e passam a disputar confrontos como equipes.

Por isso, a modelagem não deve tratar todas as duplas como uma única estrutura permanente.

### 2.5 Dados derivados

Informações como vitórias, saldo de pontos e posição na classificação podem ser calculadas a partir dos resultados das partidas.

A implementação poderá armazenar resultados desses cálculos para melhorar o desempenho, mas deverá preservar a possibilidade de recalculá-los a partir dos dados originais.

## 3. Visão geral das entidades

A modelagem inicial considera as seguintes entidades:

| Entidade | Responsabilidade |
|---|---|
| Campeonato | Armazenar as informações gerais de uma competição. |
| Jogador | Representar uma pessoa cadastrada no sistema. |
| Inscrição | Registrar a participação de um jogador em um campeonato. |
| Etapa | Representar uma fase do campeonato. |
| Partida | Armazenar os dados de um confronto. |
| Participação na partida | Relacionar os jogadores às partidas e identificar seus lados. |
| Resultado | Armazenar a pontuação e o resultado de uma partida. |
| Dupla eliminatória | Representar uma dupla formada para a fase eliminatória. |
| Integrante da dupla | Relacionar os jogadores às duplas eliminatórias. |
| Classificação | Representar os dados calculados da classificação individual. |

Algumas entidades poderão ser simplificadas ou combinadas durante a implementação, conforme as decisões técnicas.

## 4. Diagrama entidade-relacionamento

O diagrama abaixo representa os relacionamentos conceituais entre as principais entidades.

```mermaid
erDiagram
    CAMPEONIO {
        uuid id PK
        string nome
        string descricao
        date data
        string local
        string status
        datetime criado_em
        datetime atualizado_em
    }

    JOGADOR {
        uuid id PK
        string nome
        string contato
        datetime criado_em
        datetime atualizado_em
    }

    INSCRICAO {
        uuid id PK
        uuid campeonato_id FK
        uuid jogador_id FK
        string status
        datetime inscrito_em
    }

    ETAPA {
        uuid id PK
        uuid campeonato_id FK
        string nome
        string tipo
        int ordem
        string status
    }

    PARTIDA {
        uuid id PK
        uuid etapa_id FK
        int numero
        string status
        datetime realizada_em
    }

    PARTICIPACAO_PARTIDA {
        uuid id PK
        uuid partida_id FK
        uuid inscricao_id FK
        string lado
    }

    RESULTADO {
        uuid id PK
        uuid partida_id FK
        int pontos_lado_a
        int pontos_lado_b
        datetime registrado_em
        datetime atualizado_em
    }

    DUPLA_ELIMINATORIA {
        uuid id PK
        uuid campeonato_id FK
        int identificacao
        string status
    }

    INTEGRANTE_DUPLA {
        uuid id PK
        uuid dupla_id FK
        uuid inscricao_id FK
    }

    CLASSIFICACAO {
        uuid id PK
        uuid campeonato_id FK
        uuid inscricao_id FK
        int vitorias
        int saldo_pontos
        int posicao
        datetime calculado_em
    }

    CAMPEONIO ||--o{ INSCRICAO : possui
    JOGADOR ||--o{ INSCRICAO : realiza
    CAMPEONIO ||--o{ ETAPA : possui
    ETAPA ||--o{ PARTIDA : contem
    PARTIDA ||--o{ PARTICIPACAO_PARTIDA : possui
    INSCRICAO ||--o{ PARTICIPACAO_PARTIDA : participa
    PARTIDA ||--o| RESULTADO : possui
    CAMPEONIO ||--o{ DUPLA_ELIMINATORIA : possui
    DUPLA_ELIMINATORIA ||--o{ INTEGRANTE_DUPLA : possui
    INSCRICAO ||--o{ INTEGRANTE_DUPLA : integra
    CAMPEONIO ||--o{ CLASSIFICACAO : possui
    INSCRICAO ||--o| CLASSIFICACAO : recebe
```

**Observação:** o diagrama é conceitual e não representa todas as restrições possíveis. A estrutura definitiva será ajustada após a validação das regras de negócio.

## 5. Descrição das entidades

### 5.1 Campeonato

Representa uma competição cadastrada no sistema.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única do campeonato. |
| nome | Texto | Nome da competição. |
| descricao | Texto | Descrição opcional. |
| data | Data | Data prevista ou definida para realização. |
| local | Texto | Local de realização. |
| status | Enumeração | Situação atual do campeonato. |
| criado_em | Data e hora | Momento do cadastro. |
| atualizado_em | Data e hora | Última atualização. |

**Relacionamentos:**

- Um campeonato pode possuir várias inscrições.
- Um campeonato pode possuir várias etapas.
- Um campeonato pode possuir várias duplas eliminatórias.
- Um campeonato pode possuir uma classificação individual.

**Restrições:**

- O campeonato deve possuir um identificador único.
- O nome é obrigatório.
- O status deve corresponder a um estado válido do ciclo de vida.

### 5.2 Jogador

Representa uma pessoa cadastrada no sistema.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única do jogador. |
| nome | Texto | Nome do participante. |
| contato | Texto | Informação de contato, caso necessária. |
| criado_em | Data e hora | Momento do cadastro. |
| atualizado_em | Data e hora | Última atualização. |

**Relacionamentos:**

- Um jogador pode possuir várias inscrições.
- Cada inscrição pertence a um único jogador.

**Restrições:**

- O nome é obrigatório.
- O sistema deve evitar cadastros duplicados conforme o critério de identificação que vier a ser definido.
- Informações de contato devem ser tratadas de acordo com os requisitos de proteção de dados.

### 5.3 Inscrição

Representa a participação de um jogador em determinado campeonato.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única da inscrição. |
| campeonato_id | Referência | Campeonato correspondente. |
| jogador_id | Referência | Jogador inscrito. |
| status | Enumeração | Situação da inscrição. |
| inscrito_em | Data e hora | Momento em que a inscrição foi registrada. |

**Relacionamentos:**

- Cada inscrição pertence a um campeonato.
- Cada inscrição pertence a um jogador.
- Uma inscrição pode estar associada a várias participações em partidas.
- Uma inscrição pode integrar uma dupla eliminatória.
- Uma inscrição pode possuir um registro de classificação.

**Restrições:**

- Um jogador não deve possuir inscrições duplicadas no mesmo campeonato.
- Uma inscrição cancelada não deve ser considerada automaticamente na organização das partidas.
- O sistema deve preservar a relação entre a inscrição e os resultados já registrados, conforme as regras de alteração do campeonato.

A inscrição é importante porque um mesmo jogador pode participar de vários campeonatos, apresentando resultados diferentes em cada um deles.

### 5.4 Etapa

Representa uma fase do campeonato.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única da etapa. |
| campeonato_id | Referência | Campeonato ao qual pertence. |
| nome | Texto | Nome da etapa. |
| tipo | Enumeração | Classificatória, semifinal ou final, por exemplo. |
| ordem | Número inteiro | Ordem de execução. |
| status | Enumeração | Situação da etapa. |

**Relacionamentos:**

- Cada etapa pertence a um campeonato.
- Uma etapa pode conter várias partidas.

**Observações:**

A entidade permite organizar as partidas por fase sem precisar criar uma estrutura completamente diferente para cada tipo de etapa.

A etapa classificatória e a etapa eliminatória possuem características diferentes, mas compartilham a necessidade de registrar partidas e resultados.

### 5.5 Partida

Representa um confronto realizado durante o campeonato.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única da partida. |
| etapa_id | Referência | Etapa à qual pertence. |
| numero | Número inteiro | Identificação ou ordem da partida dentro da etapa. |
| status | Enumeração | Situação da partida. |
| realizada_em | Data e hora | Momento de realização, quando registrado. |

**Relacionamentos:**

- Cada partida pertence a uma etapa.
- Uma partida possui participações de jogadores.
- Uma partida pode possuir um resultado registrado.

**Restrições:**

- Uma partida deve pertencer a uma etapa válida.
- O número da partida deve ser identificável dentro de sua etapa.
- Uma partida não deve ser considerada concluída sem um resultado válido.

### 5.6 Participação na partida

Representa a presença de um jogador em uma partida e identifica a qual lado ele pertence.

Essa entidade é especialmente importante para o formato Reizinho.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única do registro. |
| partida_id | Referência | Partida correspondente. |
| inscricao_id | Referência | Inscrição do jogador no campeonato. |
| lado | Enumeração | Lado A ou lado B da partida. |

**Relacionamentos:**

- Cada participação pertence a uma partida.
- Cada participação está associada a uma inscrição.

**Restrições:**

- Um jogador não pode aparecer duas vezes na mesma partida.
- Os participantes de uma partida devem pertencer ao campeonato correspondente.
- A quantidade de participantes e sua distribuição entre os lados devem respeitar as regras da modalidade.
- A participação deve preservar a composição das duplas no momento da partida.

**Exemplo conceitual:**

| Partida | Jogador | Lado |
|---|---|---|
| 1 | Jogador A | A |
| 1 | Jogador B | A |
| 1 | Jogador C | B |
| 1 | Jogador D | B |
| 2 | Jogador A | A |
| 2 | Jogador E | A |
| 2 | Jogador B | B |
| 2 | Jogador F | B |

Nesse exemplo, os jogadores A e B participam de partidas diferentes e podem formar duplas com pessoas diferentes.

Não é necessário cadastrar cada dupla rotativa como uma equipe permanente. A composição fica registrada diretamente nas participações de cada partida.

### 5.7 Resultado

Representa o resultado de uma partida.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única do resultado. |
| partida_id | Referência | Partida correspondente. |
| pontos_lado_a | Número inteiro | Pontuação do lado A. |
| pontos_lado_b | Número inteiro | Pontuação do lado B. |
| registrado_em | Data e hora | Momento do registro. |
| atualizado_em | Data e hora | Última atualização. |

**Relacionamentos:**

- Cada resultado pertence a uma partida.
- Uma partida possui, no máximo, um resultado vigente.

**Restrições:**

- Os pontos devem ser valores válidos.
- O resultado deve respeitar as regras de pontuação da competição.
- A partida não pode possuir resultados contraditórios.
- Uma correção deve atualizar os dados derivados afetados.

A existência de um registro de resultado separado da partida permite distinguir uma partida agendada ou pendente de uma partida com resultado efetivamente registrado.

### 5.8 Dupla eliminatória

Representa uma dupla formada para disputar a etapa eliminatória.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única da dupla. |
| campeonato_id | Referência | Campeonato correspondente. |
| identificacao | Número ou texto | Identificação da dupla no campeonato. |
| status | Enumeração | Situação da dupla. |

**Relacionamentos:**

- Cada dupla pertence a um campeonato.
- Uma dupla possui integrantes.
- Uma dupla pode ser associada a partidas da etapa eliminatória por meio das participações correspondentes.

**Restrições:**

- A dupla deve possuir a quantidade de integrantes estabelecida pelas regras.
- Um jogador não deve integrar duas duplas simultaneamente na mesma etapa eliminatória.
- Os integrantes devem estar inscritos no campeonato.
- A dupla deve ser formada somente após a conclusão da classificação, conforme as regras de negócio.

### 5.9 Integrante da dupla

Relaciona os jogadores às duplas eliminatórias.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única do relacionamento. |
| dupla_id | Referência | Dupla correspondente. |
| inscricao_id | Referência | Inscrição do jogador. |

**Relacionamentos:**

- Cada integrante pertence a uma dupla.
- Cada integrante corresponde a uma inscrição.

Essa entidade permite armazenar a composição das duplas eliminatórias sem confundir essas equipes com as duplas temporárias da etapa classificatória.

### 5.10 Classificação

Representa os dados consolidados da classificação individual.

**Atributos:**

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação única do registro. |
| campeonato_id | Referência | Campeonato correspondente. |
| inscricao_id | Referência | Participante classificado. |
| vitorias | Número inteiro | Quantidade de partidas vencidas. |
| saldo_pontos | Número inteiro | Saldo de pontos acumulado. |
| posicao | Número inteiro | Posição na classificação. |
| calculado_em | Data e hora | Momento do cálculo. |

**Relacionamentos:**

- Cada registro pertence a um campeonato.
- Cada registro corresponde a uma inscrição.

**Restrições:**

- Deve existir no máximo um registro vigente de classificação por inscrição em cada campeonato.
- A classificação deve ser derivada dos resultados válidos.
- A ordenação deve seguir os critérios definidos nas regras de negócio.
- A classificação deve ser recalculada quando um resultado relevante for alterado.

**Importante:** essa entidade pode ser implementada como uma estrutura persistida ou como uma consulta calculada. A decisão depende da arquitetura e dos requisitos de desempenho.

## 6. Relacionamentos e cardinalidades

| Relacionamento | Cardinalidade | Descrição |
|---|---|---|
| Campeonato — Inscrição | 1:N | Um campeonato possui várias inscrições. |
| Jogador — Inscrição | 1:N | Um jogador pode participar de vários campeonatos. |
| Campeonato — Etapa | 1:N | Um campeonato possui várias etapas. |
| Etapa — Partida | 1:N | Uma etapa possui várias partidas. |
| Partida — Participação | 1:N | Uma partida possui vários participantes. |
| Inscrição — Participação | 1:N | Uma inscrição pode aparecer em várias partidas. |
| Partida — Resultado | 1:0..1 | Uma partida pode possuir um resultado vigente. |
| Campeonato — Dupla eliminatória | 1:N | Um campeonato possui duplas eliminatórias. |
| Dupla — Integrante | 1:N | Uma dupla possui integrantes. |
| Inscrição — Integrante | 1:N | Uma inscrição pode integrar duplas em diferentes contextos ou campeonatos. |
| Campeonato — Classificação | 1:N | Um campeonato possui registros de classificação. |
| Inscrição — Classificação | 1:0..1 | Uma inscrição possui, no máximo, um registro vigente por campeonato. |

## 7. Regras de integridade dos dados

A implementação deve garantir que os dados armazenados sejam consistentes.

### 7.1 Integridade referencial

- Uma inscrição não pode apontar para um jogador inexistente.
- Uma inscrição não pode apontar para um campeonato inexistente.
- Uma partida não pode apontar para uma etapa inexistente.
- Uma participação não pode apontar para uma partida ou inscrição inexistente.
- Um resultado não pode apontar para uma partida inexistente.
- Uma dupla não pode apontar para um campeonato inexistente.
- Um integrante não pode apontar para uma dupla ou inscrição inexistente.

### 7.2 Integridade das inscrições

- Não permitir inscrições duplicadas do mesmo jogador no mesmo campeonato.
- Não permitir novas inscrições após o encerramento, salvo se uma regra específica autorizar.
- Não considerar inscrições canceladas na geração de partidas.

### 7.3 Integridade das partidas

- Não permitir que o mesmo jogador participe duas vezes da mesma partida.
- Não permitir participantes de campeonatos diferentes na mesma partida.
- Não permitir resultados sem uma partida correspondente.
- Validar a quantidade de participantes e a distribuição dos lados.

### 7.4 Integridade da classificação

- A classificação deve considerar apenas resultados válidos.
- Uma partida corrigida deve refletir seus efeitos na classificação.
- A classificação definitiva não deve ser gerada enquanto existirem partidas obrigatórias pendentes.
- Empates devem ser tratados conforme os critérios definidos nas regras de negócio.

### 7.5 Integridade das duplas eliminatórias

- Cada dupla deve possuir a quantidade correta de integrantes.
- Os integrantes devem pertencer ao mesmo campeonato.
- Um participante não deve integrar duas duplas da mesma etapa eliminatória.
- As duplas devem ser compatíveis com os participantes classificados.

## 8. Dados calculados e dados armazenados

É importante diferenciar informações registradas diretamente pelo sistema daquelas que podem ser obtidas por cálculo.

| Informação | Origem | Observação |
|---|---|---|
| Nome do jogador | Cadastro | Informação armazenada. |
| Inscrição | Operação administrativa | Informação armazenada. |
| Partidas | Organização do campeonato | Informação armazenada. |
| Participantes de cada partida | Organização do campeonato | Informação armazenada. |
| Pontuação da partida | Registro do resultado | Informação armazenada. |
| Vitórias | Resultados | Informação calculada. |
| Saldo de pontos | Resultados | Informação calculada. |
| Posição na classificação | Critérios de ordenação | Informação calculada. |
| Duplas eliminatórias | Classificação e regra de formação | Informação armazenada. |
| Campeão | Resultado da final | Informação derivada do resultado registrado. |

A implementação deve evitar armazenar informações redundantes sem uma justificativa.

Quando dados calculados forem persistidos, deve existir um mecanismo confiável de atualização ou reconstrução.

## 9. Exemplo de funcionamento da modelagem

Considere um campeonato fictício com quatro participantes:

- Jogador A.
- Jogador B.
- Jogador C.
- Jogador D.

Na primeira partida, A e B formam um lado, enquanto C e D formam o outro.

Na segunda partida, as duplas podem mudar conforme a regra de rotação.

A estrutura permite registrar cada partida de forma independente:

**Partida 1**

| Jogador | Lado |
|---|---|
| A | A |
| B | A |
| C | B |
| D | B |

**Partida 2**

| Jogador | Lado |
|---|---|
| A | A |
| C | A |
| B | B |
| D | B |

Cada resultado é registrado para sua respectiva partida.

Posteriormente, o sistema consulta todas as partidas das quais cada jogador participou e calcula sua classificação individual.

Assim, o desempenho de A, B, C e D pode ser consolidado sem depender de uma dupla fixa durante a etapa classificatória.

Na etapa eliminatória, os participantes classificados são associados a duplas próprias, utilizando as entidades `Dupla eliminatória` e `Integrante da dupla`.

## 10. Histórico e auditoria

A modelagem inicial armazena o resultado vigente de cada partida.

Entretanto, a correção de resultados pode exigir rastreabilidade.

Uma possível evolução é criar uma entidade de histórico de alterações.

### Histórico de resultado

| Atributo | Tipo conceitual | Descrição |
|---|---|---|
| id | Identificador | Identificação do registro. |
| resultado_id | Referência | Resultado alterado. |
| valor_anterior | Estrutura | Pontuação anterior. |
| valor_novo | Estrutura | Pontuação atualizada. |
| alterado_em | Data e hora | Momento da alteração. |
| administrador_id | Referência | Usuário responsável pela alteração. |
| justificativa | Texto | Motivo da correção, se exigido. |

Essa entidade é uma proposta e depende da definição de autenticação, permissões administrativas e requisitos de auditoria.

## 11. Decisões ainda pendentes

A modelagem apresentada depende da confirmação de algumas regras e decisões:

1. **Identificação de jogadores:** definir quais dados serão utilizados para evitar cadastros duplicados.
2. **Contato dos participantes:** definir se telefone ou outra informação será armazenada.
3. **Organização classificatória:** confirmar se haverá grupos, distribuição geral ou outro modelo.
4. **Rotação das duplas:** definir a regra exata para gerar as partidas e as parcerias.
5. **Pontuação:** definir os limites e critérios de validação dos resultados.
6. **Classificação:** confirmar todos os critérios de ordenação e desempate.
7. **Classificados:** definir precisamente como os participantes avançam para a etapa eliminatória.
8. **Duplas eliminatórias:** confirmar a regra de formação e a quantidade de integrantes.
9. **Correções:** definir quem poderá alterar resultados e se será necessário armazenar justificativas.
10. **Histórico:** definir por quanto tempo os dados dos campeonatos serão mantidos.

Essas decisões devem ser registradas nos documentos correspondentes antes da implementação definitiva.

## 12. Relação com os demais documentos

Esta modelagem utiliza como referência:

- `01-visao-do-produto.md`: propósito do sistema.
- `02-regras-de-negocio.md`: regras que determinam o funcionamento do campeonato.
- `03-requisitos-funcionais.md`: funcionalidades que precisam ser suportadas.
- `04-requisitos-nao-funcionais.md`: requisitos de qualidade e integridade.
- `05-atores-e-casos-de-uso.md`: atores e operações disponíveis.
- `06-fluxos-do-sistema.md`: sequência de execução dos processos.

Os próximos documentos aprofundarão a arquitetura e as decisões necessárias para transformar essa estrutura conceitual em uma aplicação funcional.

---

**Fim do documento 07 — Modelagem de Dados.**
