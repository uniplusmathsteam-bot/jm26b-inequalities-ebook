"""Group 4 — algebraic fractions: factorize and cancel, use the L.C.M., mixed operations."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, GREEN, RED, Board, Crop, TeachSlide  # noqa: E402
from jm1213_deck_base import GROUPS, make_group_title, make_practice  # noqa: E402

G4Title = make_group_title(4, "Algebraic Fractions", "Factorize first, then cancel or use the L.C.M.", __name__)
G4Practice = make_practice(4, __name__)
GROUP = ["G4Title", "G4Practice", *GROUPS[4]]


class Q22(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 22", 11, (42, 511, 254, 544), (66, 546, 199, 687))
        B = Board(self, x=290, y=stem.bottom + 16, eq_x=320, right=940, size=19, pitch=50, gap=14)
        c = {1: RED, 2: BLUE, 3: GREEN}

        self.click("Read the question: multiply two fractions. Factorize everything first.")
        self.hl(stem, stem.wash(rect=(114, 512, 253, 542), color="yellow"))
        self.show(B.line(text=r"$\dfrac{3a^2 + 6ab}{a^2 + 2ab - ab - 2b^2} \times \dfrac{4a - 4b}{9a^2}$"))

        self.click("Numerators: take out the common factors 3a and 4.")
        self.show(B.line(rhs=r"$= \dfrac{[[1|3a(a + 2b)]]}{a^2 + 2ab - ab - 2b^2} \times \dfrac{[[1|4(a - b)]]}{9a^2}$", colors=c))

        self.click("Denominator: four terms, group 2 + 2.")
        self.show(B.line(rhs=r"$= \dfrac{3a(a + 2b)}{[[2|a(a + 2b) - b(a + 2b)]]} \times \dfrac{4(a - b)}{9a^2}$", colors=c))
        self.show(B.line(rhs=r"$= \dfrac{3a[[3|(a + 2b)]]}{[[3|(a + 2b)]](a - b)} \times \dfrac{4(a - b)}{9a^2}$", colors=c))

        self.click("Cancel the common factors (a + 2b), (a − b) and 3a.")
        self.show(B.line(rhs=r"$= \U{\dfrac{4}{3a}}$"))
        self.answer(B, opts, (66, 548, 109, 577), "A", x=290)
        self.done()


class Q24(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 24", 12, (42, 319, 141, 352), (66, 366, 133, 506))
        B = Board(self, x=230, y=stem.bottom + 16, eq_x=410, right=940, size=19, pitch=50, gap=14)

        self.click("Subtract: the L.C.M. of the denominators is (4k + 1)(4k − 1).")
        self.hl(stem, stem.wash(rect=(66, 321, 139, 350), color="yellow"))
        self.show(B.line(lhs=r"$\dfrac{7}{4k + 1} - \dfrac{2}{4k - 1}$",
                         rhs=r"$= \dfrac{7(4k - 1) [[1|-]] 2(4k + 1)}{(4k + 1)(4k - 1)}$", colors={1: RED}))

        self.click("Expand: the minus sign applies to the whole second bracket.")
        self.show(B.line(rhs=r"$= \dfrac{28k - 7 [[1|-]] [[1|8k - 2]]}{(4k)^2 - 1^2}$", colors={1: RED}))

        self.click("Simplify.")
        self.show(B.line(rhs=r"$= \U{\dfrac{20k - 9}{16k^2 - 1}}$"))
        self.answer(B, opts, (66, 367, 133, 397), "A", x=230)
        self.done()


class S45(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 45"))
        q = Crop(self, 37, (41, 427, 236, 458), 40, 54, 1.5)
        self.add(q.img)
        B = Board(self, x=110, y=q.bottom + 16, eq_x=140, right=940, size=19, pitch=50, gap=13)
        c = {1: RED, 2: BLUE}

        self.click("Multiply before subtracting.")
        self.hl(q, q.wash(rect=(115, 429, 192, 456), color="yellow"))
        self.show(B.line(text=r"$\dfrac{3p - 3q}{6p^2 + 6pq} \times \dfrac{p^2}{p - q} - \dfrac{1}{p + q}$"))

        self.click("Take out the common factors 3 and 6p.")
        self.show(B.line(rhs=r"$= \dfrac{[[1|3(p - q)]]}{[[1|6p(p + q)]]} \times \dfrac{p^2}{p - q} - \dfrac{1}{p + q}$", colors=c))

        self.click("Cancel (p − q) and 3p.")
        self.show(B.line(rhs=r"$= \dfrac{p}{2(p + q)} - \dfrac{1}{p + q}$"))

        self.click("The L.C.M. of the denominators is 2(p + q).")
        self.show(B.line(rhs=r"$= \dfrac{p}{2(p + q)} - \dfrac{[[2|2]]}{[[2|2]](p + q)}$", colors=c))

        self.click("Subtract the numerators.")
        self.show(B.line(rhs=r"$= \U{\dfrac{p - 2}{2(p + q)}}$"))
        self.done()


class Q21(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 21", 11, (41, 312, 208, 345), (65, 349, 153, 488))
        B = Board(self, x=250, y=stem.bottom + 16, eq_x=280, right=940, size=19, pitch=50, gap=14)
        c = {1: RED}

        self.click("Read the question: a division.")
        self.hl(stem, stem.wash(rect=(114, 313, 199, 344), color="yellow"))
        self.show(B.line(text=r"$\dfrac{2xy}{3x - 4y} \div \dfrac{y^2}{4y - 3x}$"))

        self.click("Change ÷ into × the reciprocal.")
        self.show(B.line(rhs=r"$= \dfrac{2xy}{3x - 4y} \times \dfrac{4y - 3x}{y^2}$"))

        self.click("4y − 3x is the negative of 3x − 4y.")
        self.show(B.line(rhs=r"$= \dfrac{2xy}{3x - 4y} \times \dfrac{[[1|-(3x - 4y)]]}{y^2}$", colors=c))

        self.click("Cancel (3x − 4y) and y. Keep the minus sign.")
        self.show(B.line(rhs=r"$= \U{-\dfrac{2x}{y}}$"))
        self.answer(B, opts, (66, 385, 119, 415), "B", x=250)
        self.done()


class Q25(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 25", 12, (41, 583, 141, 613), (65, 619, 133, 757))
        B = Board(self, x=230, y=stem.bottom + 16, eq_x=410, right=940, size=19, pitch=50, gap=14)
        c = {1: RED}

        self.click("Subtract: the L.C.M. of the denominators is (2k + 5)(2k − 5).")
        self.hl(stem, stem.wash(rect=(66, 584, 126, 611), color="yellow"))
        self.show(B.line(lhs=r"$\dfrac{6}{2k + 5} - \dfrac{3}{2k - 5}$",
                         rhs=r"$= \dfrac{6(2k - 5) [[1|-]] 3(2k + 5)}{(2k + 5)(2k - 5)}$", colors=c))

        self.click("Expand: the minus sign applies to the whole second bracket.")
        self.show(B.line(rhs=r"$= \dfrac{12k - 30 [[1|-]] [[1|6k - 15]]}{(2k)^2 - 5^2}$", colors=c))

        self.click("Simplify.")
        self.show(B.line(rhs=r"$= \U{\dfrac{6k - 45}{4k^2 - 25}}$"))
        self.answer(B, opts, (66, 620, 133, 649), "A", x=230)
        self.done()


class S46(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 46"))
        q = Crop(self, 38, (43, 92, 240, 121), 40, 54, 1.5)
        self.add(q.img)
        B = Board(self, x=110, y=q.bottom + 16, eq_x=140, right=940, size=19, pitch=50, gap=13)
        c = {1: RED, 2: BLUE}

        self.click("Divide before subtracting.")
        self.hl(q, q.wash(rect=(117, 94, 197, 119), color="yellow"))
        self.show(B.line(text=r"$\dfrac{(m + n)^2}{m^2 - n^2} \div \dfrac{m + n}{m - n} - \dfrac{m}{m + n}$"))

        self.click("Factorize m² − n² (difference of two squares). Change ÷ into × the reciprocal.")
        self.show(B.line(rhs=r"$= \dfrac{(m + n)^2}{[[1|(m + n)(m - n)]]} \times [[2|\dfrac{m - n}{m + n}]] - \dfrac{m}{m + n}$", colors=c))

        self.click("Everything in the product cancels, which leaves 1, not 0.")
        self.show(B.line(rhs=r"$= [[1|1]] - \dfrac{m}{m + n}$", colors=c))

        self.click("Write 1 with the denominator m + n.")
        self.show(B.line(rhs=r"$= \dfrac{[[1|m + n]]}{[[1|m + n]]} - \dfrac{m}{m + n}$", colors=c))

        self.click("Subtract the numerators.")
        self.show(B.line(rhs=r"$= \U{\dfrac{n}{m + n}}$"))
        self.done()
