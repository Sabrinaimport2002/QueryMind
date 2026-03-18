from db.connection import get_database


def get_schema_info(tables: list[str] | None = None) -> str:
    db = get_database()

    if tables:
        return db.get_table_info(tables)

    return db.get_table_info()
