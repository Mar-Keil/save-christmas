import json

from pathlib import Path

from content.airplane import manager as airplane
from content.end import dialog as end
from content.flight import manager as flight
from content.generator import manager as generator
from content.reindeer import manager as reindeer
from content.title import show_title
from content.workshop import manager as workshop
from game import gameinit
from helpers.console import console, pause

scenes = [
    airplane.play,
    reindeer.play,
    workshop.play,
    generator.play,
    flight.play,
]


def ask_to_continue() -> bool:
    console.print("[green]Dein Spielstand wurde gespeichert.[/green]")

    while True:
        answer = console.input("Möchtest du weiterspielen? (y/n): ").strip().lower()

        if answer == "y":
            return True
        if answer == "n":
            return False

        console.print("[red]Bitte gib y oder n ein.[/red]")


def start(path: Path) -> None:
    show_title()

    if not path.is_file():
        gameinit.new_game(path)

    savegame = json.loads(path.read_text(encoding="utf-8"))

    while True:
        if savegame["index"] >= len(scenes):
            end.play(savegame["name"])
            path.unlink(missing_ok=True)
            break

        scenes[savegame["index"]](savegame["name"])

        savegame["index"] += 1
        path.write_text(json.dumps(savegame), encoding="utf-8")

        if savegame["index"] == len(scenes):
            pause()
        elif not ask_to_continue():
            break

