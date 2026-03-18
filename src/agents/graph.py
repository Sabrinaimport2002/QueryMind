from langchain.agents import create_agent
from langchain_core.messages import SystemMessage
from langchain_openai import ChatOpenAI

from config.settings import API_KEY, LLM_MODEL
from prompts.system_prompts import AGENT_PROMPT
from tools.sql_tools import execute_query, get_schema, list_tables


def build_graph():
    llm = ChatOpenAI(model=LLM_MODEL, api_key=API_KEY)  # pyright: ignore[reportArgumentType]

    tools = [list_tables, get_schema, execute_query]

    agent = create_agent(
        model=llm, tools=tools, system_prompt=SystemMessage(content=AGENT_PROMPT)
    )

    return agent
