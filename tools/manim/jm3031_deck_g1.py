"""Group 1 — basic probability: count the equally likely outcomes, then the favourable ones."""

from manim import LEFT, Circle, FadeIn, LaggedStart, VGroup

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PT, PURPLE, RED, Board, Grid, TeachSlide, at, cards, label, wash_box,
)
from jm3031_deck_base import GROUPS, make_group_title, make_practice

G1Title = make_group_title(1, "Basic probability", "Count every equally likely outcome", __name__)
G1Practice = make_practice(1, __name__)
GROUP = ["G1Title", "G1Practice", *GROUPS[1]]


def ball(x, y, fill, stroke, r=10.5):
    return Circle(radius=r * PT, fill_color=fill, fill_opacity=1, stroke_color=stroke, stroke_width=2.2).move_to(at(x, y))


class Q10(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 10", 5, (40, 525, 576, 562), (64, 582, 122, 725))
        B = Board(self, x=150, y=stem.bottom + 16, eq_x=466, right=662, size=17)

        # 100 numbers 700..799: row = tens digit, column = units digit
        G = Grid(670, 128, [27] * 10, [25] * 10, stroke=0.8, color=GREY)
        nums = {}
        for t in range(10):
            for u in range(10):
                nums[t, u] = G.put(t, u, label(r"%d" % (700 + 10 * t + u), size=9.5))
        cap = label(r'7{\fontspec{Segoe UI Symbol}\symbol{"2663}\symbol{"2665}} from 700 to 799', size=14, color=BLUE).move_to(at(805, 116))
        grid = VGroup(G, cap, *nums.values())
        self.register(grid, "visual")

        self.click("Read the question: the hundreds digit is 7; the other two digits are 0 to 9.")
        f = stem.find("is a 3-digit number")
        self.hl(stem, stem.wash(rect=(66, f[1], f[2], f[3]), color="yellow"),
                stem.wash("are integers from 0 to 9 inclusive", "blue"))

        self.click("List all possible numbers: 700 to 799.")
        self.play(FadeIn(cap), FadeIn(G), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(nums[t, u]) for t in range(10) for u in range(10)], lag_ratio=0.01), run_time=1.2)
        c = {1: PURPLE, 2: RED, 3: BLUE}
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|10]] \times [[2|10]] = [[3|100]]$", colors=c)
        self.show(r1)

        self.click("Favourable outcomes: divisible by 7. Start from 700 = 7 × 100 and add 7 each time.")
        self.hl(stem, stem.wash("divisible by 7", "pink"))
        mult = [n for n in range(700, 800) if n % 7 == 0]
        marks = [wash_box(*G.cell_box((n - 700) // 10, n % 10, inset=1), "green", 0.6) for n in mult]
        self.hl(None, *marks, under=[grid], rt=1.2)
        r2 = B.line(text=r"Multiples of 7: $[[4|700, 707, 714, \ldots, 798]]$", colors={4: GREEN})
        r2b = B.line(text=r"$700 = 7 \times 100,\quad 798 = 7 \times 114$")
        self.show(r2)
        self.show(r2b)

        self.click("Count them: from 7 × 100 to 7 × 114.")
        r3 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= 114 - 100 + 1 = [[6|15]]$", colors={6: GREEN})
        self.show(r3)

        self.click("Denominator: all 100 numbers.")
        r4 = B.line(lhs=r"$\therefore\ P(\text{divisible by } 7)$", rhs=r"$= \dfrac{[[6|15]]}{[[3|100]]}$", colors={3: BLUE, 6: GREEN})
        self.show(r4.untagged(3, 6))
        self.link(r1.tag(3), r4.tag(3))

        self.click("Numerator: the 15 multiples of 7.")
        self.link(r3.tag(6), r4.tag(6))

        self.click("Simplify.")
        self.show(B.line(rhs=r"$= \U{\dfrac{3}{20}}$"))
        self.answer(B, opts, (66, 691, 117, 724), "D")
        self.done()


class Q9(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 9", 5, (40, 290, 576, 328), (64, 348, 122, 490))
        B = Board(self, x=150, y=stem.bottom + 16, eq_x=466, right=662, size=17)

        vals = list(range(805, 897, 7))  # 7 x 115 ... 7 x 128
        top = cards([str(v) for v in vals[:7]], 666, 150, w=34, h=28, gap=4, size=12)
        bot = cards([str(v) for v in vals[7:]], 666, 186, w=34, h=28, gap=4, size=12)
        cap = label(r"Multiples of 7 from 800 to 900", size=14, color=BLUE).move_to(at(799, 134))
        strip = VGroup(cap, top, bot)
        self.register(strip, "visual")

        self.click("Read the question: the middle digit can be 0, 1, ..., 9.")
        f = stem.find("is a 3-digit number")
        self.hl(stem, stem.wash(rect=(66, f[1], f[2], f[3]), color="yellow"),
                stem.wash("is an integer from 0 to 9 inclusive", "blue"))
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|10]]$", colors={1: BLUE})
        self.show(r1)

        self.click("Favourable outcomes: list the multiples of 7 between 800 and 900.")
        self.hl(stem, stem.wash("divisible by 7", "pink"))
        self.show(cap, rt=0.4)
        self.play(LaggedStart(*[FadeIn(c) for c in list(top) + list(bot)], lag_ratio=0.12), run_time=1.4)
        r2 = B.line(text=r"$805 = 7 \times 115,\ 812,\ 819,\ \ldots,\ 896 = 7 \times 128$")
        self.show(r2)

        self.click("Keep only the numbers of the form 8♦9: units digit 9.")
        hit = [i for i, v in enumerate(vals) if v % 10 == 9]
        boxes = [(top if i < 7 else bot)[i % 7] for i in hit]
        self.hl(None, *[wash_box(*_box(b), "green", 0.6) for b in boxes], under=[strip])
        r3 = B.line(text=r"$8\vardiamondsuit 9 = [[2|819]]$ or $[[2|889]]$", colors={2: GREEN})
        self.show(r3)

        self.click("So the middle digit is 1 or 8.")
        r4 = B.line(text=r"$\therefore\ \vardiamondsuit = 1$ or $8$")
        r5 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[3|2]]$", colors={3: GREEN})
        self.show(r4)
        self.show(r5)

        self.click("Denominator: 10 possible digits.")
        r6 = B.line(lhs=r"$\therefore$ The required probability", rhs=r"$= \dfrac{[[3|2]]}{[[1|10]]}$", colors={1: BLUE, 3: GREEN})
        self.show(r6.untagged(1, 3))
        self.link(r1.tag(1), r6.tag(1))

        self.click("Numerator: 2 favourable digits.")
        self.link(r5.tag(3), r6.tag(3))

        self.click("Simplify.")
        self.show(B.line(rhs=r"$= \U{\dfrac{1}{5}}$"))
        self.answer(B, opts, (66, 349, 111, 381), "A")
        self.done()


def _box(card):
    from jm3031_teach import box
    x0, y0, x1, y1 = box(card[0])
    return x0 + 1.5, y0 + 1.5, x1 - 1.5, y1 - 1.5


class Q5(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 5", 4, (40, 75, 576, 112), (64, 132, 120, 274))
        B = Board(self, x=162, y=stem.bottom + 18, eq_x=420, right=600, size=20)

        kinds = [("white", "#ffffff", "#555555", 2, GREY, "blue", "2 white balls"),
                 ("black", "#222222", "#000000", 5, INK, "green", "5 black balls"),
                 ("yellow", "#f7c51e", "#a87d00", 9, GOLD, "yellow", "9 yellow balls"),
                 ("orange", "#f28c28", "#b35a0b", 4, ORANGE, "orange", "4 orange balls")]
        rows, y = [], 150
        for name, fill, stroke, n, col, hl, phrase in kinds:
            word = label(r"%d %s" % (n, name), size=15, color=col)
            word.move_to(at(615, y), aligned_edge=LEFT)
            balls = VGroup(*[ball(712 + 24 * i, y, fill, stroke) for i in range(n)])
            rows.append((word, balls, hl, phrase))
            y += 40
        bag = VGroup(*[VGroup(w, b) for w, b, _, _ in rows])
        self.register(bag, "visual")

        self.click("Read the question: list how many balls of each colour.")
        for word, balls, hl, phrase in rows:
            self.hl(stem, stem.wash(phrase, hl), rt=0.35)
            self.play(FadeIn(word), LaggedStart(*[FadeIn(b, scale=0.6) for b in balls], lag_ratio=0.12), run_time=0.7)

        self.click("Total number of possible outcomes = number of balls.")
        c = {1: GREY, 2: INK, 3: GOLD, 4: ORANGE, 5: BLUE}
        r1 = B.line(lhs=r"Total number of balls", rhs=r"$= [[1|2]] + [[2|5]] + [[3|9]] + [[4|4]]$", colors=c)
        self.show(r1)

        self.click("All 20 balls are equally likely to be drawn.")
        r1b = B.line(rhs=r"$= [[5|20]]$", colors=c)
        self.hl(None, wash_box(605, 132, 935, 292, "blue", 0.2), under=[bag], rt=0.4)
        self.show(r1b)

        self.click("Favourable outcomes: the ball is black or yellow.")
        self.hl(stem, stem.wash("black or yellow", "pink"))
        self.hl(None, wash_box(605, 172, 935, 208, "pink", 0.5), wash_box(605, 212, 935, 248, "pink", 0.5), under=[bag])
        cnt = label(r"$5 + 9 = 14$ favourable", size=15, color=RED)
        cnt.move_to(at(770, 318))
        self.register(cnt, "visual")
        self.show(cnt)

        self.click("Denominator: the total, 20.")
        c2 = {5: BLUE, 6: INK, 7: GOLD, 8: INK}
        r2 = B.line(lhs=r"$\therefore\ P(\text{black or yellow})$",
                    rhs=r"$= \dfrac{[[6|5]] [[8|+]] [[7|9]]}{[[5|20]]}$", colors=c2)
        self.show(r2.untagged(6, 7, 8))
        self.link(r1b.tag(5), r2.tag(5))

        self.click("Numerator: black balls + yellow balls.")
        self.link(VGroup(r1.tag(2), r1.tag(3)), VGroup(r2.tag(6), r2.tag(7)))
        self.show(r2.tag(8), rt=0.3)

        self.click("Simplify the fraction.")
        self.show(B.line(rhs=r"$= \U{\dfrac{7}{10}}$"))
        self.answer(B, opts, (65, 204, 117, 237), "C")
        self.done()
