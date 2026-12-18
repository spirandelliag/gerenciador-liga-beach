# 08 — Arquitetura do Sistema

**Projeto:** Liga Beach Tennis  
**Arquivo:** `docs/08-arquitetura.md`  
**Versão:** 1.0  
**Status:** Em revisão

---

## 1. Objetivo

Este documento apresenta a arquitetura proposta para o sistema Liga Beach Tennis.

A arquitetura define como a aplicação será organizada, quais serão seus principais componentes, quais responsabilidades cada parte deverá assumir e como ocorrerá a comunicação entre elas.

O objetivo é estabelecer uma estrutura que facilite:

- O desenvolvimento e a manutenção do sistema.
- A separação das responsabilidades.
- A integridade das informações.
- A implementação das regras de negócio.
- A realização de testes.
- A evolução futura da aplicação.

Este documento descreve a arquitetura em nível lógico. A seleção de linguagens, frameworks, bibliotecas, banco de dados e serviços de hospedagem será documentada em `11-decisoes-tecnicas.md`.

## 2. Visão arquitetural

O Liga Beach Tennis será desenvolvido como uma aplicação web, permitindo que administradores gerenciem campeonatos e que participantes consultem as informações por meio de um navegador.

A arquitetura será organizada em três grandes partes:

1. **Frontend:** interface utilizada pelos administradores e participantes.
2. **Backend:** responsável pelas regras de negócio, validações e processamento das operações.
3. **Banco de dados:** responsável pelo armazenamento persistente das informações.

O frontend não deverá executar diretamente operações sobre o banco de dados. Toda operação que altera ou consulta informações protegidas deverá passar pelo backend.

### 2.1 Diagrama geral

```mermaid
flowchart TD
    A[Administrador] --> B[Frontend Web]
    C[Participante] --> B

    B -->|Requisições| D[Backend]
    D --> E[Camada de API]
    E --> F[Camada de Aplicação]
    F --> G[Regras de Negócio]
    G --> H[Camada de Persistência]
    H --> I[(Banco de Dados)]

    I --> H
    H --> F
    F --> E
    E -->|Respostas| B
```

## 3. Componentes da arquitetura

### 3.1 Frontend

O frontend corresponde à interface visual do sistema.

Será responsável por apresentar informações, receber interações dos usuários e enviar solicitações ao backend.

**Principais responsabilidades:**

- Apresentar a página inicial.
- Exibir os campeonatos disponíveis.
- Apresentar informações de cada campeonato.
- Permitir o gerenciamento administrativo.
- Exibir participantes e inscrições.
- Apresentar partidas e resultados.
- Exibir a classificação individual.
- Apresentar as duplas eliminatórias.
- Exibir semifinais, final e campeão.
- Informar erros e confirmações das operações.

O frontend deverá organizar as informações de maneira clara, priorizando a facilidade de uso em computadores e dispositivos móveis.

**O frontend não deverá:**

- Ser responsável pela definição das regras de classificação.
- Determinar sozinho se uma partida pode ser encerrada.
- Calcular resultados definitivos sem validação do backend.
- Alterar diretamente os dados persistidos.
- Controlar permissões apenas por meio da interface.

As validações visuais podem ser realizadas no frontend para melhorar a experiência, mas as validações importantes devem ser repetidas no backend.

### 3.2 Backend

O backend será responsável pelo processamento das operações e pela aplicação das regras de negócio.

Receberá as requisições do frontend, verificará os dados, executará as operações necessárias e retornará as respostas.

**Principais responsabilidades:**

- Gerenciar campeonatos.
- Gerenciar jogadores e inscrições.
- Organizar participantes.
- Gerar partidas classificatórias.
- Aplicar regras de rotação das duplas.
- Registrar e corrigir resultados.
- Calcular a classificação individual.
- Identificar os classificados.
- Formar as duplas eliminatórias.
- Gerar os confrontos eliminatórios.
- Determinar o campeão.
- Controlar as permissões administrativas.
- Garantir a integridade das operações.

O backend deverá concentrar as regras de negócio para que elas sejam aplicadas de maneira consistente, independentemente da interface utilizada.

### 3.3 Banco de dados

O banco de dados será responsável por armazenar as informações necessárias ao funcionamento do sistema.

Deverá preservar os relacionamentos entre campeonatos, jogadores, inscrições, partidas, resultados e classificações.

**Principais informações armazenadas:**

- Dados dos campeonatos.
- Dados dos jogadores.
- Inscrições.
- Etapas.
- Partidas.
- Participações dos jogadores nas partidas.
- Resultados.
- Duplas eliminatórias.
- Integrantes das duplas.
- Classificações.
- Informações administrativas necessárias à aplicação.

O banco deverá garantir integridade referencial e evitar registros inconsistentes.

A estrutura lógica das informações está descrita em `07-modelagem-de-dados.md`.

## 4. Organização interna do backend

O backend deverá ser organizado em módulos de responsabilidade bem definida.

Essa separação facilita a manutenção e evita que todas as funcionalidades fiquem concentradas em uma única parte da aplicação.

### 4.1 Módulo de campeonatos

Responsável pelo gerenciamento dos campeonatos.

**Operações:**

- Criar campeonato.
- Consultar campeonato.
- Editar informações.
- Atualizar situação.
- Listar campeonatos.
- Consultar histórico.

### 4.2 Módulo de jogadores

Responsável pelo gerenciamento dos participantes.

**Operações:**

- Cadastrar jogador.
- Consultar jogador.
- Editar informações.
- Remover ou desativar cadastro, conforme as regras definidas.

### 4.3 Módulo de inscrições

Responsável por controlar a participação dos jogadores nos campeonatos.

**Operações:**

- Registrar inscrição.
- Consultar inscritos.
- Cancelar inscrição.
- Encerrar inscrições.
- Validar participantes.

### 4.4 Módulo de organização

Responsável por organizar os participantes para a etapa classificatória.

**Operações:**

- Consultar participantes inscritos.
- Validar quantidade de participantes.
- Executar o método de organização definido.
- Gerar a distribuição.
- Permitir a conferência da organização.

### 4.5 Módulo de partidas

Responsável pelo gerenciamento das partidas.

**Operações:**

- Gerar partidas.
- Consultar programação.
- Identificar participantes.
- Registrar resultados.
- Corrigir resultados.
- Atualizar situação das partidas.

Esse módulo deverá preservar a composição das duplas de cada partida, permitindo a rotação dos parceiros durante a etapa classificatória.

### 4.6 Módulo de classificação

Responsável pelo processamento do desempenho individual.

**Operações:**

- Consultar resultados válidos.
- Calcular vitórias.
- Calcular saldo de pontos.
- Aplicar critérios de desempate.
- Ordenar participantes.
- Atualizar classificação.
- Identificar classificados.

O cálculo deverá ser centralizado no backend, evitando implementações diferentes da mesma regra em diferentes partes do sistema.

### 4.7 Módulo de eliminatórias

Responsável pela organização da etapa eliminatória.

**Operações:**

- Identificar participantes classificados.
- Formar duplas eliminatórias.
- Gerar semifinais.
- Identificar vencedores.
- Gerar final.
- Registrar resultado da final.
- Identificar a dupla campeã.

### 4.8 Módulo de consulta

Responsável por disponibilizar as informações do campeonato.

**Operações:**

- Consultar dados gerais.
- Consultar participantes.
- Consultar partidas.
- Consultar resultados.
- Consultar classificação.
- Consultar duplas.
- Consultar eliminatórias.
- Consultar histórico.

Esse módulo deverá disponibilizar somente as informações permitidas para cada tipo de usuário.

## 5. Separação em camadas

Além da divisão por módulos funcionais, o backend deverá manter uma separação entre responsabilidades técnicas.

A organização proposta considera quatro camadas.

### 5.1 Camada de apresentação ou API

Responsável por receber as requisições e devolver respostas.

Suas responsabilidades incluem:

- Receber dados enviados pelo frontend.
- Validar a estrutura das requisições.
- Identificar o usuário e suas permissões.
- Encaminhar operações para a camada de aplicação.
- Padronizar respostas e erros.

Essa camada não deve conter regras complexas de negócio.

### 5.2 Camada de aplicação

Responsável por coordenar os casos de uso.

Exemplos:

- Criar campeonato.
- Inscrever jogador.
- Gerar partidas.
- Registrar resultado.
- Calcular classificação.
- Formar duplas.
- Finalizar campeonato.

Cada operação deverá coordenar os módulos necessários para executar uma funcionalidade completa.

### 5.3 Camada de domínio

Responsável por representar as regras e conceitos centrais do campeonato.

Deverá conter as regras relacionadas a:

- Campeonatos.
- Inscrições.
- Etapas.
- Partidas.
- Resultados.
- Participações.
- Classificações.
- Duplas.

As regras de negócio não devem depender diretamente de detalhes da interface ou da tecnologia utilizada para armazenar os dados.

### 5.4 Camada de persistência

Responsável pela comunicação com o banco de dados.

Suas responsabilidades incluem:

- Salvar informações.
- Consultar registros.
- Atualizar dados.
- Remover registros quando permitido.
- Preservar relacionamentos.
- Executar operações transacionais.

A camada de domínio e a camada de aplicação não devem depender de consultas específicas espalhadas pelo código.

### 5.5 Diagrama das camadas

```mermaid
flowchart TD
    A[Frontend Web] --> B[API / Apresentação]
    B --> C[Aplicação / Casos de Uso]
    C --> D[Domínio / Regras de Negócio]
    C --> E[Persistência]
    E --> F[(Banco de Dados)]

    D --> C
    F --> E
    C --> B
    B --> A
```

## 6. Comunicação entre os componentes

A comunicação entre frontend e backend ocorrerá por meio de uma interface de API.

O frontend enviará requisições para executar operações ou consultar informações. O backend processará essas requisições e retornará os resultados.

A API deverá seguir um padrão consistente para:

- Endereçamento dos recursos.
- Métodos de operação.
- Formato dos dados.
- Validação de entrada.
- Respostas de sucesso.
- Respostas de erro.
- Controle de acesso.

A escolha do protocolo, formato de comunicação e convenções definitivas será documentada no Documento 11.

### 6.1 Exemplo de comunicação

Considere o registro de um resultado.

1. O administrador acessa uma partida.
2. O frontend apresenta os campos de pontuação.
3. O administrador informa o resultado.
4. O frontend envia os dados ao backend.
5. O backend verifica a autorização.
6. O backend valida o resultado conforme as regras da competição.
7. O backend registra o resultado.
8. O backend atualiza a classificação afetada.
9. O backend retorna uma resposta.
10. O frontend apresenta a confirmação e os dados atualizados.

```mermaid
sequenceDiagram
    actor Admin as Administrador
    participant Front as Frontend
    participant API as Backend / API
    participant Dom as Regras de Negócio
    participant DB as Banco de Dados

    Admin->>Front: Informa resultado
    Front->>API: Envia resultado
    API->>API: Verifica autorização
    API->>Dom: Validar resultado
    Dom-->>API: Resultado válido
    API->>DB: Salvar resultado
    DB-->>API: Confirmação
    API->>Dom: Atualizar classificação
    Dom->>DB: Consultar resultados
    DB-->>Dom: Dados das partidas
    Dom->>DB: Persistir classificação, se aplicável
    API-->>Front: Retornar operação concluída
    Front-->>Admin: Exibir resultado atualizado
```

A sequência é conceitual. A estratégia exata de atualização da classificação e persistência deverá ser definida na implementação.

## 7. Organização dos módulos e dependências

Os módulos deverão possuir responsabilidades delimitadas e comunicar-se por operações bem definidas.

A organização proposta é:

```mermaid
flowchart TD
    A[Campeonatos] --> B[Inscrições]
    B --> C[Organização]
    C --> D[Partidas]
    D --> E[Resultados]
    E --> F[Classificação]
    F --> G[Eliminatórias]

    H[Jogadores] --> B
    H --> D
    H --> F
    H --> G

    I[Consulta] --> A
    I --> H
    I --> B
    I --> D
    I --> E
    I --> F
    I --> G
```

A representação demonstra as dependências funcionais, não uma ordem obrigatória de execução de todas as operações.

O módulo de consulta deverá utilizar os dados disponibilizados pelos demais módulos, sem duplicar as regras de negócio.

## 8. Fluxos arquiteturais importantes

### 8.1 Geração de partidas classificatórias

A geração das partidas é uma operação que envolve diferentes partes do sistema.

O backend deverá:

1. Consultar as inscrições válidas.
2. Verificar a quantidade de participantes.
3. Consultar as regras de organização.
4. Aplicar a lógica de rotação das duplas.
5. Gerar as partidas e suas participações.
6. Validar a programação.
7. Persistir os dados.
8. Retornar a programação ao frontend.

A operação deverá ser atômica sempre que possível: se a geração falhar, não deverá deixar partidas parcialmente cadastradas.

### 8.2 Cálculo da classificação

O cálculo deverá utilizar os resultados registrados como fonte dos dados.

O backend deverá:

1. Consultar as partidas classificatórias concluídas.
2. Consultar os resultados válidos.
3. Identificar os participantes de cada partida.
4. Determinar as vitórias individuais.
5. Calcular o saldo individual de pontos.
6. Aplicar os critérios de desempate.
7. Gerar a classificação.
8. Disponibilizar o resultado para consulta.

A lógica deverá permitir recalcular a classificação após uma correção de resultado.

### 8.3 Formação das duplas eliminatórias

O backend deverá:

1. Consultar a classificação definitiva.
2. Identificar os participantes classificados.
3. Aplicar a regra de formação das duplas.
4. Validar a composição.
5. Registrar as duplas.
6. Disponibilizar a composição para conferência.

A regra exata de formação deverá ser obtida de `02-regras-de-negocio.md`.

## 9. Segurança e controle de acesso

A arquitetura deverá considerar diferentes níveis de acesso.

### 9.1 Administrador

O administrador poderá executar operações de gerenciamento, conforme as permissões definidas.

Entre elas:

- Criar e editar campeonatos.
- Gerenciar jogadores e inscrições.
- Organizar partidas.
- Registrar resultados.
- Corrigir resultados.
- Gerenciar etapas eliminatórias.

### 9.2 Participante e visitante

A consulta pública deverá permitir acompanhar as informações disponibilizadas pelo campeonato.

Não se deve presumir que cada participante possua uma conta individual na versão inicial.

### 9.3 Requisitos arquiteturais de segurança

- Operações administrativas devem exigir autorização.
- A verificação de permissões deve ocorrer no backend.
- Informações sensíveis não devem ser expostas desnecessariamente.
- Entradas devem ser validadas.
- Credenciais devem ser protegidas.
- A comunicação deverá utilizar mecanismos adequados de proteção.
- Erros não devem revelar detalhes internos desnecessários.

A definição do mecanismo de autenticação será realizada no Documento 11.

## 10. Integridade e consistência

A arquitetura deverá impedir que operações incompletas ou inválidas comprometam os dados do campeonato.

Alguns exemplos:

### 10.1 Registro de resultados

O resultado e as atualizações diretamente dependentes dele devem ser tratados de maneira consistente.

Uma falha durante o processo não deverá deixar a partida com informações contraditórias.

### 10.2 Geração de partidas

A geração deverá impedir duplicações acidentais.

Se a operação for repetida, o sistema deverá verificar se a programação já existe e impedir a criação de partidas duplicadas sem uma operação explícita de substituição.

### 10.3 Classificação

A classificação deverá refletir os resultados válidos.

Sempre que um resultado for corrigido, o sistema deverá atualizar os dados derivados afetados.

### 10.4 Transações

Operações que alteram múltiplos registros relacionados deverão utilizar mecanismos de transação quando disponíveis.

Isso é especialmente importante para:

- Geração de partidas.
- Registro de resultados.
- Correção de resultados.
- Formação de duplas.
- Geração de confrontos eliminatórios.

## 11. Organização proposta do projeto

A estrutura de código deverá refletir a separação entre módulos e responsabilidades.

Uma possibilidade inicial de organização é:

```text
liga-beach-tennis/
│
├── docs/
│
├── src/
│   ├── frontend/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── styles/
│   │
│   ├── backend/
│   │   ├── api/
│   │   ├── application/
│   │   ├── domain/
│   │   ├── infrastructure/
│   │   └── modules/
│   │       ├── campeonatos/
│   │       ├── jogadores/
│   │       ├── inscricoes/
│   │       ├── organizacao/
│   │       ├── partidas/
│   │       ├── classificacao/
│   │       ├── eliminatorias/
│   │       └── consulta/
│   │
│   └── shared/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
├── AGENTS.md
├── README.md
└── CHANGELOG.md
```

Essa estrutura é uma proposta lógica, não uma exigência de implementação.

A organização definitiva dependerá das tecnologias selecionadas e poderá ser adaptada para evitar complexidade desnecessária.

## 12. Estratégia de implantação

O sistema deverá ser disponibilizado por meio de uma infraestrutura capaz de hospedar a aplicação e armazenar seus dados.

Em termos conceituais, a implantação envolve:

1. Disponibilização do frontend.
2. Execução do backend.
3. Configuração do banco de dados.
4. Configuração das variáveis de ambiente.
5. Configuração de acesso seguro.
6. Realização de backups.
7. Monitoramento básico do funcionamento.

O ambiente de desenvolvimento deverá ser separado do ambiente de produção sempre que a infraestrutura permitir.

A escolha do provedor, domínio, hospedagem e estratégia de implantação será registrada no Documento 11.

## 13. Testabilidade

A arquitetura deverá facilitar a realização de testes em diferentes níveis.

### 13.1 Testes unitários

Verificam partes isoladas do sistema.

Exemplos:

- Cálculo de vitórias.
- Cálculo do saldo de pontos.
- Ordenação da classificação.
- Formação de duplas.
- Validação de resultados.
- Regras de transição entre etapas.

### 13.2 Testes de integração

Verificam a comunicação entre diferentes componentes.

Exemplos:

- Cadastro de jogador e inscrição.
- Geração de partidas e persistência.
- Registro de resultado e atualização da classificação.
- Formação de duplas e geração das semifinais.

### 13.3 Testes ponta a ponta

Verificam o funcionamento do sistema a partir da interação do usuário.

Exemplos:

- Criar um campeonato.
- Inscrever participantes.
- Organizar a etapa classificatória.
- Registrar os resultados.
- Consultar a classificação.
- Realizar as eliminatórias.
- Consultar o campeão.

Os critérios completos de testes estão descritos em `10-plano-de-testes.md`.

## 14. Possibilidades de evolução

A arquitetura deverá permitir que o sistema evolua sem exigir uma reestruturação completa.

Possíveis evoluções:

- Gerenciamento de múltiplos campeonatos simultâneos.
- Histórico mais completo de desempenho dos jogadores.
- Diferentes formatos de competição.
- Novas regras de classificação.
- Painéis administrativos mais completos.
- Estatísticas e relatórios.
- Integrações externas, caso sejam necessárias.

Essas possibilidades não fazem parte automaticamente do escopo inicial. Sua implementação dependerá de requisitos futuros.

## 15. Decisões arquiteturais pendentes

As seguintes decisões ainda precisam ser tomadas:

1. Framework e linguagem do frontend.
2. Linguagem e framework do backend.
3. Tipo de banco de dados.
4. Modelo de comunicação entre frontend e backend.
5. Estratégia de autenticação administrativa.
6. Estratégia de autorização.
7. Organização definitiva dos módulos.
8. Estratégia de implantação e hospedagem.
9. Gerenciamento de variáveis de ambiente e segredos.
10. Estratégia de backup e recuperação.
11. Estratégia de logs e monitoramento.
12. Necessidade de armazenamento de arquivos.

Essas decisões serão consolidadas no documento `11-decisoes-tecnicas.md`.

## 16. Relação com os demais documentos

Este documento utiliza como referência:

- `01-visao-do-produto.md`: objetivos e propósito do sistema.
- `02-regras-de-negocio.md`: regras que devem ser implementadas.
- `03-requisitos-funcionais.md`: funcionalidades necessárias.
- `04-requisitos-nao-funcionais.md`: requisitos de qualidade.
- `05-atores-e-casos-de-uso.md`: atores e permissões.
- `06-fluxos-do-sistema.md`: sequência dos processos.
- `07-modelagem-de-dados.md`: entidades e relacionamentos.

A arquitetura orientará a implementação e deverá ser compatível com os requisitos e as regras documentadas.

---

**Fim do documento 08 — Arquitetura do Sistema.**
