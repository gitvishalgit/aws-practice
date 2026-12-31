
from rich.console import Console

from graph import graph
from tools.dashboard import run_dashboard


console = Console()


def main():

    console.print(
        "\n[bold cyan]AI DEVOPS ASSISTANT[/bold cyan]"
    )

    console.print(
        "[dim]Powered by LangGraph + Ollama[/dim]\n"
    )

    console.print(
        "[yellow]Commands:[/yellow]"
    )
    console.print("  /monitor  - Open live system dashboard")
    console.print("  exit      - Exit assistant\n")

    while True:

        try:
            query = console.input(
                "[bold green]DevOps Assistant > [/bold green]"
            ).strip()

            if not query:
                continue

            if query.lower() == "exit":
                console.print("[yellow]Goodbye![/yellow]")
                break

            # Open visual monitoring dashboard
            if query.lower() in [
                "/monitor",
                "show system metrics",
                "show dashboard"
            ]:

                run_dashboard()
                continue

            # Send other queries to LangGraph
            result = graph.invoke({
                "messages": [
                    ("user", query)
                ]
            })

            response = result["messages"][-1]

            console.print("\n[bold cyan]AI Response:[/bold cyan]")

            console.print(response.content)

            console.print()

        except KeyboardInterrupt:
            console.print("\n[yellow]Exiting assistant.[/yellow]")
            break

        except Exception as error:
            console.print(
                f"\n[red]Error: {error}[/red]\n"
            )


if __name__ == "__main__":
    main()
