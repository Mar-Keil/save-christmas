from rich.align import Align
from rich.text import Text

from helpers.console import console, new_page


TREE = r"""
        .           [bold yellow]★[/]             *
   *               [green]/ \\[/]      .
             .    [green]/ [red]o[/] \\[/]             .
       .         [green]/___[yellow]*[/]_\\[/]     *
                [green]/ [yellow]*[/]   [red]o[/] \\[/]
  .        *   [green]/___[red]o[/]_____\\[/]       .
              [green]/ [red]o[/]    [yellow]*[/]    \\[/]   .
     *       [green]/____[yellow]*[/]____[red]o[/]___\\[/]         *
                  [yellow]|___|[/]
"""

TITLE = """█   █ █████ █████ █   █ █   █  ███   ████ █   █ █████ █████ █   █
█   █ █       █   █   █ ██  █ █   █ █     █   █   █   █     ██  █
█ █ █ ████    █   █████ █ █ █ █████ █     █████   █   ████  █ █ █
██ ██ █       █   █   █ █  ██ █   █ █     █   █   █   █     █  ██
█   █ █████ █████ █   █ █   █ █   █  ████ █   █   █   █████ █   █"""


def show_title() -> None:
    new_page()
    if console.width >= 42:
        console.print(Align.center(Text.from_markup(TREE, style="cyan")))
    console.print("M I S S I O N", style="bold red", justify="center")
    title = TITLE if console.width >= 65 else "WEIHNACHTEN"
    console.print(Align.center(Text(title, style="bold green")))
    console.print("\nDrücke Enter, um fortzufahren ...", style="dim", justify="center")
    console.input()
    new_page()
