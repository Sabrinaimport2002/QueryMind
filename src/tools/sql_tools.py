from collections.abc import Iterable, Sequence
from typing import Any

from langchain_core.tools import tool
from sqlalchemy import Result

from db.connection import get_database
from db.schema import get_schema_info


@tool
def list_tables() -> Iterable[str]:
    """Lista todas as tabelas disponíveis no banco de dados.
    Use quando precisar saber quais tabelas existem."""
    db = get_database()
    return db.get_usable_table_names()


@tool
def get_schema(table: list[str] | None = None) -> str:
    """Retorna o schema (estrutura) das tabelas do banco com colunas e tipos.
    Use quando precisar entender a estrutura antes de gerar SQL."""
    return get_schema_info(table)


@tool
def execute_query(query: str) -> str | Sequence[dict[str, Any]] | Result[Any]:
    """Executa uma query SQL SELECT no banco e retorna os resultados.
    Use quando precisar buscar dados para responder ao usuário."""
    db = get_database()
    return db.run(query)
