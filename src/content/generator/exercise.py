from helpers.console import console, dialogue, line


def solve(area: str, equation: str, solution: int) -> None:
    line()
    console.print(f"[bold cyan]{area}[/]")
    console.print(equation, highlight=False)

    while True:
        try:
            answer = int(console.input("x = "))
        except ValueError:
            dialogue("Elbert", "Nur die Zahl, bitte. Ohne Einheit.")
            continue

        if answer <= 0:
            dialogue("Elbert", "Wir suchen eine positive Stromstärke.")
        elif answer != solution:
            dialogue("Elbert", "Das stimmt noch nicht. Rechne noch mal nach.")
        else:
            console.print(f"[green]{area}: {answer} A[/]")
            return


def stable() -> None:
    solve("Rentierstall", "(x + 3)² - x² = 33", 4)


def workshop() -> None:
    solve("Werkstatt", "12x · 6x⁻¹ = 3x + 36", 12)


def mulled_wine_stand() -> None:
    solve("Glühweinstand", "x² + 10x + 25 = (x + 5)(2x - 15)", 20)
