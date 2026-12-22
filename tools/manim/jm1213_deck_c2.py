"""Key concepts for JM13: algebraic fractions (notes page 4), change of subject, substitution and change in value."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, GREEN, RED, Board, Crop, TeachSlide  # noqa: E402
from jm1213_deck_base import make_concept_title  # noqa: E402

KBTitle = make_concept_title("KBTitle", "Algebraic Fractions and Formulae", "JM13 · page 4 of the notes", __name__)
GROUP = "KBTitle KB1 KB2 KB3 KB4".split()


class KB1(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 6: Multiplying and Dividing Fractions"))
        note = Crop(self, 4, (41, 111, 330, 197), 40, 60, 1.4, hide=[(41, 192, 180, 198)])
        self.add(note.img)
        T = Board(self, x=540, y=80, right=944, size=18, pitch=32)
        B = Board(self, x=110, y=note.bottom + 24, eq_x=270, right=940, size=19, pitch=50, gap=14)
        c = {1: RED, 2: BLUE}

        self.click("Step 1: factorize every numerator and denominator.")
        self.show(T.line(text=r"1. Factorize everything."))

        self.click("Step 2: change ÷ into × by the reciprocal.")
        self.hl(note, note.wash(rect=(90, 159, 262, 196), color="yellow"))
        self.show(T.line(text=r"2. $\div$ becomes $\times$ the reciprocal."))
        self.show(B.line(lhs=r"$\dfrac{a^3}{3b^4} \div \dfrac{a}{6b^3}$", rhs=r"$= \dfrac{a^3}{3b^4} \times [[1|\dfrac{6b^3}{a}]]$", colors=c))

        self.click("Step 3: cancel common factors, then multiply.")
        self.show(T.line(text=r"3. Cancel common factors."))
        self.show(B.line(rhs=r"$= \U{\dfrac{2a^2}{b}}$"))
        self.done()


class KB2(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 7: Adding and Subtracting Fractions"))
        note = Crop(self, 4, (41, 191, 350, 270), 40, 60, 1.4, hide=[(190, 186, 215, 197)])
        self.add(note.img)
        T = Board(self, x=545, y=80, right=944, size=18, pitch=32)
        B = Board(self, x=60, y=note.bottom + 24, eq_x=240, right=940, size=19, pitch=50, gap=14)
        c = {1: RED}

        self.click("Use the L.C.M. of the denominators as the common denominator.")
        self.hl(note, note.wash(rect=(90, 207, 226, 235), color="yellow"))
        self.show(T.line(text=r"1. Find the L.C.M."))
        self.show(B.line(lhs=r"$\dfrac{4}{6x - 5} - \dfrac{7}{3x - 8}$", rhs=r"$= \dfrac{4(3x - 8) [[1|-]] 7(6x - 5)}{(6x - 5)(3x - 8)}$", colors=c))

        self.click("Subtracting: the minus sign applies to the whole bracket.")
        self.hl(note, note.wash(rect=(90, 239, 345, 268), color="blue"))
        self.show(T.line(text=r"2. Keep brackets when [[1|subtracting]].", colors=c))
        self.show(B.line(rhs=r"$= \dfrac{12x - 32 [[1|-]] [[1|42x + 35]]}{(6x - 5)(3x - 8)}$", colors=c))

        self.click("Simplify the numerator.")
        self.show(T.line(text=r"3. Simplify the numerator."))
        self.show(B.line(rhs=r"$= \U{\dfrac{3 - 30x}{(6x - 5)(3x - 8)}}$"))
        self.done()


class KB3(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 8: Change of Subject"))
        T = Board(self, x=60, y=90, right=440, size=18, pitch=34)
        B = Board(self, x=500, y=90, eq_x=640, right=944, size=19, pitch=44)
        c = {1: RED, 2: BLUE}

        self.click("Example: make x the subject. First clear the fraction.")
        self.show(T.line(text=r"1. Clear fractions."))
        self.show(B.line(text=r"Make $x$ the subject of $a = \dfrac{x + b}{x - 1}$."))
        self.show(B.line(lhs=r"$a(x - 1)$", rhs=r"$= x + b$"))

        self.click("Expand the brackets.")
        self.show(T.line(text=r"2. Expand brackets."))
        self.show(B.line(lhs=r"$a[[1|x\mkern5mu]] - a$", rhs=r"$= [[1|x\mkern5mu]] + b$", colors=c))

        self.click("Move every x term to one side, everything else to the other.")
        self.show(T.line(text=r"3. Collect the [[1|subject]] on one side.", colors=c))
        self.show(B.line(lhs=r"$a[[1|x\mkern5mu]] - [[1|x]]$", rhs=r"$= a + b$", colors=c))

        self.click("Take out x as a common factor, then divide.")
        self.show(T.line(text=r"4. Factorize the subject out."))
        self.show(T.line(text=r"5. Divide."))
        self.show(B.line(lhs=r"$[[1|x]](a - 1)$", rhs=r"$= a + b$", colors=c))
        self.show(B.line(lhs=r"$x$", rhs=r"$= \U{\dfrac{a + b}{a - 1}}$"))
        self.done()


class KB4(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 9: Substitution and Change in Value"))
        L = Board(self, x=60, y=90, eq_x=170, right=440, size=19, pitch=42)
        R = Board(self, x=490, y=90, eq_x=560, right=944, size=18, pitch=44)
        c = {1: RED, 2: BLUE, 3: GREEN}

        self.click("Substitution: put each value in brackets, then solve.")
        self.show(L.line(text=r"$A = \dfrac{1}{2}(a + b)h$; $a = 3$, $b = 5$, $A = 20$"))
        self.show(L.line(lhs=r"$20$", rhs=r"$= \dfrac{1}{2}([[1|3]] + [[1|5]])h$", colors=c))
        self.show(L.line(lhs=r"$20$", rhs=r"$= 4h$"))
        self.show(L.line(lhs=r"$h$", rhs=r"$= \U{5}$"))

        self.click("Change in value = new value − original value.")
        self.show(R.line(text=r"$y = 3x + 2$. If $x$ is increased by 4,"))
        self.show(R.line(text=r"change in $y$"))
        self.show(R.line(rhs=r"$= [[2|(3(x + 4) + 2)]] - [[3|(3x + 2)]]$", colors=c))

        self.click("Expand: the x terms cancel.")
        self.show(R.line(rhs=r"$= 3x + 14 - 3x - 2$"))
        self.show(R.line(rhs=r"$= 12$"))
        self.show(R.line(text=r"$\therefore$ $y$ is \U{increased by 12}."))
        self.done()
