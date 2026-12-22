"""Group 6 — change of subject: clear fractions, collect the subject on one side, factorize, divide."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, RED, Board, Crop, TeachSlide  # noqa: E402
from jm1213_deck_base import GROUPS, make_group_title, make_practice  # noqa: E402

G6Title = make_group_title(6, "Change of Subject", "Collect the subject on one side, then factorize", __name__)
G6Practice = make_practice(6, __name__)
GROUP = ["G6Title", "G6Practice", *GROUPS[6]]


class Q33(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 33", 15, (45, 333, 241, 353), (69, 354, 134, 495))
        B = Board(self, x=240, y=stem.bottom + 16, eq_x=400, right=940, size=19, pitch=38)
        c = {1: RED, 2: BLUE}

        self.click("Make v the subject. First expand both sides.")
        self.hl(stem, stem.wash(rect=(82, 336, 195, 351), color="yellow"))
        self.show(B.line(lhs=r"$u(u + v)$", rhs=r"$= 5(v - u)$"))
        self.show(B.line(lhs=r"$u^2 + [[1|uv]]$", rhs=r"$= [[1|5v\mkern5mu]] - 5u$", colors=c))

        self.click("Move the v terms to one side and the other terms to the other side.")
        self.show(B.line(lhs=r"$u^2 + 5u$", rhs=r"$= [[1|5v - uv]]$", colors=c))

        self.click("Take out the common factor v.")
        self.show(B.line(lhs=r"$u^2 + 5u$", rhs=r"$= [[1|v]](5 - u)$", colors=c))

        self.click("Divide both sides by (5 − u).")
        self.show(B.line(lhs=r"$v$", rhs=r"$= \U{\dfrac{u^2 + 5u}{5 - u}}$"))
        self.answer(B, opts, (69, 428, 134, 458), "C", x=240)
        self.done()


class Q37(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 37", 17, (45, 85, 189, 118), (69, 121, 127, 263))
        B = Board(self, x=230, y=stem.bottom + 16, eq_x=400, right=940, size=19, pitch=48, gap=14)
        c = {1: RED}

        self.click("Make y the subject. Keep the y term alone on one side.")
        self.hl(stem, stem.wash(rect=(82, 87, 137, 116), color="yellow"))
        self.show(B.line(lhs=r"$\dfrac{a}{x} - [[1|\dfrac{b}{y}]]$", rhs=r"$= 6$", colors=c))
        self.show(B.line(lhs=r"$\dfrac{a}{x} - 6$", rhs=r"$= [[1|\dfrac{b}{y}]]$", colors=c))

        self.click("Combine the left side into one fraction.")
        self.show(B.line(lhs=r"$\dfrac{a - 6x}{x}$", rhs=r"$= \dfrac{b}{y}$"))

        self.click("Divide both sides by b, then take the reciprocal.")
        self.show(B.line(lhs=r"$\dfrac{a - 6x}{bx}$", rhs=r"$= \dfrac{1}{y}$"))
        self.show(B.line(lhs=r"$y$", rhs=r"$= \U{\dfrac{bx}{a - 6x}}$"))
        self.answer(B, opts, (69, 162, 122, 187), "B", x=230)
        self.done()


class S38(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 38"))
        q = Crop(self, 35, (42, 99, 303, 131), 40, 54, 1.45)
        self.add(q.img)
        B = Board(self, x=110, y=q.bottom + 20, eq_x=260, right=940, size=19, pitch=40)
        c = {1: RED}

        self.click("Make y the subject: first clear the fraction (multiply both sides by y).")
        self.hl(q, q.wash(rect=(240, 100, 296, 129), color="yellow"))
        self.show(B.line(lhs=r"$k$", rhs=r"$= \dfrac{3x - y}{y}$"))
        self.show(B.line(lhs=r"$k[[1|y]]$", rhs=r"$= 3x - [[1|y]]$", colors=c))

        self.click("Collect the y terms on one side.")
        self.show(B.line(lhs=r"$k[[1|y\mkern5mu]] + [[1|y]]$", rhs=r"$= 3x$", colors=c))

        self.click("Factorize y, then divide.")
        self.show(B.line(lhs=r"$(k + 1)[[1|y]]$", rhs=r"$= 3x$", colors=c))
        self.show(B.line(lhs=r"$y$", rhs=r"$= \U{\dfrac{3x}{k + 1}}$"))
        self.done()


class Q34(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 34", 15, (41, 554, 250, 573), (65, 574, 126, 663))
        B = Board(self, x=220, y=stem.bottom + 16, eq_x=360, right=940, size=19, pitch=38)
        c = {1: RED}

        self.click("Make x the subject. First expand both sides.")
        self.hl(stem, stem.wash(rect=(80, 556, 199, 572), color="yellow"))
        self.show(B.line(lhs=r"$k(k - 5x)$", rhs=r"$= x(1 - 5k)$"))
        self.show(B.line(lhs=r"$k^2 - [[1|5kx]]$", rhs=r"$= x - [[1|5kx]]$", colors=c))

        self.click("−5kx is on both sides, so it cancels.")
        self.show(B.line(lhs=r"$k^2$", rhs=r"$= x$"))
        self.show(B.line(lhs=r"$x$", rhs=r"$= \U{k^2}$"))
        self.answer(B, opts, (66, 610, 112, 626), "C", x=220)
        self.done()


class Q35(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 35", 16, (41, 96, 194, 126), (65, 132, 131, 272))
        B = Board(self, x=220, y=stem.bottom + 14, eq_x=360, right=940, size=18, pitch=32, gap=11)
        c = {1: RED}

        self.click("Make p the subject. Keep the fraction with p alone.")
        self.hl(stem, stem.wash(rect=(80, 97, 143, 125), color="yellow"))
        self.show(B.line(lhs=r"$q$", rhs=r"$= 7 - [[1|\dfrac{3}{p + 2}]]$", colors=c))
        self.show(B.line(lhs=r"$[[1|\dfrac{3}{p + 2}]]$", rhs=r"$= 7 - q$", colors=c))

        self.click("Take the reciprocal of both sides, then multiply by 3.")
        self.show(B.line(lhs=r"$p + 2$", rhs=r"$= \dfrac{3}{7 - q}$"))
        self.show(B.line(lhs=r"$p$", rhs=r"$= \dfrac{3}{7 - q} - 2$"))

        self.click("Combine into one fraction to match the options.")
        self.show(B.line(rhs=r"$= \dfrac{3 - 2(7 - q)}{7 - q}$"))
        self.show(B.line(rhs=r"$= \U{\dfrac{2q - 11}{7 - q}}$"))
        self.answer(B, opts, (66, 133, 130, 162), "A", x=220)
        self.done()


class Q38(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 38", 17, (41, 412, 177, 444), (65, 448, 128, 590))
        B = Board(self, x=220, y=stem.bottom + 16, eq_x=360, right=940, size=19, pitch=36)
        c = {1: RED}

        self.click("Make y the subject. First cross-multiply to clear the fractions.")
        self.hl(stem, stem.wash(rect=(80, 413, 127, 443), color="yellow"))
        self.show(B.line(lhs=r"$\dfrac{a}{y}$", rhs=r"$= \dfrac{2b}{2 - y}$"))
        self.show(B.line(lhs=r"$a(2 - y)$", rhs=r"$= 2by$"))

        self.click("Expand, then move every y term to one side.")
        self.show(B.line(lhs=r"$2a - [[1|ay]]$", rhs=r"$= [[1|2by]]$", colors=c))
        self.show(B.line(lhs=r"$2a$", rhs=r"$= [[1|ay + 2by]]$", colors=c))

        self.click("Take out y, then divide.")
        self.show(B.line(lhs=r"$2a$", rhs=r"$= [[1|y]](a + 2b)$", colors=c))
        self.show(B.line(lhs=r"$y$", rhs=r"$= \U{\dfrac{2a}{a + 2b}}$"))
        self.answer(B, opts, (66, 522, 125, 552), "C", x=220)
        self.done()
