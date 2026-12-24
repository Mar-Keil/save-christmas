from helpers.console import description, dialogue, line, new_page, pause, thought


def start_dialog(name: str) -> None:
    new_page()

    description("Ihr landet vor dem Rentierstall.")
    description("Vor dem Eingang wartet bereits eine Elfe auf dich.")

    dialogue("Elfe", f"Ah, {name}. Wir haben dich schon erwartet.")
    dialogue("Elbert", "Ich bin Elbert.")
    dialogue("Du", "Elbert?")
    dialogue("Elbert", "Ja.")
    dialogue("Du", "Okay.")

    dialogue("Du", "Kann mir jetzt mal jemand erklären, was ich hier eigentlich mache?")
    dialogue("Elbert", "Komm mit.")

    pause()
    new_page()

    description("Elbert führt dich in einen kleinen Raum.")
    description("In der Mitte steht ein Computer.")
    description("Auf dem Bildschirm ist ein Zufallsgenerator geöffnet.")

    dialogue("Elbert", "Wir haben momentan ein kleines Personalproblem.")
    dialogue("Elbert", "Deshalb wählen wir jedes Jahr zufällig Menschen aus, die uns bei den Weihnachtsvorbereitungen unterstützen.")

    dialogue("Du", "Ihr habt mich einfach ausgelost?")
    dialogue("Du", "Als hätte ich nicht schon genug eigene Probleme.")
    dialogue("Elbert", "Ja, ist jetzt halt so. Kann ich auch nicht mehr ändern.")

    dialogue("Du", "Und was passiert, wenn ich jetzt einfach wieder gehe?")
    dialogue("Elbert", "Dann kommst du für den Rest deines Lebens auf die Liste der Unartigen.")
    dialogue("Du", "Damit kann ich leben.")
    dialogue("Elbert", "Und du bekommst keinen Glühwein.")

    description("Du überlegst kurz.")

    dialogue("Du", "Was muss ich machen?")

    line()

    description("Du folgst Elbert in die Werkstatt.")
    description("Auf einem großen Tisch liegen vier Geschenke.")

    dialogue("Elbert", "Als Erstes musst du diese vier Geschenke nach ihrem Volumen sortieren.")
    dialogue("Elbert", "Vom kleinsten zum größten.")
    dialogue("Du", "Habt ihr dafür keinen Computer?")
    dialogue("Elbert", "Doch. Der lost aber gerade Leute aus.")


def end_dialog() -> None:
    dialogue("Elbert", "Super!")
    dialogue("Elbert", "Ich bin zwar von den Leuten aus den letzten Jahren gewohnt, dass es etwas schneller geht, aber immerhin.")

    thought("Siehst du mich lachen?")

    dialogue("Elbert", "Eine Kleinigkeit hätte ich noch für dich.")
    dialogue("Elbert", "Danach kannst du dann endlich zum Weihnachtsmann.")

    pause()
    new_page()

    description("Plötzlich hörst du einen lauten Knall.")
    description("Das Licht geht aus.")
    description("Sämtliche Maschinen verstummen.")
