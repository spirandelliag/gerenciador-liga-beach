# AGENTS.md — Liga de Beach Tennis

Este documento resume o projeto para agentes de IA e desenvolvedores que trabalham no código.

## Visão geral

Sistema web para gerenciamento de ligas de Beach Tennis no formato **Reizinho**.
Centraliza inscrições, formação de grupos, sorteio de duplas rotativas, registro de resultados, classificação individual, duplas eliminatórias, semifinais, final e campeão.

## Stack tecnológica (decisão adotada)

| Camada | Tecnologia |
|--------|------------|
| Backend | Python 3 + Flask |
| ORM / Banco | SQLAlchemy + SQLite (arquivo único) |
| Frontend | Jinja2 templates + HTML/CSS/JS vanilla (responsivo) |
| API | Rotas JSON em `/api/` + SSR (renderização server-side) |
| Autenticação | Sessão de admin com senha hashada (werkzeug) |
| Testes | pytest |

## Estrutura de pastas

```
liga-beach-tennis/
├── docs/                 # Especificações (01 a 11)
├── src/
│   ├── backend/
│   │   ├── app.py            # Aplicação Flask e rotas (web + API)
│   │   ├── config.py         # Configurações
│   │   ├── database.py       # SQLAlchemy db
│   │   ├── models.py         # Entidades (Campeonato, Jogador, Inscricao, Etapa, Partida, ...)
│   │   ├── run.py            # Entrada de desenvolvimento
│   │   ├── wsgi.py           # Entrada de produção
│   │   ├── services/         # Regras de negócio
│   │   │   ├── campeonato_service.py
│   │   │   ├── jogador_service.py
│   │   │   ├── inscricao_service.py
│   │   │   ├── organizacao_service.py   # sorteio/grupos
│   │   │   ├── partida_service.py       # geração + rotação Reizinho
│   │   │   ├── resultado_service.py     # registro/edição de resultados
│   │   │   ├── classificacao_service.py # cálculo individual + classificados
│   │   │   ├── eliminatoria_service.py  # duplas, semifinais, final, campeão
│   │   │   ├── auth_service.py          # autenticação admin
│   │   │   └── exceptions.py
│   │   └── __init__.py
│   └── frontend/
│       ├── static/
│       │   ├── css/style.css
│       │   └── js/app.js
│       └── templates/        # Jinja2 (base, index, admin_*, campeonato_*, ...)
├── tests/                  # Testes pytest
│   ├── conftest.py
│   ├── test_campeonato.py
│   ├── test_jogador.py
│   ├── test_inscricao.py
│   ├── test_classificacao.py
│   ├── test_partida.py
│   ├── test_eliminatoria.py
│   ├── test_fluxo_e2e.py
│   └── test_api.py
├── requirements.txt
├── README.md
├── AGENTS.md
└── CHANGELOG.md
```

## Regras de negócio principais (Reizinho)

- **Fase de grupos:** grupos de 4 jogadores; cada um joga 3 partidas; rotação de duplas:
  - P1: A+B vs C+D
  - P2: A+C vs B+D
  - P3: A+D vs B+C
- **Classificação individual:** vitórias (critério 1), saldo de pontos = feitos − sofridos (critério 2). Estatísticas individuais, não por dupla.
- **Eliminatórias:** 4 duplas a partir da classificação:
  - Dupla 1 = 1º melhor primeiro + 3º melhor primeiro
  - Dupla 2 = 2º melhor primeiro + 4º melhor primeiro
  - Dupla 3 = melhor 2º + melhor 3º
  - Dupla 4 = 2º melhor 2º + 2º melhor 3º
- **Semifinais:** Dupla 1 vs Dupla 4; Dupla 2 vs Dupla 3
- **Final:** vencedoras das semifinais define o campeão

## Como executar

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Executar em desenvolvimento
cd src
FLASK_ENV=development python backend/run.py
# Acessar: http://localhost:5000
# Admin: admin / admin123

# 3. Executar testes
pip install pytest
pytest tests/
```

## Variáveis de ambiente

- `FLASK_ENV`: development | production | testing
- `SECRET_KEY`: chave da sessão
- `DATABASE_URL`: URI do SQLAlchemy (padrão: SQLite em `data/liga_beach_tennis.db`)
- `ADMIN_USERNAME`, `ADMIN_PASSWORD`: admin inicial

## Convenções de código

- Regras de negócio ficam em `src/backend/services/` (camada de domínio).
- Rotas ficam em `src/backend/app.py` (camada de aplicação/API).
- Templates em `src/frontend/templates/`.
- Estáticos em `src/frontend/static/`.
- Não presuma regras esportivas não documentadas; consulte `docs/02-regras-de-negocio.md`.
