import os

from dotenv import load_dotenv

load_dotenv()

LLM_MODEL = "gpt-4o-mini"

API_KEY = os.getenv("OPENAI_API_KEY")

DATABASE_URL = os.getenv("DATABASE_URL")
