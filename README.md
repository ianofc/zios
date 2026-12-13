# zios

> *Integrante do ecossistema **MultiVerso IO · IO Santos Group** — documentação técnica mantida pelo **Agente CLIO** (`Pantheon IO · penta-spec-cli`).*

<div align="center">

**Projeto de software zios estruturado e documentado automaticamente pelo Agente CLIO.**

![Version](https://img.shields.io/badge/version-1.0.0-4f46e5)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_GenAI-Gemini_2.5-4285F4?logo=google&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?logo=pydantic&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Tested-0A9EDC?logo=pytest&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white)
![CLIO](https://img.shields.io/badge/CLIO_Docs-Pantheon_IO-059669)

</div>

---

## 📖 Sumário

- [Visão Geral](#-visão-geral)
- [Arquitetura & Fluxo](#-arquitetura--fluxo)
- [Stack & Tecnologias Reais](#-stack--tecnologias-reais)
- [Estrutura de Pastas](#-estrutura-de-pastas)
- [Endpoints HTTP Detectados](#-endpoints-http-detectados)
- [Variáveis de Ambiente](#-variáveis-de-ambiente)
- [Documentação Completa (`docs/`)](#-documentação-completa-docs)
- [Como Executar Localmente](#-como-executar-localmente)
- [Testes & Qualidade](#-testes--qualidade)

---

## 🌟 Visão Geral

Projeto de software zios estruturado e documentado automaticamente pelo Agente CLIO.

| Dimensão | Estado Mapeado no Repositório |
| :--- | :--- |
| **Stack Principal** | `Python` |
| **Versão** | `1.0.0` |
| **Base de Código** | `92` arquivo(s)-fonte · `9` arquivo(s) de teste |
| **Containerização** | Docker Compose + Dockerfiles disponíveis |
| **Endpoints / Scripts** | `19` rota(s) HTTP · `0` script(s) · `0` comando(s) CLI |

---

## 🏗️ Arquitetura & Fluxo

```mermaid
flowchart TB
    USER["Usuário / Cliente / API"]
    subgraph CORE["zios (Python)"]
        core["core (13 arq.)"]
        db["db (4 arq.)"]
        identity["identity (4 arq.)"]
        io_conscios["io_conscios (22 arq.)"]
        routers["routers (5 arq.)"]
        workers["workers (3 arq.)"]
        zios["zios (50 arq.)"]
    end
    USER --> core
    core --> db
    db --> identity
    identity --> io_conscios
    io_conscios --> routers
    routers --> workers
    workers --> zios
    subgraph INFRA["Dados, Mensageria & IA"]
        PG["PostgreSQL / pgvector"]
        REDIS["Redis Cache / PubSub"]
        GEMINI["Google Gemini API"]
    end
    zios -.-> PG
    zios -.-> REDIS
    zios -.-> GEMINI
```

---

## 🛠️ Stack & Tecnologias Reais

| Categoria / Tecnologia | Status no Repositório |
| :--- | :--- |
| **Django** | Detectado nos manifestos e código-fonte real |
| **Docker** | Detectado nos manifestos e código-fonte real |
| **FastAPI** | Detectado nos manifestos e código-fonte real |
| **Google GenAI** | Detectado nos manifestos e código-fonte real |
| **PostgreSQL** | Detectado nos manifestos e código-fonte real |
| **Pydantic** | Detectado nos manifestos e código-fonte real |
| **Pytest** | Detectado nos manifestos e código-fonte real |
| **Python** | Detectado nos manifestos e código-fonte real |
| **Redis** | Detectado nos manifestos e código-fonte real |

---

## 📁 Estrutura de Pastas

| Módulo | Caminho | Arquivos | Docker | Papel Identificado |
| :--- | :--- | :---: | :---: | :--- |
| **core** | `core/` | 13 | Não | Módulo `core` |
| **db** | `db/` | 4 | Não | Módulo `db` |
| **identity** | `identity/` | 4 | Não | Módulo `identity` |
| **io_conscios** | `io_conscios/` | 22 | Sim | Módulo `io_conscios` |
| **routers** | `routers/` | 5 | Não | Módulo `routers` |
| **tests** | `tests/` | 3 | Não | Módulo `tests` |
| **workers** | `workers/` | 3 | Não | Módulo `workers` |
| **zios** | `zios/` | 50 | Sim | ZIOS - Proactive Intelligence |

```text
zios/
├── core/
│   ├── pentaia/
│   ├── __init__.py
│   ├── brain.py
│   ├── coding.py
│   ├── config.py
│   ├── memory.py
│   ├── resonance.py
│   ├── safety.py
│   ├── tools.py
│   └── zios.py
├── db/
│   ├── vectors/
│   ├── database.py
│   ├── schema.sql
│   └── vectors.py
├── identity/
│   ├── __init__.py
│   ├── behavior.py
│   ├── evolution.py
│   └── priors.py
├── io_conscios/
│   ├── core/
│   ├── db/
│   ├── routers/
│   ├── tests/
│   ├── .env
│   ├── conscios_brain.db
│   ├── docker-compose.yml
│   ├── Dockerfile
│   ├── main.py
│   ├── requirements.txt
│   └── run_local.py
├── routers/
│   └── v1/
├── tests/
│   ├── __init__.py
│   ├── integrity.py
│   └── test_jarvis_e2e.py
├── workers/
│   ├── integrations/
│   ├── heart_beat.py
│   └── tasks.py
├── zios/
│   ├── core/
│   ├── db/
│   ├── identity/
│   ├── io_conscios/
│   ├── routers/
│   ├── tests/
│   ├── workers/
│   ├── .env
│   ├── docker-compose.yml
│   ├── Dockerfile
│   ├── main.py
│   ├── main.py.backup
│   └── requirements.txt
├── .env
├── a.py
├── docker-compose.yml
└── ...
```

---

## 🔌 Endpoints HTTP Detectados

| Método | Rota | Arquivo |
| :---: | :--- | :--- |
| `POST` | `/analyze/{mode}` | `a.py` |
| `GET` | `/` | `main.py` |
| `POST` | `/v1/judge/action` | `io_conscios/main.py` |
| `POST` | `/v1/feed/strategy` | `io_conscios/main.py` |
| `POST` | `/v1/proactive/suggest` | `io_conscios/main.py` |
| `POST` | `/v1/legacy/consult` | `io_conscios/main.py` |
| `POST` | `/v1/chat/simple_interact` | `io_conscios/main.py` |
| `POST` | `/interact` | `io_conscios/routers/chat.py` |
| `POST` | `/exam` | `io_conscios/routers/education.py` |
| `POST` | `/lesson_plan` | `io_conscios/routers/education.py` |
| `POST` | `/activity` | `io_conscios/routers/education.py` |
| `POST` | `/analyze_student` | `io_conscios/routers/education.py` |
| `POST` | `/chat/interact` | `routers/v1/interaction.py` |
| `GET` | `/health` | `zios/main.py` |
| `POST` | `/v1/chat/ask` | `zios/main.py` |
| `GET` | `/v1/chat/history/{user_id}` | `zios/main.py` |
| `DELETE` | `/v1/chat/history/{user_id}` | `zios/main.py` |
| `GET` | `/v1/proactive/heimdall/check` | `zios/main.py` |
| `GET` | `/api/v1/zios/status` | `zios/main.py` |

---

## 🔐 Variáveis de Ambiente

Configure estas variáveis em um arquivo `.env` local (nunca versione segredos no Git):

```env
APP_ENV=
DATABASE_URL=
GEMINI_API_KEY=
GOOGLE_API_KEY=
HOST=
LOG_LEVEL=
MERCURIO_DISCORD_WEBHOOK=
MERCURIO_TELEGRAM_CHAT_ID=
MERCURIO_TELEGRAM_TOKEN=
PORT=
REDIS_URL=
RELOAD=
SERVICE_TOKEN_SECRET=
```

---

## 📚 Documentação Completa (`docs/`)

| Guia | Descrição |
| :--- | :--- |
| [**docs/ARCHITECTURE.md**](docs/ARCHITECTURE.md) | Topologia do sistema, diagrama Mermaid, responsabilidades dos módulos e superfícies de integração. |
| [**docs/CONTRIBUTING.md**](docs/CONTRIBUTING.md) | Fluxo de contribuição, padrões de commit e checklist de validação Zero-Trust. |

---

## 💻 Como Executar Localmente

### Python

```bash
# 1. Crie e ative o ambiente virtual
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1 | Linux/macOS: source .venv/bin/activate

# 2. Instale as dependências
pip install -r requirements.txt  # ou pip install -e .
```

### Com Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

---

## ✅ Testes & Qualidade

```bash
python -m pytest -v
penta-spec doctor -p .
```

---

<div align="center">
Desenvolvido por <b>IO Santos Group / MultiVerso IO</b> · Documentado pelo <b>Agente CLIO (Pantheon IO)</b> em 2026-12-13 23:17 UTC
</div>
