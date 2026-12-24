from helpers.console import new_page, pause

from . import dialog, exercise


def play(name: str) -> None:
    dialog.start_dialog(name)
    pause()
    new_page()
    exercise.sort_gifts()
    dialog.end_dialog()
    pause()
