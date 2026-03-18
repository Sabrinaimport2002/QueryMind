from langchain_core.messages import HumanMessage
from rich import print
from rich.markdown import Markdown
from rich.status import Status

from agents.graph import build_graph


def main() -> None:
    print()
    print(Markdown("# 🧠 QueryMind"))
    print()
    print(
        Markdown(
            "*Um AI Database Assistant que combina IA + SQL + engenharia de dados*"
        )
    )
    print(Markdown("---"))
    print("[dim]Digite [bold]'sair'[/bold] para encerrar.[/dim]\n")

    graph = build_graph()
    chat_history = []

    while True:
        user_input = input("👩 Você: ")
        print(Markdown("---"))

        if user_input.strip().lower() in ("sair", "exit", "e", "quit", "q"):
            print("Até a próxima! 👋\n")
            break

        if not user_input.strip():
            print("[dim]Digite algo para conversar.[/dim]\n")
            continue

        try:
            chat_history.append(HumanMessage(content=user_input))

            with Status("🔍 Analisando...", spinner="dots"):
                result = graph.invoke({"messages": chat_history})

            chat_history = result["messages"]

            response = chat_history[-1]
            print(Markdown(f"🤖 **QueryMind:**\n\n{response.content}"))
            print(Markdown("---"))

        except Exception as e:
            print(f"\n[bold red]❌ Erro:[/bold red] {e}\n")
            if chat_history and isinstance(chat_history[-1], HumanMessage):
                chat_history.pop()


if __name__ == "__main__":
    main()
