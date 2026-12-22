"""Key concepts for JM12 (notes pages 1–3): steps of factorization, grouping, identities, unknowns, prove/determine."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, GREEN, PURPLE, RED, Board, Crop, TeachSlide  # noqa: E402
from jm1213_deck_base import make_concept_title  # noqa: E402

KATitle = make_concept_title("KATitle", "Factorization and Identities", "JM12 · pages 1 to 3 of the notes", __name__)
GROUP = "KATitle KA1 KA2 KA3 KA4 KA5".split()


class KA1(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 1: Steps of Factorization"))
        note = Crop(self, 1, (64, 121, 412, 301), 40, 60, 1.3)
        self.add(note.img)
        B = Board(self, x=560, y=80, eq_x=680, right=940, size=19, pitch=36)
        c = {1: RED, 2: BLUE}

        self.click("Step 1: always look for a common factor first.")
        self.hl(note, note.wash(rect=(198, 189, 288, 204), color="yellow"))
        self.show(B.line(text=r"e.g. Factorize $3x^2 - 3y^2$."))
        self.show(B.line(lhs=r"$3x^2 - 3y^2$", rhs=r"$= [[1|3]](x^2 - y^2)$", colors=c))

        self.click("Step 2: with four or more terms, try grouping.")
        self.hl(note, note.wash(rect=(207, 236, 281, 252), color="blue"))

        self.click("Step 3: use an identity, then go round again until nothing more factorizes.")
        self.hl(note, note.wash(rect=(218, 285, 271, 301), color="green"))
        self.show(B.line(rhs=r"$= 3[[2|(x + y)(x - y)]]$", colors=c))
        self.show(B.line(text=r"Common factor, then identity."))
        self.done()


class KA2(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 2: Grouping Terms"))
        note = Crop(self, 1, (64, 306, 463, 558), 40, 56, 1.25)
        self.add(note.img)
        B = Board(self, x=600, y=90, right=944, size=17, pitch=30)

        self.click("4 terms, 2 + 2: each pair gives the same bracket.")
        self.hl(note, note.wash(rect=(64, 330, 463, 381), color="yellow"))
        self.show(B.line(text=r"4 terms: $2 + 2$ or $3 + 1$"))

        self.click("4 terms, 3 + 1: three terms make a perfect square, then use a² − b².")
        self.hl(note, note.wash(rect=(64, 387, 463, 442), color="blue"))

        self.click("5 terms: 3 + 2.")
        self.hl(note, note.wash(rect=(64, 449, 463, 504), color="green"))
        self.show(B.line(text=r"5 terms: $3 + 2$"))

        self.click("6 terms: 3 + 3.")
        self.hl(note, note.wash(rect=(64, 509, 463, 558), color="pink"))
        self.show(B.line(text=r"6 terms: $3 + 3$"))
        B.space(10)
        self.show(B.line(text=r"Each group must give the [[1|same]]", colors={1: RED}))
        self.show(B.line(text=r"bracket, then take it out.", colors={1: RED}))
        self.done()


class KA3(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 3: Identities for Factorization"))
        note = Crop(self, 1, (64, 561, 463, 758), 40, 56, 1.15)
        self.add(note.img)
        L = Board(self, x=80, y=note.bottom + 22, eq_x=210, right=480, size=19, pitch=36)
        R = Board(self, x=560, y=60, eq_x=700, right=944, size=19, pitch=36)

        self.click("Perfect squares: a² ± 2ab + b² = (a ± b)².")
        self.hl(note, note.wash(rect=(66, 584, 188, 632), color="yellow"))
        self.show(L.line(lhs=r"$x^2 + 6x + 9$", rhs=r"$= x^2 + 2(x)(3) + 3^2$"))
        self.show(L.line(rhs=r"$= (x + 3)^2$"))

        self.click("Difference of two squares: a² − b² = (a + b)(a − b).")
        self.hl(note, note.wash(rect=(66, 637, 188, 659), color="blue"))
        self.show(R.line(lhs=r"$4m^2 - 25n^2$", rhs=r"$= (2m)^2 - (5n)^2$"))
        self.show(R.line(rhs=r"$= (2m + 5n)(2m - 5n)$"))

        self.click("Know the common squares so you can spot them quickly.")
        self.hl(note, note.wash(rect=(276, 583, 455, 756), color="green"))
        self.done()


class KA4(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 4: Finding Unknowns in an Identity"))
        q = Crop(self, 2, (70, 166, 485, 187), 40, 56, 1.25)
        self.add(q.img)
        L = Board(self, x=40, y=q.bottom + 20, eq_x=225, right=488, size=17, pitch=31)
        R = Board(self, x=505, y=q.bottom + 20, eq_x=700, right=944, size=17, pitch=31)
        c = {1: RED, 2: BLUE}

        self.click("Method 1: expand the R.H.S. and compare like terms.")
        self.hl(q, q.wash(rect=(252, 167, 420, 184), color="yellow"))
        self.show(L.line(text=r"[[1|Method 1: compare like terms]]", colors=c))
        self.show(L.line(lhs=r"$3x^2 + 36x + n$", rhs=r"$\equiv m(x^2 + 12x + 36) - 96$"))
        self.show(L.line(rhs=r"$\equiv mx^2 + 12mx + 36m - 96$"))

        self.click("Compare the x² terms, then the constants.")
        self.show(L.line(text=r"$m = 3$ (coefficients of $x^2$)"))
        self.show(L.line(text=r"$n = 36m - 96 = 36(3) - 96 = \U{12}$"))

        self.click("Method 2: put in a value of x that makes a bracket 0, here x = −6.")
        self.show(R.line(text=r"[[2|Method 2: put in a value of $x$]]", colors=c))
        self.show(R.line(text=r"Put $x = -6$,"))
        self.show(R.line(lhs=r"$3(-6)^2 + 36(-6) + n$", rhs=r"$= m(0)^2 - 96$"))
        self.show(R.line(lhs=r"$-108 + n$", rhs=r"$= -96$"))
        self.show(R.line(lhs=r"$n$", rhs=r"$= \U{12}$"))
        self.done()


class KA5(TeachSlide):
    def construct(self):
        self.add(self.title("Key Concept 5: Prove vs Determine"))
        a = Crop(self, 3, (72, 113.5, 373, 131), 40, 60, 1.25)
        b = Crop(self, 3, (72, 607, 366, 626), 500, 60, 1.25)
        self.add(a.img, b.img)
        L = Board(self, x=80, y=a.bottom + 20, eq_x=160, right=470, size=17, pitch=31)
        R = Board(self, x=500, y=b.bottom + 20, eq_x=640, right=944, size=17, pitch=31)
        c = {1: GREEN, 2: RED, 3: PURPLE}

        self.click("'Prove': it IS an identity. Work out each side separately and show they are equal.")
        self.hl(a, a.wash("Prove", "yellow"))
        self.show(L.line(lhs=r"L.H.S.", rhs=r"$= (x + y)^2 - (x - y)^2$"))
        self.show(L.line(rhs=r"$= x^2 + 2xy + y^2 - x^2 + 2xy - y^2$"))
        self.show(L.line(rhs=r"$= [[3|4xy]]$", colors=c))
        self.show(L.line(lhs=r"R.H.S.", rhs=r"$= x^2 - 2xy + y^2 + 6xy - x^2 - y^2$"))
        self.show(L.line(rhs=r"$= [[3|4xy]]$", colors=c))
        self.show(L.line(text=r"$\therefore$ It [[1|is]] an identity.", colors=c))

        self.click("'Determine': it may or may not be an identity. Work it out, then decide.")
        self.hl(b, b.wash("Determine", "blue"))
        self.show(R.line(lhs=r"L.H.S.", rhs=r"$= (xz + y)(9x - z)$"))
        self.show(R.line(rhs=r"$= 9x^2z - xz^2 + 9xy - yz$"))
        self.show(R.line(lhs=r"R.H.S.", rhs=r"$= 6xz + xy + 1 - 36xyz$"))
        self.show(R.line(text=r"$\because$ L.H.S. $\neq$ R.H.S."))
        self.show(R.line(text=r"$\therefore$ It is [[2|not]] an identity.", colors=c))
        self.done()
