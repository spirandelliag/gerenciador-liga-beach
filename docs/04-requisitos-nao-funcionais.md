# 04 — Requisitos Não Funcionais

**Projeto:** Liga Beach Tennis  
**Arquivo:** `docs/04-requisitos-nao-funcionais.md`  
**Versão:** 1.0  
**Status:** Em elaboração

---

## 1. Introdução

Este documento especifica os requisitos não funcionais do sistema Liga Beach Tennis.

Os requisitos não funcionais estabelecem critérios relacionados à qualidade, segurança, desempenho, confiabilidade e manutenção da aplicação.

Enquanto os requisitos funcionais descrevem o que o sistema deve fazer, os requisitos não funcionais definem como o sistema deverá se comportar durante sua utilização.

Os requisitos aqui estabelecidos deverão orientar as decisões de arquitetura, implementação e testes.

Este documento complementa:

- `01-visao-do-produto.md`
- `02-regras-de-negocio.md`
- `03-requisitos-funcionais.md`

## 2. Convenções

### 2.1. Identificação

Os requisitos não funcionais utilizam o prefixo `RNF`, seguido de um número sequencial.

Exemplos:

- RNF001 — Usabilidade.
- RNF002 — Responsividade.
- RNF003 — Desempenho.

### 2.2. Critérios de aceitação

Cada requisito deverá possuir condições verificáveis que permitam avaliar se o sistema atende ao padrão estabelecido.

Quando um requisito depender de infraestrutura, configuração ou ambiente externo, essas condições deverão ser consideradas durante sua validação.

## 3. Requisitos não funcionais

### 3.1. Usabilidade

**RNF001 — Interface intuitiva**

A aplicação deverá apresentar uma interface simples, organizada e intuitiva, permitindo que o administrador execute as operações do campeonato sem necessidade de conhecimentos técnicos.

Critérios de aceitação:

- As funcionalidades deverão possuir identificação clara.
- As operações deverão apresentar instruções compreensíveis.
- Os formulários deverão indicar os campos obrigatórios.
- As mensagens de erro deverão explicar o problema e, quando possível, como resolvê-lo.
- As ações importantes deverão possuir feedback visual.

**RNF002 — Consistência visual**

O sistema deverá manter um padrão visual consistente entre suas diferentes telas.

Critérios de aceitação:

- Utilizar padrões consistentes de cores, tipografia e espaçamento.
- Manter os mesmos padrões de navegação.
- Utilizar componentes visuais padronizados.
- Diferenciar visualmente ações principais, secundárias e destrutivas.

**RNF003 — Facilidade de operação**

As operações mais frequentes durante a realização de um campeonato deverão exigir o mínimo possível de etapas.

Critérios de aceitação:

- Permitir acesso rápido às partidas e seus resultados.
- Apresentar a classificação sem necessidade de cálculos manuais.
- Facilitar a localização dos participantes.
- Evitar repetição desnecessária de informações.

### 3.2. Responsividade e acessibilidade

**RNF004 — Interface responsiva**

A aplicação deverá adaptar sua apresentação a diferentes tamanhos de tela.

Critérios de aceitação:

- Funcionar em computadores, tablets e smartphones.
- Adaptar tabelas, listas, formulários e elementos de navegação.
- Evitar rolagem horizontal desnecessária.
- Manter as funcionalidades disponíveis em dispositivos móveis.
- Permitir a utilização em orientação vertical e horizontal quando aplicável.

**RNF005 — Acessibilidade**

A aplicação deverá seguir boas práticas de acessibilidade digital.

Critérios de aceitação:

- Utilizar contraste adequado entre texto e fundo.
- Disponibilizar identificação textual para campos e controles.
- Permitir navegação por teclado nas funcionalidades principais.
- Utilizar elementos semânticos apropriados.
- Não depender exclusivamente de cores para transmitir informações.
- Disponibilizar textos alternativos para imagens informativas.

Como referência, deverá ser considerada a WCAG 2.2, nível AA, buscando conformidade nas páginas e funcionalidades principais.

### 3.3. Desempenho

**RNF006 — Tempo de resposta**

O sistema deverá apresentar tempos de resposta adequados para as operações realizadas pelos usuários.

Critérios de aceitação:

- Em condições normais de utilização, pelo menos 95% das operações comuns de leitura e gravação deverão responder em até 2 segundos.
- Operações de processamento mais complexas deverão apresentar feedback visual enquanto estiverem em execução.
- A interface não deverá permanecer aparentemente congelada durante operações demoradas.

Os tempos deverão ser medidos considerando uma infraestrutura de referência e condições de rede documentadas.

**RNF007 — Eficiência dos cálculos**

Os cálculos relacionados à competição deverão ser executados de maneira eficiente.

Critérios de aceitação:

- A classificação deverá ser calculada automaticamente.
- O processamento deverá evitar operações redundantes.
- Os resultados deverão ser consistentes independentemente da ordem de consulta.
- A atualização da classificação deverá ocorrer sem exigir cálculos manuais do administrador.

### 3.4. Segurança

**RNF008 — Controle de acesso**

O sistema deverá proteger as operações administrativas contra acesso não autorizado.

Critérios de aceitação:

- Operações administrativas deverão exigir autorização.
- Usuários sem permissão não poderão modificar informações do campeonato.
- O sistema deverá validar as permissões antes de executar operações protegidas.
- A proteção deverá ser aplicada no servidor, não apenas na interface.

**RNF009 — Proteção de dados**

O sistema deverá proteger os dados armazenados e transmitidos.

Critérios de aceitação:

- Utilizar HTTPS em ambientes de produção.
- Não armazenar senhas em texto puro, caso exista autenticação por senha.
- Não expor credenciais ou informações sensíveis no código-fonte.
- Validar os dados recebidos antes de processá-los.
- Restringir o acesso às informações administrativas.

**RNF010 — Validação de entradas**

Todas as informações fornecidas pelos usuários deverão ser validadas.

Critérios de aceitação:

- Validar campos obrigatórios.
- Validar formatos e tipos de dados.
- Impedir valores incompatíveis com as operações.
- Tratar entradas inválidas sem comprometer a aplicação.
- Implementar proteção contra vulnerabilidades comuns de aplicações web.

**RNF011 — Privacidade e proteção de dados pessoais**

O sistema deverá respeitar os princípios da Lei Geral de Proteção de Dados Pessoais (LGPD).

Critérios de aceitação:

- Coletar somente informações necessárias ao funcionamento da aplicação.
- Restringir a exposição de informações pessoais.
- Definir critérios para armazenamento e exclusão de dados.
- Proteger informações pessoais contra acesso não autorizado.
- Disponibilizar informações claras sobre o tratamento dos dados quando aplicável.

### 3.5. Integridade e confiabilidade

**RNF012 — Integridade dos dados**

O sistema deverá garantir a consistência das informações armazenadas.

Critérios de aceitação:

- Impedir registros duplicados quando não forem permitidos.
- Validar relacionamentos entre entidades.
- Impedir resultados associados a partidas inexistentes.
- Preservar a integridade dos registros históricos.
- Garantir que operações relacionadas sejam concluídas integralmente ou revertidas quando necessário.

**RNF013 — Consistência da classificação**

As classificações deverão representar corretamente os resultados registrados.

Critérios de aceitação:

- Não permitir duplicação de pontuação.
- Considerar os resultados válidos da competição.
- Recalcular informações dependentes após alterações.
- Garantir que a mesma entrada produza a mesma classificação.
- Aplicar os critérios de desempate definidos nas regras de negócio.

**RNF014 — Confiabilidade das operações**

O sistema deverá tratar falhas durante operações importantes sem comprometer os dados existentes.

Critérios de aceitação:

- Informar quando uma operação não puder ser concluída.
- Evitar gravações parciais inconsistentes.
- Preservar informações previamente armazenadas.
- Permitir nova tentativa quando apropriado.
- Evitar duplicação de operações após falhas de comunicação.

### 3.6. Disponibilidade e recuperação

**RNF015 — Disponibilidade**

A aplicação deverá permanecer acessível durante a realização dos campeonatos, considerando as condições da infraestrutura de hospedagem.

Critérios de aceitação:

- Disponibilizar o sistema por meio de endereço web.
- Permitir acesso simultâneo por diferentes dispositivos.
- Tratar indisponibilidades temporárias de serviços externos.
- Apresentar mensagens adequadas quando o sistema estiver indisponível.

A meta de disponibilidade deverá ser definida conforme a infraestrutura e o modelo de hospedagem escolhidos.

**RNF016 — Cópias de segurança**

O sistema deverá possuir uma estratégia de cópias de segurança dos dados.

Critérios de aceitação:

- Permitir realizar backups do banco de dados.
- Documentar o procedimento de recuperação.
- Proteger os arquivos de backup contra acesso não autorizado.
- Definir uma periodicidade adequada de execução.
- Testar periodicamente a restauração dos dados.

**RNF017 — Recuperação de falhas**

O sistema deverá permitir recuperar os dados após falhas de infraestrutura ou perda de informações.

Critérios de aceitação:

- Possuir backups recuperáveis.
- Documentar o procedimento de restauração.
- Verificar a integridade dos dados restaurados.
- Evitar perda de informações além dos limites definidos na política de backup.

### 3.7. Compatibilidade

**RNF018 — Compatibilidade com navegadores**

A aplicação deverá funcionar nos principais navegadores modernos.

Critérios de aceitação:

- Suportar versões atuais do Google Chrome.
- Suportar versões atuais do Mozilla Firefox.
- Suportar versões atuais do Microsoft Edge.
- Suportar versões atuais do Safari.
- Manter as funcionalidades principais nos navegadores suportados.

**RNF019 — Compatibilidade com dispositivos**

A aplicação deverá funcionar em diferentes sistemas operacionais e dispositivos que possuam navegadores compatíveis.

Critérios de aceitação:

- Funcionar em Windows e Linux.
- Funcionar em dispositivos Android.
- Funcionar em dispositivos iOS.
- Não depender de recursos exclusivos de um sistema operacional.

### 3.8. Manutenibilidade

**RNF020 — Organização do código**

O código-fonte deverá possuir organização que facilite sua compreensão, manutenção e evolução.

Critérios de aceitação:

- Separar responsabilidades.
- Evitar duplicação desnecessária.
- Utilizar nomes claros para funções, variáveis e componentes.
- Organizar os arquivos de maneira coerente.
- Manter as regras de negócio independentes da interface.

**RNF021 — Documentação técnica**

O projeto deverá possuir documentação técnica atualizada.

Critérios de aceitação:

- Documentar decisões arquiteturais importantes.
- Manter os requisitos atualizados.
- Documentar procedimentos de instalação e execução.
- Registrar alterações relevantes.
- Documentar configurações necessárias para desenvolvimento e produção.

**RNF022 — Testabilidade**

O sistema deverá ser desenvolvido de maneira que permita testar suas funcionalidades e regras de negócio.

Critérios de aceitação:

- Permitir executar testes automatizados.
- Possuir testes para cálculos de classificação.
- Possuir testes para formação de duplas.
- Possuir testes para geração das fases eliminatórias.
- Permitir testar operações de persistência.
- Separar adequadamente as dependências externas da lógica de negócio.

### 3.9. Escalabilidade e evolução

**RNF023 — Evolução funcional**

A arquitetura deverá permitir adicionar novas funcionalidades sem exigir reestruturações desnecessárias do sistema.

Critérios de aceitação:

- Permitir adicionar novos módulos.
- Permitir evoluir as regras de competição.
- Permitir adicionar novos formatos de campeonato futuramente.
- Evitar dependências desnecessárias entre módulos.

**RNF024 — Suporte a múltiplos campeonatos**

O sistema deverá permitir manter vários campeonatos cadastrados e armazenados simultaneamente.

Critérios de aceitação:

- Manter os dados de cada campeonato separados.
- Impedir mistura de participantes, partidas e resultados entre campeonatos.
- Permitir consultar campeonatos anteriores.
- Preservar o histórico das competições finalizadas.

---

## 4. Resumo dos requisitos

| Categoria | Requisitos | Quantidade |
|---|---|---:|
| Usabilidade | RNF001–RNF003 | 3 |
| Responsividade e acessibilidade | RNF004–RNF005 | 2 |
| Desempenho | RNF006–RNF007 | 2 |
| Segurança | RNF008–RNF011 | 4 |
| Integridade e confiabilidade | RNF012–RNF014 | 3 |
| Disponibilidade e recuperação | RNF015–RNF017 | 3 |
| Compatibilidade | RNF018–RNF019 | 2 |
| Manutenibilidade | RNF020–RNF022 | 3 |
| Escalabilidade | RNF023–RNF024 | 2 |
| **Total** | **RNF001–RNF024** | **24** |

## 5. Diretrizes de implementação

A implementação deverá respeitar as seguintes diretrizes:

1. Os requisitos não funcionais deverão ser considerados desde o início do desenvolvimento.
2. A segurança não deverá depender exclusivamente de controles visuais na interface.
3. A integridade dos dados deverá ser garantida também na camada de persistência.
4. A aplicação deverá ser testada em dispositivos móveis e computadores.
5. Os critérios de desempenho deverão ser avaliados em condições documentadas.
6. Os testes automatizados deverão fazer parte do processo de desenvolvimento.
7. As decisões relacionadas à infraestrutura deverão considerar disponibilidade, custo e facilidade de manutenção.
8. As informações pessoais deverão ser tratadas de acordo com a legislação aplicável.
9. A documentação deverá acompanhar a evolução da implementação.

## 6. Dependências com outros documentos

| Documento | Relação |
|---|---|
| 01 — Visão do produto | Define os objetivos gerais do sistema. |
| 02 — Regras de negócio | Define as regras da competição. |
| 03 — Requisitos funcionais | Define as funcionalidades oferecidas. |
| 05 — Atores e casos de uso | Define os usuários e suas permissões. |
| 06 — Fluxos do sistema | Define os processos operacionais. |
| 07 — Modelagem de dados | Define a estrutura e integridade dos dados. |
| 08 — Arquitetura | Define como os requisitos serão atendidos tecnicamente. |
| 09 — Protótipos | Define a apresentação visual das funcionalidades. |
| 10 — Plano de testes | Define como validar os requisitos. |
| 11 — Decisões técnicas | Registra as escolhas tecnológicas. |

---

**Fim do documento 04 — Requisitos Não Funcionais.**
