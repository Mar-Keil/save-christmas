from helpers.console import console, description, dialogue, line, new_page, pause, thought


def prolog() -> None:
    new_page()

    description("Es ist der 23. Dezember.")
    description("Jemand klopft an deine Tür. Du wunderst dich...")
    description("Du hast eigentlich keine Freunde und der Weihnachtsmann müsste erst morgen kommen.")
    description("Du gehst dennoch zur Tür und öffnest sie.")
    description("Noch bevor du irgendetwas realisierst, wird dir schwarz vor Augen und du verlierst das Bewusstsein.")

    pause()
    new_page()

    description("Als du wieder aufwachst, liegst du im Frachtraum eines Flugzeugs.")
    description("Da du dich sehr für Flugzeuge interessierst, weißt du natürlich direkt, dass es ein Airbus A350F Freighter ist.")
    description("Vielleicht hast du auch deshalb keine Freunde...")
    description("Du schaust dich im Frachtraum um.")
    description("Wie in so einem Sozialcontainer (auch Bus genannt) siehst du vorne vor der Tür zum Cockpit eine digitale Anzeige.")

    line()
    dialogue("Nächster Halt", "Nordpol Hauptbahnhof ZAB (Endstation).")
    line()

    description("Dir steht die Verwirrung im Gesicht.")
    dialogue("Du", "Wofür steht ZAB?")
    dialogue("Fremde Stimme", "Zentral Aviation Bahnhof")
    dialogue("Du", "Ahh ... danke")
    dialogue("Fremde Stimme", "Wegen Bauarbeiten können wir dort leider nicht landen. Wir haben aber Fallschirme.")

    pause()
    new_page()

    dialogue("Esi Eisbär", "Ich bin übrigens Esi. Sorry, dass ich dich so k.o. gehauen hab. Dachte, du hältst mehr aus.")
    line()

    description("Du drehst dich zu Esi um und auf einmal steht ein 3 Meter großer Eisbär vor dir.")
    description("Du kneifst die Augen zu.")
    thought("Warte, das kann nicht sein. Eisbären fliegen keine A350F.")
    thought("Vielleicht waren es doch heute schon zu viele Bier.")
    description("Doch als du die Augen wieder aufmachst, steht Esi immer noch da.")

    line()
    dialogue("Esi Eisbär", "Sorry, ich habe es leider nicht so mit Namen.")
    dialogue("Esi Eisbär", "Chef hatte ihn mir vorhin gesagt, aber ich habe ihn wieder vergessen.")
    dialogue("Esi Eisbär", "Magst du ihn mir nochmal sagen?")
    line()
    thought("Digga, da entführt er mich schon und weiß nicht einmal, wie ich heiße.")


def name_prompt() -> str:
    return console.input("[bold cyan]Du: [/]Ich bin ")


def invalid_name() -> None:
    dialogue("Esi Eisbär", "Was laberst du? Das ist doch kein Name.")
