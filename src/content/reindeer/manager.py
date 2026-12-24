from . import dialog, exercise


def play(name: str) -> None:
    dialog.start_dialog(name)
    exercise.arrange_reindeer()
    dialog.end_dialog(name)
