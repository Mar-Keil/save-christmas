from . import dialog, exercise


def play() -> str:
    dialog.prolog()
    return exercise.ask_name()
