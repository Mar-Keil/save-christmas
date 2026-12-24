from . import dialog


def ask_name() -> str:
    while True:
        name = dialog.name_prompt().strip()

        if name and not any(char.isdigit() for char in name):
            return name

        dialog.invalid_name()
