from rich.columns import Columns
from rich.panel import Panel
from rich.text import Text

from helpers.console import console, dialogue


GIFTS = [
    ("A · Skateboardrampe", r"""
                          +
                      _.-'/
                  _.-'   /
         40   _.-'      / 25
          _.-'         /
      _.-'            /
     +---------------+
     <----- 25 ------> Tiefe: 48
"""),
    ("B · Trommel (Zylinder)", r"""
         _____________
      .-'             '-.
     ( <------ 28 -----> )  ^
     |'-._____________.-'|  |
     |  \   /\   /\   /  |  20
     |   \ /  \ /  \ /   |  |
     (    V    V    V    )  v
      '-._____________.-'
"""),
    ("C · Puppenhaus", r"""
            +       Spitze: 90°
        18 / \ 24
          /   \
         /_____\       ^
         |[]  []|      |
         |  _   |      16
         |_| |__|      v
          Tiefe: 15
"""),
    ("D · Zirkuspodest", r"""
         <-- 24 -->
         __________
        /          \      ^
       /  *      *  \     |
      /       *      \    20
     /________________\   v
     <------ 40 ------>
          Tiefe: 20
"""),
]


def sort_gifts() -> None:
    console.print("Alle Maße in cm. Die Zeichnungen sind nicht maßstabsgetreu.")
    panels = [
        Panel(Text(drawing.strip("\n")), title=title, border_style="cyan", width=36)
        for title, drawing in GIFTS
    ]
    console.print(Columns(panels, padding=(0, 1)))
    console.print("Sortiere A bis D nach Volumen, vom kleinsten zum größten.")

    while True:
        answer = console.input("Deine Reihenfolge: ").upper()
        answer = "".join(answer.replace(",", " ").split())
        if answer == "CBDA":
            return

        if sorted(answer) != list("ABCD"):
            dialogue("Elbert", "Jeden Buchstaben von A bis D genau einmal, bitte.")
        else:
            dialogue("Elbert", "Die Reihenfolge stimmt noch nicht. Rechne noch mal nach.")
