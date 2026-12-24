from helpers.console import console, description, dialogue, line, new_page


def play(name: str) -> None:
    new_page()

    description("Um zu feiern, dass doch noch alles gut gegangen ist, geht ihr gemeinsam zum Glühweinstand.")
    description("Elbert drückt dir eine Tasse Glühwein in die Hand.")

    dialogue("Du", "Mit Schuss?")
    dialogue("Elbert", "Doppelt.")

    description("Ihr stoßt gemeinsam an.")

    dialogue("Elbert", f"Danke für deine Hilfe, {name}.")
    dialogue("Elbert", "Ohne dich hätten wir das nicht geschafft.")
    dialogue("Esi Eisbär", "Und sorry nochmal wegen dem Fallschirm.")
    dialogue("Du", "Mhm.")

    line()

    dialogue("Elbert", "Ich freue mich schon darauf, öfter mit dir zu arbeiten.")
    dialogue("Du", "Wieso öfter?")
    dialogue("Elbert", "Ja...")

    dialogue("Esi Eisbär", "Der Flugzeugtank ist leer.")

    dialogue("Du", "Wie, leer?")

    dialogue("Esi Eisbär", "Leer halt.")

    dialogue("Du", "Und wann komme ich wieder nach Hause?")

    dialogue("Esi Eisbär", "...")
    dialogue("Elbert", "...")

    dialogue("Elbert", "Nächstes Jahr :)")

    console.input("\n[dim]Drücke Enter zum Beenden ...[/dim]")
