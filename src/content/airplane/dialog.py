from helpers.console import description, dialogue, line, new_page, pause, thought


def cargo_door(name: str) -> None:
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


def end_dialog(name: str) -> None:
    description("Das Frachttor öffnet sich.")

    dialogue("Du", "Springst du nicht mit?")
    dialogue("Esi Eisbär", "Nein, ich muss das Flugzeug doch zurückbringen.")
    dialogue("Du", "Ahh...")
    dialogue("Esi Eisbär", f"Viel Glück, {name}!")

    description("Du nimmst Anlauf und springst aus dem Flugzeug.")

    line()

    description("Esi schließt das Frachttor und macht sich auf den Weg zum Cockpit.")
    description("Dabei fällt ihm ein weiterer orangener Rucksack in der Ecke auf.")
    description("Auf dem Rucksack steht in großen Buchstaben FALLSCHIRM.")

    pause()
    new_page()

    dialogue("Esi Eisbär", "Warte mal ...")
    dialogue("Esi Eisbär", "Den Eastpak habe ich doch letztes Jahr zu Weihnachten bekommen.")

    description("Esi schweigt.")

    dialogue("Esi Eisbär", "Scheiße.")
