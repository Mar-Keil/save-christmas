from helpers.console import description, dialogue, line, new_page, pause, thought


def start_dialog(name: str) -> None:
    new_page()

    description("Du befindest dich im freien Fall.")
    description("Langsam wird es Zeit, den Fallschirm zu öffnen.")
    description("Du ziehst an einer Schlaufe.")
    description("Der Rucksack geht auf und eine Brotdose fällt heraus.")

    thought("Was zum Fick?")

    description("Du schaust der Brotdose hinterher.")
    description("Auf der Brotdose steht: Eigentum von Esi. Finger weg!")

    thought("Ich bring diesen verfickten Bären um.")

    dialogue("Du", "AAAAAAAAAAAAAAAAAAAH!")

    pause()
    new_page()

    description("Plötzlich landest du auf etwas Weichem.")
    description("Du öffnest vorsichtig deine Augen.")
    description("Du sitzt auf einem fliegenden Rentier.")

    dialogue("Rentier", "AAAAAAAAAAAAAAAAAAAH!")
    dialogue("Du", "AAAAAAAAAAAAAAAAAAAH!")
    dialogue("Rentier", "WO KOMMST DU DENN HER?!")
    dialogue("Du", "VON OBEN!")
    dialogue("Rentier", "JA, DAS HAB ICH MITBEKOMMEN!")

    line()

    dialogue("Du", "Aber danke, dass du mich aufgefangen hast.")
    dialogue("Rentier", "Das war keine Absicht.")
    dialogue("Du", "Ach so.")

    dialogue("Rudolf", "Ich bin übrigens Rudolf.")
    dialogue("Du", f"Und ich bin {name}.")

    dialogue("Rudolf", "Ich wollte eigentlich nur kurz den Kopf freikriegen.")
    dialogue("Rudolf", "Ich muss die Flugformation für morgen festlegen.")
    dialogue("Rudolf", "Und jeder dieser acht Vollidioten hat irgendwelche Sonderwünsche.")

    dialogue("Du", "Kann ich dir irgendwie helfen?")
    dialogue("Rudolf", "Kannst du logisch denken?")

    thought("Schwierig.")

    dialogue("Du", "Bisschen.")
    dialogue("Rudolf", "Perfekt. Dann pass mal auf.")

    pause()
    new_page()


def end_dialog(name: str) -> None:
    line()

    dialogue("Rudolf", f"Perfekt, {name}! So könnte es funktionieren.")
    dialogue("Rudolf", "Lass uns zurück zum Stall fliegen.")
    dialogue("Rudolf", "Ich kann auch langsam nicht mehr. Du bist ganz schön schwer.")

    dialogue("Du", "Oha.")
    dialogue("Rudolf", "...")

    pause()
    new_page()
