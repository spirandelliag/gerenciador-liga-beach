# Changelog — Liga de Beach Tennis

## [0.1.0] — 2026-12-19

### Adicionado
- Implementação inicial do sistema completo com base nas especificações dos documentos `docs/`.
- Backend em Flask + SQLAlchemy + SQLite.
- Frontend responsivo com Jinja2, HTML/CSS/JS vanilla.
- Autenticação de administrador (sessão + senha hashada).
- Gerenciamento de campeonatos (criar, editar, listar, alterar status).
- Cadastro, edição e remoção de jogadores.
- Inscrições de jogadores em campeonatos (com validação de duplicidade).
- Encerramento de inscrições.
- Sorteio/organização de participantes em grupos (preferencialmente 4 por grupo).
- Geração de partidas classificatórias com rotação de duplas Reizinho (3 partidas por grupo de 4).
- Registro e edição de resultados de partidas.
- Cálculo automático da classificação individual (vitórias e saldo de pontos).
- Identificação de classificados para a fase eliminatória.
- Formação automática das 4 duplas eliminatórias (regra 1º+3º, 2º+4º, 2º+3º).
- Geração de semifinais (1º vs 4º, 2º vs 3º).
- Geração da final e definição do campeão.
- Consultas públicas: detalhes, participantes, partidas, classificação, eliminatórias.
- API JSON em `/api/` para campeonatos, classificação, duplas e partidas.
- Testes automatizados com pytest (unitários, integração e fluxo E2E).
- Documentação: AGENTS.md, CHANGELOG.md, requirements.txt.

### Observações
- As decisões técnicas pendentes em `docs/11-decisoes-tecnicas.md` foram resolvidas com a stack Flask + SQLite + Jinja2 para manter custo zero e simplicidade.
- O banco de dados padrão é um arquivo SQLite em `src/data/liga_beach_tennis.db` (criado automaticamente na primeira execução).
