import os
from pathlib import Path

from game import gamemanager as manager


def main():
    directory = Path(os.getenv("LOCALAPPDATA", Path.home()))
    path = directory / "MissionWeihnachten" / "savegame.json"

    manager.start(path)


if __name__ == "__main__":
    main()
