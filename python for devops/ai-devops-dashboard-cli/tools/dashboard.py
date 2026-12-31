import time
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.progress import (
    Progress,
    BarColumn,
    TextColumn
)

from tools.system_tools import collect_metrics


console = Console()


def create_dashboard():

    metrics = collect_metrics()

    table = Table.grid(expand=True)
    table.add_column(ratio=1)

    resources = [
        (
            "CPU usage",
            metrics["cpu"],
            "green",
            "Current reading"
        ),
        (
            "RAM usage",
            metrics["ram"]["percent"],
            "orange1",
            f'{metrics["ram"]["used"]} GB / '
            f'{metrics["ram"]["total"]} GB'
        ),
        (
            "Disk usage",
            metrics["disk"]["percent"],
            "green",
            f'{metrics["disk"]["used"]} GB / '
            f'{metrics["disk"]["total"]} GB'
        )
    ]

    for name, value, color, info in resources:

        section = Table.grid(expand=True)
        section.add_column()

        section.add_row(
            f"[bold white]{name}[/bold white]"
        )

        section.add_row(
            f"[bold {color}]{value:.1f}%[/bold {color}]"
            f"    [dim]{info}[/dim]"
        )

        progress = Progress(
            BarColumn(
                bar_width=None,
                style="grey23",
                complete_style=color
            ),
            expand=True
        )

        progress.add_task(
            name,
            total=100,
            completed=value
        )

        section.add_row(progress)
        table.add_row(section)

    return Panel(
        table,
        title="[bold cyan]DEVOPS SYSTEM MONITOR[/bold cyan]",
        border_style="cyan",
        padding=(1, 2)
    )


def run_dashboard():

    console.clear()

    try:
        with Live(
            create_dashboard(),
            console=console,
            refresh_per_second=2,
            screen=False
        ) as live:

            while True:
                live.update(create_dashboard())
                time.sleep(2)

    except KeyboardInterrupt:
        console.print(
            "\n[yellow]Monitoring stopped.[/yellow]"
        )
