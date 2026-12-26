"""Group 3 — proving and determining identities (including the fraction type)."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, GREEN, PURPLE, RED, Board, Crop, TeachSlide  # noqa: E402
from jm1213_deck_base import GROUPS, make_group_title, make_practice  # noqa: E402

G3Title = make_group_title(3, "Proving and Determining Identities", "Work out the L.H.S. and the R.H.S. separately", __name__)
G3Practice = make_practice(3, __name__)
GROUP = ["G3Title", "G3Practice", *GROUPS[3]]


class Q17(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 17", 10, (42, 110, 320, 182), (66, 183, 160, 272))
        B = Board(self, x=440, y=62, eq_x=560, right=940, size=18, pitch=29, gap=6)

        self.click("Statement I: expand the L.H.S.")
        self.hl(stem, stem.wash(rect=(66, 128, 220, 144), color="yellow"))
        self.show(B.line(part="I.", lhs=r"L.H.S.", rhs=r"$= (x + 1)(x - 1) = x^2 - 1$"))
        self.show(B.line(rhs=r"$\neq x^2 + 1$ (R.H.S.)"))
        self.show(B.line(text=r"$\therefore$ I is [[1|not]] an identity.", colors={1: RED}))

        self.click("Statement II is an equation: it is only true when x = 1.")
        self.hl(stem, stem.wash(rect=(66, 146, 179, 162), color="blue"))
        B.space(6)
        self.show(B.line(part="II.", text=r"Only true when $x = 1$."))
        self.show(B.line(text=r"$\therefore$ II is [[1|not]] an identity.", colors={1: RED}))

        self.click("Statement III: expand both sides.")
        self.hl(stem, stem.wash(rect=(66, 163, 197, 180), color="green"))
        B.space(6)
        self.show(B.line(part="III.", lhs=r"L.H.S.", rhs=r"$= (x - 2)^2 = x^2 - 4x + 4$"))
        self.show(B.line(lhs=r"R.H.S.", rhs=r"$= (2 - x)^2 = 4 - 4x + x^2$"))
        self.show(B.line(text=r"$\because$ L.H.S. $=$ R.H.S. for every $x$"))
        self.show(B.line(text=r"$\therefore$ III [[1|is]] an identity.", colors={1: GREEN}))
        self.answer(B, opts, (66, 220, 132, 235), "C", x=440)
        self.done()


class S16(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 16"))
        q = Crop(self, 26, (43, 97, 338, 115), 40, 54, 1.45)
        self.add(q.img)
        B = Board(self, x=110, y=q.bottom + 22, eq_x=210, right=940, size=19, pitch=32)

        self.click("Prove: simplify the L.H.S. on its own.")
        self.hl(q, q.wash(rect=(121, 99, 195, 113), color="yellow"))
        self.show(B.line(lhs=r"L.H.S.", rhs=r"$= 10 - 2(x + 4)$"))
        self.show(B.line(rhs=r"$= 10 - 2x - 8$"))
        self.show(B.line(rhs=r"$= [[1|-2x + 2]]$", colors={1: RED}))

        self.click("Then simplify the R.H.S. on its own.")
        self.hl(q, q.wash(rect=(207, 99, 265, 113), color="blue"))
        self.show(B.line(lhs=r"R.H.S.", rhs=r"$= -2(x - 1)$"))
        self.show(B.line(rhs=r"$= [[1|-2x + 2]]$", colors={1: RED}))

        self.click("They are the same: conclude with ≡.")
        self.show(B.line(text=r"$\because$ L.H.S. $=$ R.H.S."))
        self.show(B.line(text=r"$\therefore\ 10 - 2(x + 4) \equiv -2(x - 1)$"))
        self.done()


class S23(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 23"))
        q = Crop(self, 28, (42, 297, 418, 330), 40, 54, 1.4)
        self.add(q.img)
        L = Board(self, x=110, y=q.bottom + 20, eq_x=200, right=520, size=19, pitch=44, gap=14)
        R = Board(self, x=580, y=q.bottom + 20, eq_x=670, right=940, size=19, pitch=44, gap=14)

        self.click("Determine: the L.H.S. has fractions, so use the L.C.M. of 6 and 9, which is 18.")
        self.hl(q, q.wash(rect=(226, 299, 298, 328), color="yellow"))
        self.show(L.line(lhs=r"L.H.S.", rhs=r"$= \dfrac{m + 2}{6} - \dfrac{4m + 1}{9}$"))
        self.show(L.line(rhs=r"$= \dfrac{[[1|3]](m + 2)}{18} - \dfrac{[[1|2]](4m + 1)}{18}$", colors={1: RED}))

        self.click("Expand carefully: the minus sign changes both signs in the second bracket.")
        self.show(L.line(rhs=r"$= \dfrac{3m + 6 - 8m\mkern5mu [[1|-]] [[1|2]]}{18}$", colors={1: RED}))
        self.show(L.line(rhs=r"$= \dfrac{-5m + 4}{18}$"))

        self.click("Compare with the R.H.S.")
        self.hl(q, q.wash(rect=(312, 299, 344, 328), color="blue"))
        self.show(R.line(lhs=r"R.H.S.", rhs=r"$= \dfrac{5m - 4}{18}$"))
        self.show(R.line(text=r"$\because$ L.H.S. $\neq$ R.H.S."))
        self.show(R.line(text=r"$\therefore$ It is [[1|not]] an identity.", colors={1: RED}))

        self.click("Check with a number: m = 0 gives 4/18 on the left but −4/18 on the right.")
        R.space(10)
        self.show(R.line(text=r"Check: put $m = 0$,", size=17))
        self.show(R.line(text=r"L.H.S. $= \dfrac{4}{18}$,  R.H.S. $= -\dfrac{4}{18}$", size=17))
        self.done()


class Q18(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 18", 10, (41, 383, 312, 473), (66, 475, 162, 563))
        B = Board(self, x=440, y=62, eq_x=560, right=940, size=18, pitch=29, gap=8)
        c = {1: GREEN, 2: RED}

        self.click("Statement I: put the L.H.S. over the common denominator x.")
        self.hl(stem, stem.wash(rect=(66, 405, 164, 434), color="yellow"))
        self.show(B.line(part="I.", lhs=r"L.H.S.", rhs=r"$= \dfrac{1}{x} - \dfrac{x}{x} = \dfrac{1 - x}{x} =$ R.H.S."))
        self.show(B.line(text=r"$\therefore$ I [[1|is]] an identity.", colors=c))

        self.click("Statement II: expand. The x terms do not cancel.")
        self.hl(stem, stem.wash(rect=(66, 438, 236, 454), color="blue"))
        B.space(6)
        self.show(B.line(part="II.", lhs=r"L.H.S.", rhs=r"$= ax^2 - abx + bx - b^2$"))
        self.show(B.line(rhs=r"$\neq ax^2 - b^2$ (R.H.S.)"))
        self.show(B.line(text=r"$\therefore$ II is [[2|not]] an identity.", colors=c))

        self.click("Statement III: one value of x that fails is enough. Try x = 0.")
        self.hl(stem, stem.wash(rect=(66, 456, 182, 472), color="pink"))
        B.space(6)
        self.show(B.line(part="III.", text=r"Put $x = 0$,"))
        self.show(B.line(lhs=r"L.H.S.", rhs=r"$= 2(0)^2 - 3(0) + 1 = 1$"))
        self.show(B.line(rhs=r"$\neq 0$ (R.H.S.)"))
        self.show(B.line(text=r"$\therefore$ III is [[2|not]] an identity.", colors=c))
        self.answer(B, opts, (66, 475, 126, 490), "A", x=440)
        self.done()


class Q19(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 19", 10, (41, 637, 409, 669), (67, 671, 204, 761))
        B = Board(self, x=300, y=stem.bottom + 18, eq_x=390, right=940, size=19, pitch=36, gap=14)
        c = {1: RED}

        self.click("Simplify the L.H.S. by cancelling (x − 2).")
        self.hl(stem, stem.wash(rect=(271, 639, 373, 668), color="yellow"))
        self.show(B.line(lhs=r"L.H.S.", rhs=r"$= \dfrac{(x + 1)[[1|(x - 2)]]}{[[1|x - 2]]}$", colors=c))
        self.show(B.line(rhs=r"$= x + 1 =$ R.H.S.  (when $x \neq 2$)"))

        self.click("Cancelling is only allowed when x − 2 is not 0.")
        self.show(B.line(text=r"When $x = 2$, the denominator is [[1|0]],", colors=c))
        self.show(B.line(text=r"so the fraction is undefined."))
        self.show(B.line(text=r"$\therefore$ It holds for any value except 2."))
        self.answer(B, opts, (68, 744, 196, 760), "E", x=300)
        self.done()


class S24(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 24"))
        q = Crop(self, 28, (41, 564, 424, 595), 40, 54, 1.4)
        self.add(q.img)
        L = Board(self, x=70, y=q.bottom + 20, eq_x=160, right=470, size=19, pitch=44, gap=14)
        R = Board(self, x=490, y=q.bottom + 20, eq_x=580, right=944, size=19, pitch=44, gap=14)
        c = {1: RED, 2: PURPLE}

        self.click("L.H.S.: the common denominator is 6.")
        self.hl(q, q.wash(rect=(228, 566, 281, 594), color="yellow"))
        self.show(L.line(lhs=r"L.H.S.", rhs=r"$= 2r - \dfrac{5r - 10}{6}$"))
        self.show(L.line(rhs=r"$= \dfrac{[[1|6]](2r)}{6} - \dfrac{5r - 10}{6}$", colors=c))

        self.click("The minus sign changes both signs in the numerator.")
        self.show(L.line(rhs=r"$= \dfrac{12r - 5r [[1|+]] [[1|10]]}{6}$", colors=c))
        self.show(L.line(rhs=r"$= [[2|\dfrac{7r + 10}{6}]]$", colors=c))

        self.click("R.H.S.: the L.C.M. of 3 and 2 is 6.")
        self.hl(q, q.wash(rect=(295, 566, 353, 594), color="blue"))
        self.show(R.line(lhs=r"R.H.S.", rhs=r"$= \dfrac{8r - 1}{3} + \dfrac{4 - 3r}{2}$"))
        self.show(R.line(rhs=r"$= \dfrac{[[1|2]](8r - 1)}{6} + \dfrac{[[1|3]](4 - 3r)}{6}$", colors=c))

        self.click("Expand and simplify.")
        self.show(R.line(rhs=r"$= \dfrac{16r - 2 + 12 - 9r}{6}$"))
        self.show(R.line(rhs=r"$= [[2|\dfrac{7r + 10}{6}]]$", colors=c))

        self.click("Both sides are the same: conclude.")
        self.show(R.line(text=r"$\because$ L.H.S. $=$ R.H.S."))
        self.show(R.line(text=r"$\therefore$ It is an identity."))
        self.done()
