import json
from pathlib import Path

from content.prolog import manager as prolog


def new_game(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    name = prolog.play()

    savegame = {
        "name": name,
        "index": 0
    }

    path.write_text(json.dumps(savegame), encoding="utf-8")
