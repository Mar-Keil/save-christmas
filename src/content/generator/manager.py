from helpers.console import console, line, new_page, pause

from . import dialog, exercise


def play(name: str) -> None:
    dialog.start_dialog(name)
    pause()
    new_page()

    console.print("Löse nach x auf. Gib jeweils eine positive ganze Zahl ohne Einheit ein.")
    exercise.stable()
    exercise.workshop()
    exercise.mulled_wine_stand()

    line()
    dialog.end_dialog()
    pause()
