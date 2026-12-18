# Liga de Beach Tennis

Sistema web para gerenciamento de uma liga de Beach Tennis, baseado no formato **Reizinho**.

O projeto tem como objetivo digitalizar e organizar as etapas da competição, desde a inscrição dos participantes até a apuração dos resultados e a definição das duplas que avançam para as fases eliminatórias.

> **Status:** Em planejamento e levantamento de requisitos.  
> **Versão:** 0.1.0

## Sobre o projeto

Atualmente, a organização da liga depende de mensagens em grupos de WhatsApp, sorteios, ajustes manuais e registros de resultados. Esse processo pode dificultar o acompanhamento das partidas, a atualização das estatísticas e a classificação dos participantes.

A proposta é desenvolver uma aplicação web que centralize essas atividades, automatize os cálculos e facilite o trabalho da administração da liga.

O sistema será desenvolvido a partir das regras reais da competição, respeitando o formato Reizinho e suas particularidades.

## Objetivos

- Centralizar o gerenciamento das edições da liga.
- Organizar as inscrições e os participantes.
- Automatizar a formação dos grupos e o sorteio das duplas.
- Registrar os resultados das partidas.
- Calcular automaticamente as estatísticas individuais.
- Gerar classificações e definir os classificados para as fases eliminatórias.
- Disponibilizar informações da competição de maneira clara e acessível.

## Como funciona a competição

O funcionamento geral da liga segue estas etapas:

### 1. Inscrições

A administração abre as inscrições para uma edição da liga. Os interessados manifestam interesse em participar, e os participantes são registrados no sistema.

A quantidade de jogadores costuma ser de 16, mas o formato pode ser ajustado conforme o número de inscritos.

### 2. Formação dos grupos

Os participantes são distribuídos em grupos, normalmente com quatro jogadores.

A distribuição pode ser ajustada pela administração em caso de ausências ou alterações na lista de participantes.

### 3. Fase de grupos — Reizinho

Dentro de cada grupo, os jogadores disputam partidas em duplas rotativas.

Em um grupo de quatro participantes, cada jogador normalmente:

- Disputa três partidas.
- Forma dupla com cada um dos outros participantes uma vez.
- Tem suas estatísticas individuais contabilizadas.

Embora as partidas sejam disputadas em duplas, a classificação é individual.

### 4. Classificação individual

O desempenho de cada participante é calculado a partir de suas partidas.

Os principais critérios de classificação são:

1. Número de vitórias.
2. Saldo de pontos.

O saldo de pontos é calculado pela diferença entre os pontos feitos e os pontos sofridos:

`Saldo = Pontos feitos - Pontos sofridos`

### 5. Formação das duplas eliminatórias

Após a fase de grupos, os participantes classificados são combinados para formar duplas fixas.

A regra geral prevê:

- Os quatro primeiros colocados dos grupos são comparados e ordenados pelo desempenho.
- O melhor primeiro colocado forma dupla com o terceiro melhor primeiro colocado.
- O segundo melhor primeiro colocado forma dupla com o quarto melhor primeiro colocado.
- Os dois melhores segundos colocados são combinados com os dois melhores terceiros colocados, respeitando a ordem de classificação.

### 6. Fase eliminatória

As quatro duplas formadas disputam duas semifinais. As vencedoras avançam para a final, que define a dupla campeã.

**Observação:** O chaveamento exato das semifinais e alguns detalhes das regras ainda serão formalizados com a administração da liga.

## Funcionalidades previstas

- [ ] Cadastro e gerenciamento de participantes.
- [ ] Criação e gerenciamento de edições da liga.
- [ ] Controle de inscrições.
- [ ] Formação automática dos grupos.
- [ ] Sorteio e rotação de duplas.
- [ ] Ajuste manual dos grupos pela administração.
- [ ] Registro dos resultados das partidas.
- [ ] Cálculo automático das estatísticas individuais.
- [ ] Classificação dos participantes.
- [ ] Formação automática das duplas eliminatórias.
- [ ] Geração do chaveamento das semifinais e da final.
- [ ] Consulta ao histórico de edições e resultados.
- [ ] Interface responsiva para computadores e celulares.

## Perfis de acesso

Inicialmente, o sistema prevê dois contextos de utilização:

**Administrador**
- Gerenciar edições.
- Registrar e organizar participantes.
- Ajustar grupos.
- Registrar e alterar resultados.
- Gerenciar as etapas da competição.

**Participante**
- Consultar informações da liga.
- Acompanhar grupos, partidas e resultados.
- Consultar estatísticas e classificações.

As permissões e a necessidade de autenticação dos participantes ainda serão definidas.

## Documentação

A documentação do projeto será mantida no diretório `docs/`, acompanhando as etapas de engenharia de software.

| Documento | Descrição |
|---|---|
| `01-visao-do-produto.md` | Apresentação, objetivos e escopo do sistema. |
| `02-regras-de-negocio.md` | Regras que determinam o funcionamento da liga. |
| `03-requisitos-funcionais.md` | Funcionalidades que o sistema deverá oferecer. |
| `04-requisitos-nao-funcionais.md` | Requisitos de qualidade, segurança e desempenho. |
| `05-atores-e-casos-de-uso.md` | Usuários e suas interações com o sistema. |
| `06-fluxos-do-sistema.md` | Fluxos das principais operações. |
| `07-modelagem-de-dados.md` | Estrutura e relacionamentos dos dados. |
| `08-arquitetura.md` | Organização técnica da aplicação. |
| `09-prototipos.md` | Protótipos e decisões de interface. |
| `10-plano-de-testes.md` | Estratégia de validação e testes. |
| `11-decisoes-tecnicas.md` | Registro das decisões técnicas do projeto. |

Os documentos serão elaborados progressivamente, conforme as regras forem levantadas e validadas.

## Tecnologias

A stack tecnológica ainda será definida durante a etapa de arquitetura.

A escolha deverá considerar:

- Custo inicial zero, sempre que viável.
- Possibilidade de utilização de serviços gratuitos.
- Facilidade de manutenção e evolução.
- Segurança e confiabilidade.
- Boa experiência em dispositivos móveis.
- Ferramentas modernas de desenvolvimento assistido por inteligência artificial.

## Desenvolvimento

O projeto será desenvolvido de forma incremental, com apoio de ferramentas de inteligência artificial.

A IA será utilizada para auxiliar na análise de requisitos, planejamento, implementação, documentação e testes. Entretanto, as decisões sobre o funcionamento do sistema deverão ser compreendidas e validadas durante o desenvolvimento.

O fluxo de trabalho previsto é:

1. Levantamento e documentação dos requisitos.
2. Modelagem das regras e dos dados.
3. Definição da arquitetura.
4. Prototipação das interfaces.
5. Implementação incremental.
6. Testes e validação.
7. Implantação e manutenção.

## Princípios do projeto

- **Fidelidade às regras:** o sistema deve representar corretamente o funcionamento da liga.
- **Automação:** cálculos e processos repetitivos devem ser automatizados.
- **Transparência:** os critérios de classificação devem ser claros e verificáveis.
- **Simplicidade:** a utilização deve ser intuitiva, especialmente em celulares.
- **Confiabilidade:** resultados e estatísticas devem ser consistentes.
- **Evolução:** a arquitetura deve permitir novas funcionalidades sem comprometer o funcionamento existente.

## Estrutura

````
liga-beach-tennis/
│
├── docs/
│   ├── 01-visao-do-produto.md
│   ├── 02-regras-de-negocio.md
│   ├── 03-requisitos-funcionais.md
│   ├── 04-requisitos-nao-funcionais.md
│   ├── 05-atores-e-casos-de-uso.md
│   ├── 06-fluxos-do-sistema.md
│   ├── 07-modelagem-de-dados.md
│   ├── 08-arquitetura.md
│   ├── 09-prototipos.md
│   ├── 10-plano-de-testes.md
│   └── 11-decisoes-tecnicas.md
│
├── src/
├── tests/
│
├── AGENTS.md
├── README.md
└── CHANGELOG.md
````

## Licença

A licença do projeto será definida futuramente.
