from helpers.console import description, dialogue, line, new_page, pause, thought


def start_dialog(name: str) -> None:
    new_page()

    description("Du hörst, wie jemand durch die Werkstatt rennt.")
    description("Irgendetwas fällt um.")

    dialogue("Esi Eisbär", "SORRY, SORRY, SORRY!")
    dialogue("Elbert", "Esi ...")
    dialogue("Elbert", "Was hast du gemacht?")

    dialogue("Esi Eisbär", "Also, ich hab das Flugzeug gelandet.")
    dialogue("Esi Eisbär", "Das hat auch alles wunderbar funktioniert.")
    dialogue("Esi Eisbär", "Aber nachdem ich ausgestiegen bin, bin ich über den Trolley von Santas Oma gefallen.")
    dialogue("Esi Eisbär", "Und dabei hab ich aus Versehen den Stromgenerator kaputt gemacht.")

    description("Elbert atmet tief ein.")

    dialogue("Elbert", "Digga, Esi. Ich kann das alles nicht mehr mit dir.")

    line()

    dialogue("Du", "ESI!")
    dialogue("Esi Eisbär", f"Ach, {name}! Du lebst ja noch!")

    thought("Wie bitte?")

    dialogue("Esi Eisbär", "Hast du zufällig meine Brotdose gesehen?")

    pause()
    new_page()

    description("Elbert dreht sich zu dir.")

    dialogue("Elbert", "Pass auf, wir haben noch einen Notstromgenerator.")
    dialogue("Elbert", "Allerdings haben wir noch nicht berechnet, welche Stromstärke die einzelnen Bereiche benötigen.")
    dialogue("Elbert", "Könntest du das für uns übernehmen?")

    dialogue("Du", "War das die Kleinigkeit?")
    dialogue("Elbert", "Nein.")
    dialogue("Du", "...")
    dialogue("Elbert", "Dafür gibt's den Glühwein später auch mit Schuss.")

    dialogue("Du", "Wo ist der Generator?")

    description("Du folgst Elbert zum Notstromgenerator.")

    dialogue("Elbert", "Wir müssen drei Bereiche mit Strom versorgen.")
    dialogue("Elbert", "Den Rentierstall, die Werkstatt und den Glühweinstand.")

    dialogue("Du", "Warum hat der Glühweinstand einen eigenen Stromkreis?")
    dialogue("Elbert", "Kritische Infrastruktur.")

    line()

    dialogue("Elbert", "Für jeden Bereich haben wir eine Gleichung.")
    dialogue("Elbert", "Du musst sie jeweils nach x auflösen.")
    dialogue("Elbert", "Das Ergebnis ist die benötigte Stromstärke in Ampere.")


def end_dialog() -> None:
    description("Der Generator springt an. In der Werkstatt geht das Licht wieder an.")

    dialogue("Du", "Der Glühweinstand braucht mehr Strom als die gesamte Werkstatt?")
    dialogue("Elbert", "Ja.")
    dialogue("Du", "...")
    dialogue("Elbert", "Wir haben zwei.")
    dialogue("Du", "Zwei Glühweinkocher?")
    dialogue("Elbert", "Nein, zwei Glühweinstände.")
