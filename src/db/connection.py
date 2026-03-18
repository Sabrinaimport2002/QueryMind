from langchain_community.utilities import SQLDatabase
from sqlalchemy import Engine, create_engine

from config.settings import DATABASE_URL


def get_engine() -> Engine:
    return create_engine(DATABASE_URL) # pyright: ignore[reportArgumentType]


def get_database() -> SQLDatabase:
    return SQLDatabase.from_uri(DATABASE_URL) # pyright: ignore[reportArgumentType]
