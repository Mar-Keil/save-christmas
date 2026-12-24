from helpers.console import console, dialogue, line, new_page, pause

from . import dialog


ROUTES = ("LGRL", "LRGG", "RGLR", "GLRR", "RRGL")
DIRECTIONS = ("L", "G", "R")
CROSSINGS = len(ROUTES[0])
TOTAL_ROUTES = len(DIRECTIONS) ** CROSSINGS


def count_routes() -> None:
    while True:
        try:
            answer = int(console.input("Anzahl der Flugrouten: "))
        except ValueError:
            dialogue("Elbert", "Eine ganze Zahl, bitte.")
            continue

        if answer == TOTAL_ROUTES:
            return
        dialogue("Elbert", "Zähl alle möglichen Wege über die vier Kreuzungen.")


def probability() -> None:
    solution = round(100 * len(ROUTES) / TOTAL_ROUTES, 2)
    console.print("Alle drei Richtungen sind an jeder Kreuzung gleich wahrscheinlich.")
    console.print("Gib die Wahrscheinlichkeit in Prozent an. Runde auf zwei Nachkommastellen.")

    while True:
        answer = console.input("Wahrscheinlichkeit: ").strip().removesuffix("%")
        try:
            percent = float(answer.replace(",", "."))
        except ValueError:
            dialogue("Elbert", "Gib den Prozentwert als Zahl ein.")
            continue

        if percent == solution:
            return
        dialogue("Elbert", "Wie viele der möglichen Routen sind sicher?")


def navigate() -> None:
    path = ""
    while len(path) < CROSSINGS:
        new_page()
        line()
        console.print("[bold cyan]FLUGNAVIGATION[/]")
        console.print(f"Kreuzung {len(path) + 1} von {CROSSINGS}")
        console.print(" ".join(path.ljust(CROSSINGS, "□")), style="bold green")
        console.print("             ↑\n             │\n       ←─────┼─────→\n             │")
        console.print("[L] Links   [G] Geradeaus   [R] Rechts", markup=False)
        line()

        direction = console.input("Richtung: ").strip().upper()
        while direction not in DIRECTIONS:
            direction = console.input("Bitte L, G oder R eingeben: ").strip().upper()

        path += direction
        if not any(route.startswith(path) for route in ROUTES):
            dialog.crash()
            path = ""
            pause()

    console.print(" ".join(path), style="bold green")
    dialogue("Weihnachtsmann", "Ich bin durch! Ab hier seh ich wieder was!")
