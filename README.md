# 🧠 QueryMind

> Um AI Database Assistant que combina **IA + SQL + Engenharia de Dados**

O QueryMind é um chat inteligente de terminal que permite conversar com seu banco de dados SQL Server usando linguagem natural. Ele interpreta suas perguntas, consulta o schema, gera queries SQL e apresenta os resultados de forma clara e amigável.

![Python](https://img.shields.io/badge/Python-3.13%2B-blue?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Agent-green?logo=chainlink&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-Database-red?logo=microsoftsqlserver&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Funcionalidades

- 🗣️ **Conversa em linguagem natural** — pergunte sobre seus dados como faria com uma pessoa
- 🔍 **Exploração automática do schema** — o agente consulta a estrutura das tabelas antes de gerar SQL
- ⚡ **Execução segura de queries** — apenas `SELECT` é permitido (sem `DELETE`, `DROP`, `UPDATE` ou `INSERT`)
- 📊 **Respostas formatadas** — resultados apresentados em linguagem natural, com tabelas quando necessário
- 💬 **Histórico de conversa** — mantém o contexto entre perguntas para respostas mais inteligentes
- 🎨 **Interface rica no terminal** — powered by [Rich](https://github.com/Textualize/rich)

---

## 🏗️ Arquitetura

```
QueryMind/
├── src/
│   ├── main.py                  # Entry point — loop de conversa
│   ├── agents/
│   │   ├── graph.py             # Construção do agente LangChain
│   │   └── state.py             # Estado do grafo (MessagesState)
│   ├── config/
│   │   └── settings.py          # Configurações e variáveis de ambiente
│   ├── db/
│   │   ├── connection.py        # Conexão com o banco (SQLAlchemy)
│   │   └── schema.py            # Extração de schema das tabelas
│   ├── prompts/
│   │   └── system_prompts.py    # System prompt do agente
│   └── tools/
│       └── sql_tools.py         # Tools do agente (list_tables, get_schema, execute_query)
├── pyproject.toml               # Configuração do projeto, linting e testes
└── uv.lock                      # Lockfile de dependências (uv)
```

### Fluxo de funcionamento

```
Usuário faz uma pergunta
        ↓
   Agente LangChain (GPT-4o-mini)
        ↓
   ┌────────────────────────────┐
   │  Tools disponíveis:        │
   │  • list_tables()           │
   │  • get_schema(tables)      │
   │  • execute_query(sql)      │
   └────────────────────────────┘
        ↓
   Resposta em linguagem natural
```

---

## 🚀 Como rodar

### Pré-requisitos

- **Python 3.13+**
- **SQL Server** com uma connection string válida (via ODBC)
- **Chave de API da OpenAI**
- [**uv**](https://docs.astral.sh/uv/) (recomendado) ou pip

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/QueryMind.git
cd QueryMind
```

### 2. Crie o arquivo `.env`

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
OPENAI_API_KEY=sk-sua-chave-aqui
DATABASE_URL=mssql+pyodbc://usuario:senha@servidor/banco?driver=ODBC+Driver+17+for+SQL+Server
```

### 3. Instale as dependências

Com **uv** (recomendado):

```bash
uv sync
```

Com **pip**:

```bash
pip install -e .
```

### 4. Execute

```bash
QueryMind
```

Ou diretamente:

```bash
python src/main.py
```

---

## 💬 Exemplo de uso

```
🧠 QueryMind

Um AI Database Assistant que combina IA + SQL + engenharia de dados
───────────────────────────────────────────────────────────────────
Digite 'sair' para encerrar.

👩 Você: Quais tabelas existem no banco?
───────────────────────────────────────────────────────────────────
🤖 QueryMind:
O banco possui as seguintes tabelas: Clientes, Pedidos, Produtos...

👩 Você: Quantos pedidos foram feitos em 2025?
───────────────────────────────────────────────────────────────────
🤖 QueryMind:
Foram realizados 1.247 pedidos no ano de 2025.
```

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|---|---|
| [LangChain](https://www.langchain.com/) | Framework de agentes e orquestração |
| [LangGraph](https://langchain-ai.github.io/langgraph/) | Gerenciamento de estado do agente |
| [OpenAI GPT-4o-mini](https://openai.com/) | Modelo de linguagem (LLM) |
| [SQLAlchemy](https://www.sqlalchemy.org/) | Conexão e interação com o banco |
| [Rich](https://github.com/Textualize/rich) | Interface rica no terminal |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | Gerenciamento de variáveis de ambiente |

---

## 🧪 Desenvolvimento

### Ferramentas de dev

```bash
uv sync --extra dev
```

Isso instala as ferramentas de desenvolvimento:

- **Ruff** — linting e formatação
- **Pyright** — checagem de tipos
- **Pytest** — testes

### Comandos úteis

```bash
# Linting
ruff check src/

# Formatação
ruff format src/

# Checagem de tipos
pyright

# Testes
pytest
```

---

<p align="center">
  Feito com 💖 por Sabrina Vitória <a href="https://github.com/seu-usuario">Sabrina Vitória</a>
</p>
