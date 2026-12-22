"""Group 2 — finding unknown constants in an identity: compare like terms, or put in a good value of x."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, GREEN, RED, Board, Crop, TeachSlide  # noqa: E402
from jm1213_deck_base import GROUPS, make_group_title, make_practice  # noqa: E402

G2Title = make_group_title(2, "Finding Unknown Constants", "Compare like terms, or put in a good value of $x$", __name__)
G2Practice = make_practice(2, __name__)
GROUP = ["G2Title", "G2Practice", *GROUPS[2]]


class Q14(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 14", 9, (42, 106, 431, 129), (66, 129, 205, 201))
        B = Board(self, x=290, y=stem.bottom + 16, eq_x=380, right=940, size=19, pitch=32)
        c = {1: RED, 2: BLUE}

        self.click("Read the question: ≡ means both sides are equal for every x.")
        self.hl(stem, stem.wash(rect=(241, 109, 401, 127), color="yellow"))

        self.click("Expand the L.H.S.")
        self.show(B.line(lhs=r"L.H.S.", rhs=r"$= hx + (x - 3)^2$"))
        self.show(B.line(rhs=r"$= hx + x^2 - 6x + 9$"))

        self.click("Collect the x terms.")
        self.show(B.line(rhs=r"$= x^2 + [[1|(h - 6)]]x + [[2|9]]$", colors=c))
        self.show(B.line(lhs=r"R.H.S.", rhs=r"$= x^2 + [[1|10]]x + [[2|k]]$", colors=c))

        self.click("Compare the coefficients of x and the constant terms.")
        self.show(B.line(text=r"By comparing like terms,"))
        self.show(B.line(text=r"$[[1|h - 6 = 10]]$  and  $[[2|k = 9]]$", colors=c))
        self.show(B.line(text=r"$\therefore\ \U{h = 16}$, $\U{k = 9}$"))
        self.answer(B, opts, (66, 184, 195, 200), "D", x=290)
        self.done()


class Q15(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 15", 9, (42, 347, 489, 370), (66, 370, 117, 442))
        B = Board(self, x=170, y=stem.bottom + 16, eq_x=250, right=940, size=18, pitch=30)
        c = {1: RED, 2: BLUE, 3: GREEN}

        self.click("Read the question: find m.")
        self.hl(stem, stem.wash(rect=(224, 350, 427, 368), color="yellow"))

        self.click("Expand the L.H.S.")
        self.show(B.line(lhs=r"L.H.S.", rhs=r"$= m(x^2 - 6x + 9) + n(x^2 + 2x + 1)$"))
        self.show(B.line(rhs=r"$= [[1|(m + n)]]x^2 + [[2|(-6m + 2n)]]x + [[3|(9m + n)]]$", colors=c))

        self.click("Compare the coefficients of x² and x with x² − 38x + 41.")
        self.show(B.line(text=r"$[[1|m + n = 1]]$  ......(1)", colors=c))
        self.show(B.line(text=r"$[[2|-6m + 2n = -38]]$  ......(2)", colors=c))

        self.click("Eliminate n: (2) − 2 × (1).")
        self.show(B.line(lhs=r"$-8m$", rhs=r"$= -40$"))
        self.show(B.line(lhs=r"$m$", rhs=r"$= \U{5}$"))
        self.answer(B, opts, (66, 425, 107, 441), "D", x=170)
        self.done()


class S26(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 26"))
        q = Crop(self, 29, (42, 448, 525, 471), 40, 54, 1.3)
        self.add(q.img)
        L = Board(self, x=80, y=q.bottom + 22, eq_x=250, right=470, size=19, pitch=32)
        R = Board(self, x=520, y=q.bottom + 22, eq_x=690, right=940, size=19, pitch=32)

        self.click("Put x = 1: the A and C terms become 0.")
        self.hl(q, q.wash(rect=(320, 452, 524, 468), color="yellow"))
        self.show(L.line(text=r"Put $x = 1$,"))
        self.show(L.line(lhs=r"$3(1)^2 - 2(1)$", rhs=r"$= B(1 + 2)$"))
        self.show(L.line(lhs=r"$1$", rhs=r"$= 3B$"))
        self.show(L.line(lhs=r"$B$", rhs=r"$= \U{\dfrac{1}{3}}$"))

        self.click("Put x = −2: the A and B terms become 0.")
        self.show(R.line(text=r"Put $x = -2$,"))
        self.show(R.line(lhs=r"$3(-2)^2 - 2(-2)$", rhs=r"$= C(-2 - 1)$"))
        self.show(R.line(lhs=r"$16$", rhs=r"$= -3C$"))
        self.show(R.line(lhs=r"$C$", rhs=r"$= \U{-\dfrac{16}{3}}$"))

        self.click("Compare the coefficients of x²: only A(x − 1)(x + 2) has an x² term.")
        L.space(10)
        self.show(L.line(text=r"Comparing the coefficients of $x^2$,"))
        self.show(L.line(lhs=r"$A$", rhs=r"$= \U{3}$"))
        self.done()


class Q16(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 16", 9, (44, 575, 463, 597), (69, 598, 124, 668))
        B = Board(self, x=190, y=stem.bottom + 16, eq_x=280, right=940, size=19, pitch=32)
        c = {1: RED, 2: BLUE}

        self.click("Read the question: find p.")
        self.hl(stem, stem.wash(rect=(255, 578, 408, 595), color="yellow"))

        self.click("Expand the R.H.S.")
        self.show(B.line(lhs=r"R.H.S.", rhs=r"$= x^2 + qx + 2x + 2q + 10$"))
        self.show(B.line(rhs=r"$= x^2 + [[1|(q + 2)]]x + [[2|(2q + 10)]]$", colors=c))
        self.show(B.line(lhs=r"L.H.S.", rhs=r"$= x^2 + [[2|p]]$", colors=c))

        self.click("The L.H.S. has no x term, so its coefficient is 0.")
        self.show(B.line(lhs=r"$[[1|q + 2]]$", rhs=r"$= 0$", colors=c))
        self.show(B.line(lhs=r"$q$", rhs=r"$= -2$"))

        self.click("Compare the constant terms.")
        self.show(B.line(lhs=r"$[[2|p]]$", rhs=r"$= [[2|2q + 10]]$", colors=c))
        self.show(B.line(rhs=r"$= 2(-2) + 10$"))
        self.show(B.line(rhs=r"$= \U{6}$"))
        self.answer(B, opts, (69, 635, 112, 650), "C", x=190)
        self.done()


class S14(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 14"))
        q = Crop(self, 25, (41, 81, 310, 101), 40, 54, 1.45)
        self.add(q.img)
        B = Board(self, x=110, y=q.bottom + 22, eq_x=210, right=940, size=19, pitch=34)
        c = {1: RED, 2: BLUE}

        self.click("Expand the L.H.S.")
        self.hl(q, q.wash(rect=(80, 84, 235, 100), color="yellow"))
        self.show(B.line(lhs=r"L.H.S.", rhs=r"$= (x - 1)(x + 2)$"))
        self.show(B.line(rhs=r"$= x^2 + 2x - x - 2$"))
        self.show(B.line(rhs=r"$= x^2 + [[1|1]]x [[2|-]] [[2|2]]$", colors=c))

        self.click("Write the R.H.S. underneath and compare.")
        self.show(B.line(lhs=r"R.H.S.", rhs=r"$= x^2 + [[1|r]]x + [[2|s]]$", colors=c))
        self.show(B.line(text=r"By comparing like terms,"))
        self.show(B.line(text=r"$\U{r = 1}$  and  $\U{s = -2}$"))
        self.done()


class S25(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 25"))
        q = Crop(self, 29, (41, 75, 422, 94), 40, 54, 1.45)
        self.add(q.img)
        B = Board(self, x=110, y=q.bottom + 22, eq_x=210, right=940, size=19, pitch=34)
        c = {1: RED, 2: BLUE}

        self.click("Expand the R.H.S. and collect the x terms.")
        self.hl(q, q.wash(rect=(262, 77, 420, 92), color="yellow"))
        self.show(B.line(lhs=r"R.H.S.", rhs=r"$= Ax + A + Bx + 2B$"))
        self.show(B.line(rhs=r"$= [[1|(A + B)]]x + [[2|(A + 2B)]]$", colors=c))

        self.click("Compare with 3x + 5.")
        self.show(B.line(text=r"By comparing like terms,"))
        self.show(B.line(text=r"$[[1|A + B = 3]]$  ......(1)", colors=c))
        self.show(B.line(text=r"$[[2|A + 2B = 5]]$  ......(2)", colors=c))

        self.click("Eliminate A: (2) − (1).")
        self.show(B.line(lhs=r"$B$", rhs=r"$= \U{2}$"))

        self.click("Put B = 2 into (1).")
        self.show(B.line(lhs=r"$A + 2$", rhs=r"$= 3$"))
        self.show(B.line(lhs=r"$A$", rhs=r"$= \U{1}$"))
        self.done()
