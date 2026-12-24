from helpers.console import line, pause

from . import dialog, exercise


def play(name: str) -> None:
    dialog.cargo_door(name)

    line()
    exercise.first_pin()

    line()
    exercise.second_pin()

    line()
    exercise.third_pin()

    line()
    dialog.end_dialog(name)
    pause()
