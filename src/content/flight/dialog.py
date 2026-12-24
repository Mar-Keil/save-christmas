from helpers.console import description, dialogue, line, new_page, thought


def start_dialog() -> None:
    new_page()
    description("Plötzlich stürmt der Weihnachtsmann in die Werkstatt.")

    dialogue("Weihnachtsmann", "ELBERT! Wir müssen los! Ist alles bereit?")
    dialogue("Elbert", "Ja, eigentlich schon.")
    dialogue("Weihnachtsmann", "Was heißt eigentlich?")
    dialogue("Elbert", "Hast du mal aus dem Fenster geschaut?")

    description("Der Weihnachtsmann schaut aus dem Fenster.")
    description("Draußen herrscht ein gewaltiger Schneesturm.")

    dialogue("Weihnachtsmann", "Ach du Scheiße.")
    dialogue("Elbert", "Ja.")

    line()

    dialogue("Elbert", "Wir müssen irgendwie zwischen den Häusern durchkommen.")
    dialogue("Elbert", "An vier Kreuzungen kannst du jeweils links, rechts oder geradeaus fliegen.")
    dialogue("Weihnachtsmann", "Wie viele mögliche Flugrouten gibt es denn?")

    description("Beide schauen dich an.")
    thought("Natürlich.")


def probability_dialog(safe_routes: int) -> None:
    line()
    if safe_routes == 1:
        dialogue("Elbert", "Davon funktioniert genau eine.")
    else:
        dialogue("Elbert", f"Davon funktionieren genau {safe_routes}.")
    dialogue("Weihnachtsmann", "Das klingt doch gar nicht so schlecht.")
    dialogue("Weihnachtsmann", "Wie hoch ist dann meine Überlebenswahrscheinlichkeit, wenn ich einfach zufällig fliege?")


def navigation_dialog(name: str) -> None:
    dialogue("Weihnachtsmann", "Ok das klingt doch sehr schlecht.")
    dialogue("Weihnachtsmann", f"{name}, du bleibst am Telefon und navigierst mich da durch.")
    dialogue("Du", "Warum ich?")
    dialogue("Weihnachtsmann", "Weil ich fliegen muss.")


def crash() -> None:
    description("Du hörst einen gewaltigen Knall am Telefon.")
    dialogue("Du", "Hallo?")
    dialogue("Weihnachtsmann", "...")
    dialogue("Weihnachtsmann", "Wir versuchen das jetzt einfach nochmal.")
