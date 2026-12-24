from rich.console import Console
from rich.text import Text

console = Console()


def dialogue(speaker: str, text: str) -> None:
    console.print(Text.assemble((f"{speaker}: ", "bold cyan"), (text, "white")))


def description(text: str) -> None:
    console.print(Text(text, style="grey70"))


def thought(text: str) -> None:
    console.print(Text(f"[Gedanke] {text}", style="italic yellow"))


def line() -> None:
    console.rule(style="grey50")


def new_page() -> None:
    console.clear()


def pause() -> None:
    console.input("\n[dim]Drücke Enter, um fortzufahren ...[/dim]")
