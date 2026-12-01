"""Group 2 — tabulation: list two-stage outcomes in a table, then count."""

from manim import Create, FadeIn, FadeOut, LaggedStart, Line, VGroup

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PT, PURPLE, RED, Board, Crop, Grid, TeachSlide, at, label, wash_box,
)
from jm3031_deck_base import GROUPS, make_group_title, make_practice

G2Title = make_group_title(2, "Tabulation", "Two-stage outcomes in a table", __name__)
G2Practice = make_practice(2, __name__)
GROUP = ["G2Title", "G2Practice", *GROUPS[2]]


class S10(TeachSlide):
    def construct(self):
        k = 1.2
        title = self.title("Short Question 10")
        stem = Crop(self, 22, (40, 292, 335, 309), 40, 54, k)
        fig = Crop(self, 22, (190, 320, 420, 443), 664, 52, k)
        pa = Crop(self, 22, (64, 472, 560, 507), 40, stem.bottom + 6, k)
        pb = Crop(self, 22, (64, 508, 562, 543), 40, pa.bottom + 2, k)
        self.add(title, stem.img, fig.img, pa.img, pb.img)

        # outcome table: rows = wrapping paper, columns = ribbon
        paper = [("R", 10), ("Y", 8), ("B", 9)]
        ribbon = [("G", 8), ("R", 12), ("Y", 4)]
        T = Grid(674, 262, [70, 68, 68, 68], [36, 36, 36, 36])
        top = label(r"Ribbon", size=15, color=PURPLE).move_to(at(674 + 70 + 102, 248))
        side = label(r"Paper", size=15, color=BLUE).rotate(1.5708).move_to(at(661, 262 + 36 + 54))
        heads = VGroup()
        for j, (c, p) in enumerate(ribbon):
            heads.add(T.put(0, j + 1, label(r"%s ($\$%d$)" % (c, p), size=13, color=PURPLE)))
        for i, (c, p) in enumerate(paper):
            heads.add(T.put(i + 1, 0, label(r"%s ($\$%d$)" % (c, p), size=13, color=BLUE)))
        cells = {}
        for i, (cp, pp) in enumerate(paper):
            for j, (cr, pr) in enumerate(ribbon):
                cells[i, j] = T.put(i + 1, j + 1, label(r"$\$%d$" % (pp + pr), size=15))
        table = VGroup(T, top, side, heads, *cells.values())
        self.register(table, "visual")

        B = Board(self, x=80, y=pb.bottom + 16, eq_x=452, right=645, size=20)

        self.click("(a) Read the price list: 3 wrapping papers and 3 ribbons.")
        self.hl(pa, pa.wash("pays more than $15", "pink"))
        self.hl(fig, fig.wash(rect=(203, 352, 296, 434), color="blue"), fig.wash(rect=(299, 352, 391, 434), color="purple"))

        self.click("List every combination of paper and ribbon in a table.")
        self.play(Create(T.lines), FadeIn(top), FadeIn(side), run_time=0.8)
        self.show(heads, rt=0.6)

        self.click("Fill in the total cost of each combination.")
        for i in range(3):
            self.play(LaggedStart(*[FadeIn(cells[i, j]) for j in range(3)], lag_ratio=0.25), run_time=0.6)

        self.click("Total number of possible outcomes.")
        c = {1: BLUE, 2: PURPLE, 3: RED}
        r1 = B.line(part="(a)", lhs=r"Number of possible outcomes", rhs=r"$= [[1|3]] \times [[2|3]] = [[3|9]]$", colors=c)
        self.show(r1)

        self.click("Favourable outcomes: total cost more than $15.")
        more = [(i, j) for i in range(3) for j in range(3) if paper[i][1] + ribbon[j][1] > 15]
        more_w = [wash_box(*T.cell_box(i + 1, j + 1), "green", 0.55) for i, j in more]
        self.hl(None, *more_w, under=[table])
        r2 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[4|%d]]$" % len(more), colors={4: GREEN})
        self.show(r2)

        self.click("Denominator: all 9 outcomes.")
        c3 = {3: RED, 4: GREEN}
        r3 = B.line(lhs=r"$\therefore$ The required probability", rhs=r"$= \dfrac{[[4|6]]}{[[3|9]]}$", colors=c3)
        self.show(r3.untagged(3, 4))
        self.link(r1.tag(3), r3.tag(3))

        self.click("Numerator: the 6 favourable outcomes.")
        self.link(r2.tag(4), r3.tag(4))

        self.click("Simplify.")
        r4 = B.line(rhs=r"$= \U{\dfrac{2}{3}}$")
        self.show(r4)

        self.click("(b) Different colours: remove RR and YY.")
        self.clear_board(B)
        self.play(*[FadeOut(w) for w in more_w], run_time=0.4)
        self.hl(pb, pb.wash("different colours", "pink"), pb.wash("less than $20", "yellow"))
        same = [(0, 1), (1, 2)]
        cross = VGroup()
        for i, j in same:
            x0, y0, x1, y1 = T.cell_box(i + 1, j + 1, inset=6)
            cross.add(Line(at(x0, y0), at(x1, y1), color=RED, stroke_width=3), Line(at(x0, y1), at(x1, y0), color=RED, stroke_width=3))
        self.register(cross, "visual")
        self.play(Create(cross), *[cells[s].animate.set_opacity(0.35) for s in same], run_time=0.8)
        c = {1: RED, 2: GREY, 3: BLUE}
        r5 = B.line(part="(b)", lhs=r"Number of possible outcomes", rhs=r"$= [[1|9]] - [[2|2]] = [[3|7]]$", colors=c)
        self.show(r5)

        self.click("Favourable outcomes: total cost less than $20.")
        less = [(i, j) for i in range(3) for j in range(3) if (i, j) not in same and paper[i][1] + ribbon[j][1] < 20]
        self.hl(None, *[wash_box(*T.cell_box(i + 1, j + 1), "yellow", 0.6) for i, j in less], under=[table, cross])
        r6 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[4|%d]]$" % len(less), colors={4: GOLD})
        self.show(r6)

        self.click("The required probability.")
        r7 = B.line(lhs=r"$\therefore$ The required probability", rhs=r"$= \U{\dfrac{[[4|5]]}{[[3|7]]}}$", colors={3: BLUE, 4: GOLD})
        self.show(r7.untagged(3, 4))
        self.link(r5.tag(3), r7.tag(3))
        self.link(r6.tag(4), r7.tag(4))
        self.done()


def letter_table(rows, cols, x, y, cw, rh, hw, row_title, col_title, cell, size=15):
    """Outcome table: header column = first stage, header row = second stage."""
    T = Grid(x, y, [hw] + [cw] * len(cols), [rh] * (len(rows) + 1))
    top = label(col_title, size=14, color=PURPLE).move_to(at(x + hw + cw * len(cols) / 2, y - 12))
    side = label(row_title, size=14, color=BLUE).rotate(1.5708).move_to(at(x - 13, y + rh + rh * len(rows) / 2))
    heads = VGroup()
    for j, c in enumerate(cols):
        heads.add(T.put(0, j + 1, label(c, size=size, color=PURPLE)))
    for i, r in enumerate(rows):
        heads.add(T.put(i + 1, 0, label(r, size=size, color=BLUE)))
    cells = {(i, j): T.put(i + 1, j + 1, label(cell(r, c), size=size)) for i, r in enumerate(rows) for j, c in enumerate(cols)}
    return T, top, side, heads, cells


class Q12(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 12", 6, (40, 295, 576, 349), (64, 368, 122, 511))
        B = Board(self, x=150, y=stem.bottom + 16, eq_x=466, right=662, size=17)
        abcd = ["A", "B", "C", "D"]
        T, top, side, heads, cells = letter_table(abcd, abcd, 684, 160, 52, 34, 44, "1st question", "2nd question",
                                                  lambda r, c: r"%s, %s" % (r, c), size=14)
        table = VGroup(T, top, side, heads, *cells.values())
        self.register(table, "visual")

        self.click("Read the question: 2 questions, 4 options each; the answers are A and C.")
        self.hl(stem, stem.wash("four options, A, B, C and D", "blue"), stem.wash("A and C respectively", "yellow"))

        self.click("List every pair of guesses in a table.")
        self.play(FadeIn(T), FadeIn(top), FadeIn(side), run_time=0.6)
        self.show(heads, rt=0.5)
        self.play(LaggedStart(*[FadeIn(cells[i, j]) for i in range(4) for j in range(4)], lag_ratio=0.06), run_time=1.2)
        c = {1: BLUE, 2: PURPLE, 3: RED}
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|4]] \times [[2|4]] = [[3|16]]$", colors=c)
        self.show(r1)

        self.click("At least one correct: first answer A (row A) or second answer C (column C).")
        self.hl(stem, stem.wash("at least one question correctly", "pink"))
        row_a = [wash_box(*T.cell_box(1, j + 1), "green", 0.55) for j in range(4)]
        col_c = [wash_box(*T.cell_box(i + 1, 3), "yellow", 0.6) for i in range(4) if i != 0]
        self.hl(None, *row_a, under=[table])
        self.hl(None, *col_c, under=[table])
        r2 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[4|4]] + [[5|4]] - 1 = [[6|7]]$",
                    colors={4: GREEN, 5: GOLD, 6: RED})
        self.show(r2)
        note = label(r"(A, C) is counted twice", size=13, color=GREY).move_to(at(818, 344))
        self.register(note, "visual")
        self.show(note)

        self.click("Denominator: 16 outcomes.")
        r3 = B.line(lhs=r"$\therefore\ P(\text{at least one correct})$", rhs=r"$= \U{\dfrac{[[6|7]]}{[[3|16]]}}$",
                    colors={3: RED, 6: RED})
        self.show(r3.untagged(3, 6))
        self.link(r1.tag(3), r3.tag(3))

        self.click("Numerator: 7 favourable outcomes.")
        self.link(r2.tag(6), r3.tag(6))
        self.answer(B, opts, (66, 443, 117, 474), "C")
        self.done()


class Q11(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 11", 6, (40, 79, 576, 115), (64, 136, 122, 277))
        B = Board(self, x=150, y=stem.bottom + 16, eq_x=466, right=662, size=17)
        T, top, side, heads, cells = letter_table(["M", "E", "N"], ["H", "E", "N"], 692, 150, 64, 38, 50,
                                                  "‘MEN’", "‘HEN’", lambda r, c: r + c, size=16)
        table = VGroup(T, top, side, heads, *cells.values())
        self.register(table, "visual")

        self.click("Read the question: one letter from each word.")
        self.hl(stem, stem.wash("‘MEN’", "blue"), stem.wash("‘HEN’", "purple"))

        self.click("List every pair of letters in a table.")
        self.play(FadeIn(T), FadeIn(top), FadeIn(side), run_time=0.6)
        self.show(heads, rt=0.5)
        self.play(LaggedStart(*[FadeIn(cells[i, j]) for i in range(3) for j in range(3)], lag_ratio=0.1), run_time=1.0)
        c = {1: BLUE, 2: PURPLE, 3: RED}
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|3]] \times [[2|3]] = [[3|9]]$", colors=c)
        self.show(r1)

        self.click("Same letters: EE and NN.")
        self.hl(stem, stem.wash("different", "pink"))
        same = [wash_box(*T.cell_box(2, 2), "#c8c8c8", 0.7), wash_box(*T.cell_box(3, 3), "#c8c8c8", 0.7)]
        self.hl(None, *same, under=[table])
        r2 = B.line(text=r"Same letters: EE, NN")
        self.show(r2)

        self.click("Different letters: the other 7 outcomes.")
        diff = [wash_box(*T.cell_box(i + 1, j + 1), "green", 0.55) for i in range(3) for j in range(3) if (i, j) not in [(1, 1), (2, 2)]]
        self.hl(None, *diff, under=[table])
        r3 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= 9 - 2 = [[4|7]]$", colors={4: GREEN})
        self.show(r3)

        self.click("Denominator: 9 outcomes.")
        r4 = B.line(lhs=r"$\therefore\ P(\text{different letters})$", rhs=r"$= \U{\dfrac{[[4|7]]}{[[3|9]]}}$",
                    colors={3: RED, 4: GREEN})
        self.show(r4.untagged(3, 4))
        self.link(r1.tag(3), r4.tag(3))

        self.click("Numerator: 7 favourable outcomes.")
        self.link(r3.tag(4), r4.tag(4))
        self.answer(B, opts, (66, 245, 111, 277), "D")
        self.done()
