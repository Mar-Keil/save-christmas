from helpers.console import new_page

from . import dialog, exercise


def play() -> str:
    dialog.prolog()
    name = exercise.ask_name()
    new_page()
    return name
