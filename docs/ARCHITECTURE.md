# Arquitetura Técnica — zios

> **Versão:** `1.0.0` | **Stack Principal:** `Python`

## 1. Visão Topológica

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

## 2. Responsabilidade dos Módulos

### `core/`
- **Arquivos mapeados:** 13
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `core`

### `db/`
- **Arquivos mapeados:** 4
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `db`

### `identity/`
- **Arquivos mapeados:** 4
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `identity`

### `io_conscios/`
- **Arquivos mapeados:** 22
- **Container próprio (Dockerfile):** Sim
- **Propósito identificado:** Módulo `io_conscios`

### `routers/`
- **Arquivos mapeados:** 5
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `routers`

### `tests/`
- **Arquivos mapeados:** 3
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `tests`

### `workers/`
- **Arquivos mapeados:** 3
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `workers`

### `zios/`
- **Arquivos mapeados:** 50
- **Container próprio (Dockerfile):** Sim
- **Propósito identificado:** ZIOS - Proactive Intelligence

## 3. Superfícies de Integração

- **Rotas HTTP mapeadas:** 19
- **Subcomandos CLI mapeados:** 0
- **Variáveis de ambiente detectadas:** 13

*Mantido pelo Agente CLIO (`Pantheon IO · penta-spec-cli`).*
