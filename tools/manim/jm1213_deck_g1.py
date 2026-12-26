"""Group 1 — factorization by grouping terms (2+2+2, 3+1 and identities)."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, GREEN, PURPLE, RED, Board, Crop, TeachSlide  # noqa: E402
from jm1213_deck_base import GROUPS, make_group_title, make_practice  # noqa: E402

G1Title = make_group_title(1, "Grouping Terms", "Group the terms until a common factor appears", __name__)
G1Practice = make_practice(1, __name__)
GROUP = ["G1Title", "G1Practice", *GROUPS[1]]


class Q6(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 6", 6, (44, 366, 241, 386), (68, 386, 199, 457))
        B = Board(self, x=270, y=stem.bottom + 16, eq_x=300, right=940, size=19, pitch=34)
        c = {1: RED, 2: BLUE, 3: GREEN}

        self.click("Read the question: six terms and no common factor for all of them.")
        self.hl(stem, stem.wash(rect=(69, 369, 239, 383), color="yellow"))
        self.show(B.line(text=r"$hl - kl + hm - km - hn + kn$"))

        self.click("Six terms: group them 2 + 2 + 2, pairing terms with the same second letter.")
        self.show(B.line(rhs=r"$= [[1|(hl - kl)]] + [[2|(hm - km)]] + [[3|(-hn + kn)]]$", colors=c))

        self.click("Take out the common factor of each group: l, m and −n.")
        self.show(B.line(rhs=r"$= [[1|l]](h - k) + [[2|m]](h - k) [[3|-]] [[3|n]](h - k)$", colors=c))

        self.click("Every group now has (h − k): take it out.")
        self.show(B.line(rhs=r"$= [[4|(h - k)]]([[1|l\mkern5mu]] + [[2|m\mkern5mu]] [[3|-]] [[3|n]])$", colors={**c, 4: PURPLE}))
        self.answer(B, opts, (68, 440, 198, 456), "D", x=270)
        self.done()


class Q10(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 10", 7, (41, 503, 213, 526), (65, 526, 213, 616))
        B = Board(self, x=280, y=stem.bottom + 16, eq_x=450, right=940, size=19, pitch=34)

        self.click("Read the question: four terms, grouped 3 + 1.")
        self.hl(stem, stem.wash(rect=(115, 506, 206, 524), color="yellow"))

        self.click("x² + 2x + 1 is a perfect square: group those three terms.")
        self.show(B.line(lhs=r"$x^2 - y^2 + 2x + 1$", rhs=r"$= [[1|(x^2 + 2x + 1)]] - y^2$", colors={1: RED}))

        self.click("Use (a + b)² = a² + 2ab + b².")
        self.show(B.line(rhs=r"$= [[1|(x + 1)^2]] - y^2$", colors={1: RED}))

        self.click("Now a difference of two squares: a² − b² = (a + b)(a − b).")
        self.show(B.line(rhs=r"$= ([[1|x + 1]] + y)([[1|x + 1]] - y)$", colors={1: RED}))

        self.click("Rearrange to match the options.")
        self.show(B.line(rhs=r"$= (x + y + 1)(x - y + 1)$"))
        self.answer(B, opts, (65, 545, 212, 561), "B", x=280)
        self.done()


class S5(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 5"))
        q = Crop(self, 20, (42, 423, 240, 477), 40, 54, 1.35)
        self.add(q.img)
        B = Board(self, x=110, y=q.bottom + 18, eq_x=380, right=940, size=19, pitch=34)

        self.click("(a) Two square terms with a minus sign: difference of two squares.")
        self.hl(q, q.wash(rect=(67, 440, 160, 457), color="yellow"))
        self.show(B.line(part="(a)", lhs=r"$4m^2 - 25n^2$", rhs=r"$= (2m)^2 - (5n)^2$"))
        self.show(B.line(rhs=r"$= \U{(2m - 5n)(2m + 5n)}$"))

        self.click("(b) The first two terms are part (a): group 2 + 2.")
        self.hl(q, q.wash(rect=(67, 458, 227, 475), color="blue"))
        B.space(8)
        self.show(B.line(part="(b)", lhs=r"$4m^2 - 25n^2 + 6m - 15n$",
                         rhs=r"$= [[1|(2m - 5n)]](2m + 5n) + 3[[1|(2m - 5n)]]$", colors={1: RED}))

        self.click("Take out the common factor (2m − 5n).")
        self.show(B.line(rhs=r"$= \U{(2m - 5n)(2m + 5n + 3)}$"))
        self.done()


class Q5(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 5", 6, (44, 139, 240, 159), (68, 171, 199, 241))
        B = Board(self, x=290, y=stem.bottom + 16, eq_x=320, right=940, size=19, pitch=34)
        c = {1: RED, 2: BLUE}

        self.click("Read the question: four terms, grouped 2 + 2.")
        self.hl(stem, stem.wash(rect=(69, 142, 164, 157), color="yellow"))
        self.show(B.line(text=r"$p^2 - q^2 - p - q$"))

        self.click("Take out −1 from the last two terms: both signs inside the bracket change.")
        self.show(B.line(rhs=r"$= [[1|(p^2 - q^2)]] - [[2|(p + q)]]$", colors=c))

        self.click("Difference of two squares: a² − b² = (a + b)(a − b).")
        self.show(B.line(rhs=r"$= [[1|(p + q)(p - q)]] - [[2|(p + q)]]$", colors=c))

        self.click("Take out the common factor (p + q). Remember the 1 that is left.")
        self.show(B.line(rhs=r"$= (p + q)(p - q - 1)$"))
        self.answer(B, opts, (69, 173, 197, 185), "A", x=290)
        self.done()


class Q11(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 11", 8, (41, 88, 243, 111), (65, 112, 193, 200))
        B = Board(self, x=270, y=stem.bottom + 16, eq_x=510, right=940, size=19, pitch=34)
        c = {1: RED, 2: BLUE}

        self.click("Read the question: five terms, so group 3 + 2.")
        self.hl(stem, stem.wash(rect=(117, 91, 237, 108), color="yellow"))

        self.click("The first three terms are a perfect square. Take out −1 from the last two.")
        self.show(B.line(lhs=r"$a^2 - 2ab + b^2 - a + b$", rhs=r"$= [[1|(a^2 - 2ab + b^2)]] - [[2|(a - b)]]$", colors=c))
        self.show(B.line(rhs=r"$= [[1|(a - b)^2]] - [[2|(a - b)]]$", colors=c))

        self.click("Take out the common factor (a − b).")
        self.show(B.line(rhs=r"$= (a - b)(a - b - 1)$"))
        self.answer(B, opts, (65, 113, 192, 128), "A", x=270)
        self.done()


class Q12(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 12", 8, (43, 291, 180, 313), (67, 314, 219, 402))
        B = Board(self, x=290, y=stem.bottom + 16, eq_x=500, right=940, size=19, pitch=34)
        c = {1: RED}

        self.click("Read the question: four terms. The last three hide a perfect square, so group 1 + 3.")
        self.hl(stem, stem.wash(rect=(65, 294, 178, 311), color="yellow"))

        self.click("Take out −1: every sign inside the bracket changes.")
        self.show(B.line(lhs=r"$9 - a^2 - b^2 + 2ab$", rhs=r"$= 9 - [[1|(a^2 - 2ab + b^2)]]$", colors=c))
        self.show(B.line(rhs=r"$= 3^2 - [[1|(a - b)^2]]$", colors=c))

        self.click("Difference of two squares.")
        self.show(B.line(rhs=r"$= [3 - [[1|(a - b)]]][3 + [[1|(a - b)]]]$", colors=c))
        self.show(B.line(rhs=r"$= (3 - a + b)(3 + a - b)$"))
        self.answer(B, opts, (67, 369, 217, 384), "D", x=290)
        self.done()
