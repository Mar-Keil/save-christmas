from random import shuffle

from helpers.console import console, dialogue, line
from helpers.verifiers import verify_eight_ints


def get_input() -> list[int]:
    while True:
        try:
            return verify_eight_ints(console.input("Du: "))
        except ValueError:
            dialogue("Rudolf", "Bruder, jede Zahl von 1 bis 8 genau einmal.")


def arrange_reindeer() -> None:
    reindeer = [
        ("Dasher", "Ist extrem ehrgeizig. Alles außer der ersten Reihe ist für ihn eine Niederlage."),
        ("Dancer", "Ist mit Dasher zusammen und fliegt immer rechts neben ihm. Immer."),
        ("Prancer", "Wird in den hinteren beiden Reihen schlecht. Letztes Jahr musste Santa den Mantel wegwerfen."),
        ("Vixen", "Muss schräg rechts hinter Dasher fliegen, weil er während des Flugs seine TikToks aufnehmen soll."),
        ("Comet", "Ist auf dem rechten Auge blind und will deshalb links fliegen."),
        ("Cupid", "Sieht Vixen als sein großes Vorbild und hängt ihm deshalb ständig direkt am Arsch."),
        ("Donner", "Hat gestern drei Dosen Bohnen gegessen. Kein anderes Rentier fliegt freiwillig hinter ihm."),
        ("Blitzen", "Möchte sich bei Santa einschleimen. Fliegt deshalb hinten rechts direkt bei ihm."),
    ]

    solution = list(range(1, 9))
    shuffle(solution)

    for number, (name, hint) in sorted(zip(solution, reindeer)):
        console.print(f"{number}. {name}: {hint}")

    line()

    console.print("Sortiere die Rentiere von vorne nach hinten.")
    console.print("Innerhalb jeder Reihe von links nach rechts.")
    console.print("Trenne die Zahlen mit Leerzeichen oder Kommas.")

    while get_input() != solution:
        dialogue("Rudolf", "So wird das nichts. Versuch es nochmal.")
