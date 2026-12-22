"""Group 5 — substitution: put the given values in brackets, then solve for the unknown."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, GREEN, RED, Board, TeachSlide  # noqa: E402
from jm1213_deck_base import GROUPS, make_group_title, make_practice  # noqa: E402

G5Title = make_group_title(5, "Substitution", "Put the values in brackets, then solve", __name__)
G5Practice = make_practice(5, __name__)
GROUP = ["G5Title", "G5Practice", *GROUPS[5]]


class Q29(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 29", 13, (42, 635, 360, 667), (66, 669, 112, 741))
        B = Board(self, x=200, y=stem.bottom + 16, eq_x=330, right=940, size=19, pitch=36)
        c = {1: RED, 2: BLUE}

        self.click("Read the question: s = 6 and t = 3, find u.")
        self.hl(stem, stem.wash(rect=(203, 645, 297, 662), color="yellow"))

        self.click("Substitute, putting each value in brackets.")
        self.show(B.line(text=r"When $s = 6$ and $t = 3$,"))
        self.show(B.line(lhs=r"$[[2|3]]$", rhs=r"$= \dfrac{5[[1|(6)]]}{7 - 3u}$", colors=c))

        self.click("Cross-multiply, then solve.")
        self.show(B.line(lhs=r"$3(7 - 3u)$", rhs=r"$= 30$"))
        self.show(B.line(lhs=r"$7 - 3u$", rhs=r"$= 10$"))
        self.show(B.line(lhs=r"$-3u$", rhs=r"$= 3$"))
        self.show(B.line(lhs=r"$u$", rhs=r"$= \U{-1}$"))
        self.answer(B, opts, (66, 688, 111, 704), "B", x=200)
        self.done()


class Q30(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 30", 14, (42, 101, 553, 150), (66, 151, 116, 223), k=1.25)
        B = Board(self, x=200, y=stem.bottom + 16, eq_x=330, right=940, size=19, pitch=36)

        self.click("No profit means P = 0.")
        self.hl(stem, stem.wash("no profit", "yellow"), stem.wash("how many pairs", "blue"))
        self.show(B.line(text=r"When $P = 0$,"))
        self.show(B.line(lhs=r"$0$", rhs=r"$= \dfrac{255}{4}n - 1530$"))

        self.click("Solve for n.")
        self.show(B.line(lhs=r"$\dfrac{255}{4}n$", rhs=r"$= 1530$"))
        self.show(B.line(lhs=r"$n$", rhs=r"$= 1530 \times \dfrac{4}{255}$"))
        self.show(B.line(rhs=r"$= \U{24}$"))
        self.show(B.line(text=r"$\therefore$ 24 pairs of shoes were sold."))
        self.answer(B, opts, (66, 170, 109, 186), "B", x=200)
        self.done()


class Q31(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 31", 14, (42, 451, 555, 541), (66, 542, 128, 614), k=1.2)
        B = Board(self, x=200, y=stem.bottom + 16, eq_x=320, right=940, size=19, pitch=36)

        self.click("Read the question: K = 72 and v = 6, find the mass m.")
        self.hl(stem, stem.wash("is 72", "yellow"), stem.wash("speed is 6", "yellow"), stem.wash("the mass of the object", "blue"))

        self.click("Substitute into K = ½mv².")
        self.show(B.line(text=r"When $K = 72$ and $v = 6$,"))
        self.show(B.line(lhs=r"$72$", rhs=r"$= \dfrac{1}{2}m(6)^2$"))

        self.click("Simplify and solve.")
        self.show(B.line(lhs=r"$72$", rhs=r"$= 18m$"))
        self.show(B.line(lhs=r"$m$", rhs=r"$= \U{4}$"))
        self.show(B.line(text=r"$\therefore$ The mass of the object is 4 kg."))
        self.answer(B, opts, (66, 561, 120, 577), "B", x=200)
        self.done()


class Q26(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 26", 13, (41, 114, 318, 144), (63, 147, 120, 219))
        B = Board(self, x=200, y=stem.bottom + 16, eq_x=280, right=940, size=19, pitch=40, gap=14)
        c = {1: RED, 2: BLUE}

        self.click("Read the question: b = 6 and c = −3, find a.")
        self.hl(stem, stem.wash(rect=(179, 122, 270, 137), color="yellow"))

        self.click("Substitute with brackets, especially for the negative number.")
        self.show(B.line(text=r"When $b = 6$ and $c = -3$,"))
        self.show(B.line(lhs=r"$a$", rhs=r"$= \dfrac{3[[1|(6)]] - 7}{5 + 2[[2|(-3)]]}$", colors=c))

        self.click("Work out the numerator and the denominator separately.")
        self.show(B.line(rhs=r"$= \dfrac{18 - 7}{5 - 6}$"))
        self.show(B.line(rhs=r"$= \dfrac{11}{-1}$"))
        self.show(B.line(rhs=r"$= \U{-11}$"))
        self.answer(B, opts, (64, 148, 119, 164), "A", x=200)
        self.done()


class Q27(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 27", 13, (41, 262, 436, 282), (65, 284, 108, 389))
        B = Board(self, x=200, y=stem.bottom + 16, eq_x=320, right=940, size=19, pitch=36)
        c = {1: RED, 2: BLUE, 3: GREEN}

        self.click("Read the question: three values are given, find m.")
        self.hl(stem, stem.wash(rect=(142, 264, 223, 280), color="yellow"), stem.wash(rect=(242, 264, 385, 280), color="blue"))

        self.click("Substitute n = 2, u = 8 and v = 2.")
        self.show(B.line(text=r"When $n = 2$, $u = 8$ and $v = 2$,"))
        self.show(B.line(lhs=r"$m[[1|(8)]]$", rhs=r"$= (m + [[2|2]])[[3|(2)]]$", colors=c))

        self.click("Expand, then collect the m terms.")
        self.show(B.line(lhs=r"$8m$", rhs=r"$= 2m + 4$"))
        self.show(B.line(lhs=r"$6m$", rhs=r"$= 4$"))
        self.show(B.line(lhs=r"$m$", rhs=r"$= \U{\dfrac{2}{3}}$"))
        self.answer(B, opts, (66, 321, 106, 350), "B", x=200)
        self.done()


class Q28(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 28", 13, (41, 461, 480, 481), (65, 481, 112, 568))
        B = Board(self, x=200, y=stem.bottom + 16, eq_x=320, right=940, size=19, pitch=36)
        c = {1: RED, 2: BLUE}

        self.click("Read the question: a = 12 and b = 5, find c.")
        self.hl(stem, stem.wash(rect=(141, 463, 230, 479), color="yellow"), stem.wash(rect=(366, 463, 473, 479), color="blue"))

        self.click("Substitute.")
        self.show(B.line(text=r"When $a = 12$ and $b = 5$,"))
        self.show(B.line(lhs=r"$[[1|12]]$", rhs=r"$= [[2|5]](c - 4) + 2$", colors=c))

        self.click("Undo one step at a time: − 2, then ÷ 5, then + 4.")
        self.show(B.line(lhs=r"$10$", rhs=r"$= 5(c - 4)$"))
        self.show(B.line(lhs=r"$2$", rhs=r"$= c - 4$"))
        self.show(B.line(lhs=r"$c$", rhs=r"$= \U{6}$"))
        self.answer(B, opts, (66, 518, 105, 533), "C", x=200)
        self.done()
