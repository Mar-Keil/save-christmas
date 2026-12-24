import json
from pathlib import Path

from content.prolog import prologtext
from style.console import console, dialogue


def new_game(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    prologtext.prolog()
    name = ask_name()

    savegame = {
        "name": name,
        "index": 0
    }

    path.write_text(json.dumps(savegame), encoding="utf-8")


def ask_name() -> str:
    while True:
        name = console.input("[bold cyan]Du: [/]Ich bin ").strip()

        if name and not any(char.isdigit() for char in name):
            return name

        dialogue("Esi Eisbär", "Was laberst du? Das ist doch kein Name.")
