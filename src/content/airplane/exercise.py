from helpers.console import console, dialogue
from helpers.verifiers import verify_two_ints


def get_input() -> list[int]:
    while True:
        try:
            return verify_two_ints(console.input("Du: "))
        except ValueError:
            dialogue("Esi Eisbär", "Digga, zwei Zahlen. So schwer ist das nicht.")


def first_pin() -> None:
    console.print("4, 9, 16, 25, ?, ?")

    while get_input() != [36, 49]:
        dialogue("Esi Eisbär", "Mathe war nicht so dein Ding, oder?")

    dialogue("Esi Eisbär", "Stark. Noch zwei.")


def second_pin() -> None:
    console.print("2, 3, 5, 8, ?, ?")

    while get_input() != [13, 21]:
        dialogue("Esi Eisbär", "Ich hätte echt jemand anderen entführen sollen.")

    dialogue("Esi Eisbär", "Langsam wirst du mir sympathisch.")


def third_pin() -> None:
    console.print("-2, 4, -8, 16, ?, ?")

    while get_input() != [-32, 64]:
        dialogue("Esi Eisbär", "Wir können auch einfach mit dem Flugzeug abstürzen.")

    dialogue("Esi Eisbär", "Geil. Dann kannst du ja jetzt springen.")
