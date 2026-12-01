"""Group 5 — unknowns: turn the given mean / median / mode into equations or inequalities."""

from manim import FadeIn, LaggedStart, Transform, VGroup

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PINK, PURPLE, RED, Board, Crop, TeachSlide, at, box, cards, label, wash_box,
)
from jm3031_deck_base import GROUPS, make_group_title, make_practice

G5Title = make_group_title(5, "Unknowns", "Use the mean, median and mode to set up equations", __name__)
G5Practice = make_practice(5, __name__)
GROUP = ["G5Title", "G5Practice", *GROUPS[5]]


def card_wash(card, color, opacity=0.55):
    x0, y0, x1, y1 = box(card[0])
    return wash_box(x0 + 1.5, y0 + 1.5, x1 - 1.5, y1 - 1.5, color, opacity)


class Q36(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 36", 14, (40, 562, 525, 670), (64, 688, 170, 760), k=1.2)
        B = Board(self, x=214, y=stem.bottom + 12, eq_x=634, right=940, size=19)
        vals = ["2", "4", "4", "5", "5", "6", "7", "8", "11", "$a$", "$b$"]
        row = cards(vals, 646, 92, w=22, h=26, gap=3, size=13)
        pos = VGroup(*[label(r"%d" % (i + 1), size=9, color=GREY).move_to(at(646 + 11 + 25 * i, 128)) for i in range(11)])
        cap = label(r"11 data", size=12, color=GREY).move_to(at(790, 76))
        vis = VGroup(row, pos, cap)
        self.register(vis, "visual")

        self.click("Read the question: both the mean and the median are 6.")
        self.hl(stem, stem.wash("both the mean and the median", "pink"), stem.wash(rect=(91, 580, 288, 597), color="yellow"))
        self.show(cap, rt=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in row], lag_ratio=0.08), run_time=0.9)

        self.click("Use the mean: set up an equation.")
        self.show(B.line(text=r"$\because$ Mean $= 6$"))
        r2 = B.line(lhs=r"$\dfrac{2+4+4+5+5+6+7+8+11+a+b}{11}$", rhs=r"$= 6$")
        self.show(r2)

        self.click("Solve for a + b.")
        self.show(B.line(lhs=r"$52 + a + b$", rhs=r"$= 66$"))
        self.show(B.line(lhs=r"$a + b$", rhs=r"$= [[1|14]]$", colors={1: RED}))
        self.hl(stem, stem.wash(rect=(66, 653, 146, 668), color="green"))
        self.show(B.line(text=r"$\therefore$ III must be true."))

        self.click("Use the median: with 11 data, the median is the 6th datum.")
        self.clear_board(B)
        self.show(pos, rt=0.5)
        self.hl(None, card_wash(row[5], "pink"), under=[vis])
        self.show(B.line(text=r"$\because$ Median $= 6$ (the 6th datum)"))

        self.click("Five data are already less than 6, so neither a nor b can be less than 6.")
        self.hl(None, *[card_wash(row[i], "#c8c8c8", 0.7) for i in range(5)], under=[vis])
        self.show(B.line(text=r"2, 4, 4, 5, 5 are less than 6."))
        self.show(B.line(text=r"$\therefore\ a \geq 6$ and $b \geq 6$"))
        self.hl(stem, stem.wash(rect=(66, 617, 122, 632), color="green"))
        self.show(B.line(text=r"$\therefore$ I must be true."))

        self.click("Combine a ≥ 6 with a + b = 14.")
        self.show(B.line(lhs=r"$b$", rhs=r"$= 14 - a$", eq_x=300))
        self.show(B.line(rhs=r"$\leq 14 - 6$", eq_x=300))
        self.show(B.line(rhs=r"$= 8$", eq_x=300))
        self.hl(stem, stem.wash(rect=(66, 635, 122, 650), color="green"))
        self.show(B.line(text=r"$\therefore\ b \leq 8$, II must be true."))
        self.answer(B, opts, (66, 743, 156, 758), "D")
        self.done()


class Q31(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 31", 13, (40, 76, 576, 95), (64, 114, 118, 193))
        B = Board(self, x=160, y=stem.bottom + 14, eq_x=430, right=640, size=19)
        given = ["15", "24", "$a$", "$b$", "12", "6"]
        row = cards(given, 664, 120, w=38, h=30, gap=6, size=15)
        cap = label(r"Six numbers", size=13, color=GREY).move_to(at(793, 104))
        vis = VGroup(row, cap)
        self.register(vis, "visual")

        self.click("Read the question: median 14, mode 15.")
        self.hl(stem, stem.wash("median and the mode", "pink"), stem.wash("14 and 15", "yellow"))
        self.show(cap, rt=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in row], lag_ratio=0.1), run_time=0.8)

        self.click("Mode = 15: 15 must appear at least twice, so a or b is 15.")
        self.show(B.line(text=r"$\because$ Mode $= 15$"))
        self.show(B.line(text=r"$\therefore\ a = 15$ or $b = 15$.  Let $a = 15$."))
        self.play(Transform(row[2][1], label(r"15", size=15, color=RED).move_to(row[2][1].get_center())), run_time=0.6)

        self.click("Arrange in ascending order: b lies between 12 and 15.")
        order = [5, 4, 3, 0, 2, 1]  # 6, 12, b, 15, 15, 24
        targets = [row[i].copy().move_to(at(664 + 19 + k * 44, 210)) for k, i in enumerate(order)]
        cap2 = label(r"Ascending order", size=13, color=GREY).move_to(at(793, 176))
        self.register(cap2, "visual")
        sorted_row = VGroup(*targets)
        self.register(sorted_row, "visual")
        self.show(cap2, rt=0.3)
        self.play(*[FadeIn(t) for t in targets], run_time=0.8)
        self.show(B.line(text=r"In ascending order: 6, 12, $b$, 15, 15, 24"))

        self.click("Six data: the median is the mean of the 3rd and 4th data.")
        self.hl(None, card_wash(targets[2], "pink"), card_wash(targets[3], "pink"), under=[sorted_row])
        self.show(B.line(lhs=r"$\dfrac{b + 15}{2}$", rhs=r"$= 14$"))

        self.click("Solve for b.")
        self.show(B.line(lhs=r"$b + 15$", rhs=r"$= 28$"))
        self.show(B.line(lhs=r"$b$", rhs=r"$= 13$"))

        self.click("Add.")
        self.show(B.line(lhs=r"$\therefore\ a + b$", rhs=r"$= 15 + 13 = \U{28}$"))
        self.answer(B, opts, (66, 115, 116, 130), "A")
        self.done()


class Q32(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 32", 13, (40, 259, 505, 313), (64, 333, 112, 412))
        B = Board(self, x=150, y=stem.bottom + 14, eq_x=520, right=940, size=18)
        given = ["10", "7", "6", "7", "5", "2", "$x$", "$y$", "$z$"]
        row = cards(given, 662, 66, w=27, h=28, gap=4, size=14)
        cap = label(r"Nine integers", size=12, color=GREY).move_to(at(800, 52 + 0))
        vis = VGroup(row, cap)
        self.register(vis, "visual")

        self.click("Read the question: mean 7, mode 10.")
        self.hl(stem, stem.wash("mean and the mode", "pink"), stem.wash("7 and 10", "yellow"))
        self.show(cap, rt=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in row], lag_ratio=0.08), run_time=0.8)

        self.click("Mode = 10: 10 must appear more often than 7 (which appears twice).")
        self.show(B.line(text=r"$\because$ Mode $= 10$"))
        self.show(B.line(text=r"$\therefore$ At least two of $x$, $y$ and $z$ are 10.  Let $x = y = 10$."))
        self.play(*[Transform(row[i][1], label(r"10", size=14, color=RED).move_to(row[i][1].get_center())) for i in (6, 7)],
                  run_time=0.6)

        self.click("Mean = 7: set up an equation.")
        self.show(B.line(lhs=r"$\dfrac{10+7+6+7+5+2+10+10+z}{9}$", rhs=r"$= 7$"))

        self.click("Solve for z.")
        self.show(B.line(lhs=r"$57 + z$", rhs=r"$= 63$"))
        self.show(B.line(lhs=r"$z$", rhs=r"$= 6$"))
        self.play(Transform(row[8][1], label(r"6", size=14, color=RED).move_to(row[8][1].get_center())), run_time=0.6)

        self.click("Arrange in ascending order: the median is the 5th datum.")
        srt = cards(["2", "5", "6", "6", "7", "7", "10", "10", "10"], 662, 112, w=27, h=28, gap=4, size=14)
        self.register(srt, "visual")
        self.play(LaggedStart(*[FadeIn(c) for c in srt], lag_ratio=0.08), run_time=0.8)
        self.hl(None, card_wash(srt[4], "pink"), under=[srt])
        self.show(B.line(text=r"In ascending order: 2, 5, 6, 6, 7, 7, 10, 10, 10"))
        self.show(B.line(text=r"$\therefore$ Median $= \U{7}$"))
        self.answer(B, opts, (66, 375, 112, 390), "C")
        self.done()


class Q38(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 38", 15, (40, 331, 472, 456), (64, 476, 124, 556), k=1.2)
        B = Board(self, x=160, y=stem.bottom + 14, eq_x=340, right=940, size=18)
        vals = ["14", "18", "20", "21", "22", "26", "$30 + a$", "34", "35", "37", "37", "39"]
        row1 = cards(vals[:6], 604, 82, w=46, h=28, gap=6, size=14)
        row2 = cards(vals[6:], 604, 134, w=46, h=28, gap=6, size=14)
        pos = VGroup(*[label(r"%d" % (i + 1), size=9, color=GREY).move_to(at(604 + 23 + 52 * (i % 6), 117 + 52 * (i // 6)))
                       for i in range(12)])
        cap = label(r"12 heights in ascending order (cm)", size=12, color=GREY).move_to(at(758, 68))
        vis = VGroup(row1, row2, pos, cap)
        self.register(vis, "visual")

        def leaf(t, y, color):
            return stem.wash(rect=stem.word(t, line_y=y), color=color, pad=2.5)

        self.click("Read the question: the median is 29.5 cm; find the mean.")
        self.hl(stem, stem.wash("median height", "pink"), stem.wash("29.5 cm", "yellow"), stem.wash("mean height", "blue"))

        self.click("Read the diagram: stem 3, leaf a means 30 + a cm.")
        self.hl(stem, leaf("a", 430, "orange"))
        self.show(cap, rt=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in [*row1, *row2]], lag_ratio=0.06), FadeIn(pos), run_time=1.0)

        self.click("12 plants: the median is the mean of the 6th and 7th data.")
        self.hl(None, card_wash(row1[5], "pink"), card_wash(row2[0], "pink"), under=[vis])
        self.hl(stem, leaf("6", 412, "pink"))
        self.show(B.line(text=r"There are 12 plants."))
        self.show(B.line(text=r"Median = mean of the 6th and 7th data"))

        self.click("Set up the equation and solve for a.")
        self.show(B.line(text=r"$\because$ Median height $= 29.5$ cm"))
        self.show(B.line(lhs=r"$\dfrac{26 + (30 + a)}{2}$", rhs=r"$= 29.5$"))
        self.show(B.line(lhs=r"$56 + a$", rhs=r"$= 59$"))
        self.show(B.line(lhs=r"$a$", rhs=r"$= 3$"))
        self.play(Transform(row2[0][1], label(r"33", size=14, color=RED).move_to(row2[0][1].get_center())), run_time=0.6)

        self.click("Mean = sum of the 12 heights ÷ 12.")
        self.clear_board(B)
        self.show(B.line(lhs=r"Mean height", rhs=r"$= \dfrac{14+18+20+21+22+26+33+34+35+37+37+39}{12}$ cm", eq_x=296))
        self.show(B.line(rhs=r"$= \dfrac{336}{12}$ cm", eq_x=296))
        self.show(B.line(rhs=r"$= \U{28 \text{ cm}}$", eq_x=296))
        self.answer(B, opts, (66, 498, 122, 514), "B")
        self.done()
