from style.console import description, dialogue, line, thought


def play(name: str) -> None:
    dialogue("Esi Eisbär", f"Alles klar, {name}. Dann wollen wir mal.")
    dialogue("Esi Eisbär", "Hier ist dein Fallschirm.")

    description("Esi drückt dir einen Rucksack in die Hand.")

    thought("Da steht Eastpak drauf. Das ist doch ein normaler Rucksack.")

    dialogue("Du", "Bist du sicher, dass das ein Fallschirm ist?")
    dialogue("Esi Eisbär", "Wir werden es herausfinden.")

    line()

    description("Esi geht zum Bedienfeld des Frachttors.")
    description("Er schaut auf das Bedienfeld.")
    description("Er schaut dich an.")
    description("Er schaut wieder auf das Bedienfeld.")

    dialogue("Esi Eisbär", "Scheiße.")
    dialogue("Du", "Was?")
    dialogue("Esi Eisbär", "Ich hab die PINs vergessen.")
    dialogue("Du", "DIE PINs?")
    dialogue("Esi Eisbär", "Ja, sind drei. Sicherheitsvorschriften.")
    dialogue("Esi Eisbär", "Die ersten vier Zahlen weiß ich jeweils noch.")
    dialogue("Esi Eisbär", "Aber die letzten beiden ...")

    thought("Ich werde hier sterben.")
