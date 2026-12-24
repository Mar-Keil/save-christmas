from helpers.console import pause

from . import dialog, exercise


def play(name: str) -> None:
    dialog.start_dialog()
    exercise.count_routes()

    dialog.probability_dialog(len(exercise.ROUTES))
    exercise.probability()

    dialog.navigation_dialog(name)
    pause()
    exercise.navigate()
