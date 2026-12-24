import json

from pathlib import Path

from content.airplane import manager as airplane
from content.flight import manager as flight
from content.generator import manager as generator
from content.reindeer import manager as reindeer
from content.workshop import manager as workshop
from game import gameinit

scenes = [
    airplane.play,
    reindeer.play,
    workshop.play,
    generator.play,
    flight.play,
]


def start(path: Path) -> None:
    if not path.is_file():
        gameinit.new_game(path)

    savegame = json.loads(path.read_text(encoding="utf-8"))

    while True:
        if savegame["index"] >= len(scenes):
            break

        scenes[savegame["index"]](savegame["name"])

        savegame["index"] += 1
        path.write_text(json.dumps(savegame), encoding="utf-8")

