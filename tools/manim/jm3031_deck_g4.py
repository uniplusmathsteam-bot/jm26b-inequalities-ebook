"""Group 4 — expected value: sum of (value x probability); a fair game costs its expected prize."""

import math

from manim import DEGREES, Create, FadeIn, Indicate, LaggedStart, Polygon, Sector, Transform, VGroup

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PINK, PT, PURPLE, RED, TEAL, Board, Crop, Grid, TeachSlide, at, label,
    wash_box,
)
from jm3031_deck_base import GROUPS, make_group_title, make_practice

G4Title = make_group_title(4, "Expected value", "Sum of value × probability", __name__)
G4Practice = make_practice(4, __name__)
GROUP = ["G4Title", "G4Practice", *GROUPS[4]]


class S16(TeachSlide):
    def construct(self):
        title = self.title("Short Question 16")
        q = Crop(self, 25, (40, 75, 576, 270), 40, 54, 1.15)
        self.add(title, q.img)
        B = Board(self, x=48, y=q.bottom + 12, eq_x=440, right=660, size=17, gap=7)

        # own wheel (same angles, clockwise from the pointer) for colouring sectors
        cx, cy, R = 815, 172, 100
        spec = [("A", 108, BLUE), ("B", 42, PURPLE), ("C", 75, TEAL), ("D", 135, ORANGE)]
        start = 90
        secs, labs = {}, VGroup()
        for name, ang, colr in spec:
            s = Sector(radius=R * PT, angle=-ang * DEGREES, start_angle=start * DEGREES, fill_color=colr, fill_opacity=0.18,
                       stroke_color=INK, stroke_width=1.8).move_arc_center_to(at(cx, cy))
            mid = math.radians(start - ang / 2)
            t = label(r"%s\ \ $%d^\circ$" % (name, ang), size=13, color=colr)
            t.move_to(at(cx + 0.6 * R * math.cos(mid), cy - 0.6 * R * math.sin(mid)))
            secs[name] = s
            labs.add(t)
            start -= ang
        tip = Polygon(at(cx - 7, cy - R - 12), at(cx + 7, cy - R - 12), at(cx, cy - R), stroke_color=INK, stroke_width=1.5,
                      fill_opacity=0)
        wheel = VGroup(*secs.values(), labs, tip)
        self.register(wheel, "visual")

        T = Grid(668, 300, [64, 82, 122], [30, 38, 38, 38, 38])
        hd = [T.put(0, j, label(h, size=13, color=GREY)) for j, h in enumerate(["Sector", "Prize", "Probability"])]
        names = [T.put(i + 1, 0, label(n, size=15, color=c)) for i, (n, _, c) in enumerate(spec)]
        prize0 = [r"$\$(x+2)$", r"$\$3x$", r"$\$9$", r"$\$x$"]
        prizes = [T.put(i + 1, 1, label(p, size=14)) for i, p in enumerate(prize0)]
        probs = [T.put(i + 1, 2, label(r"$\dfrac{%d^\circ}{360^\circ} = \dfrac{%s}{%s}$" % (a, *f), size=12))
                 for i, (a, f) in enumerate(zip([108, 42, 75, 135], [("3", "10"), ("7", "60"), ("5", "24"), ("3", "8")]))]
        table = VGroup(T, *hd, *names, *prizes, *probs)
        self.register(table, "visual")

        self.click("Read the question: a fair game costing $15.8; prizes depend on the sector.")
        self.hl(q, q.wash("fair game", "pink"), q.wash("$ 15.8", "yellow"))
        self.play(LaggedStart(*[FadeIn(s) for s in secs.values()], lag_ratio=0.2), FadeIn(tip), FadeIn(labs), run_time=1.0)

        self.click("Probability of each sector = angle ÷ 360°.")
        self.play(Create(T.lines), FadeIn(VGroup(*hd, *names, *prizes)), run_time=0.8)
        for p in probs:
            self.show(p, rt=0.5)

        self.click("Fair game: the expected prize equals the cost.")
        r1 = B.line(text=r"$\because$ The game is fair.  $\therefore$ Expected prize $= \$15.8$")
        self.show(r1)

        self.click("Expected value = sum of (prize × probability).")
        c = {1: BLUE, 2: PURPLE, 3: TEAL, 4: ORANGE}
        r3 = B.line(lhs=r"$[[1|(x+2)\cdot\dfrac{3}{10}]] + [[2|3x\cdot\dfrac{7}{60}]] + [[3|9\cdot\dfrac{5}{24}]] + [[4|x\cdot\dfrac{3}{8}]]$",
                    rhs=r"$= 15.8$", colors=c)
        self.show(r3.untagged(1, 2, 3, 4))
        for k, p in zip(range(1, 5), probs):
            self.play(Indicate(p, color=None, scale_factor=1.12), run_time=0.4)
            self.show(r3.tag(k), rt=0.5)

        self.click("Collect the terms.")
        r4 = B.line(lhs=r"$\dfrac{41x}{40} + \dfrac{99}{40}$", rhs=r"$= 15.8$")
        self.show(r4)

        self.click("Multiply both sides by 40 and solve.")
        self.show(B.line(lhs=r"$41x + 99$", rhs=r"$= 632$"))
        r6 = B.line(lhs=r"$x$", rhs=r"$= [[5|13]]$", colors={5: RED})
        self.show(r6)

        self.click("Work out every prize with x = 13.")
        new = [r"$\$15$", r"$\$39$", r"$\$9$", r"$\$13$"]
        self.play(*[Transform(p, T.put(i + 1, 1, label(n, size=14, color=RED))) for i, (p, n) in enumerate(zip(prizes, new))],
                  run_time=0.8)
        self.clear_board(B)
        self.show(B.line(text=r"Prizes: A $\$(13+2) = \$15$, B $\$3(13) = \$39$, C $\$9$, D $\$13$"))

        self.click("David loses money when the prize is less than $15.8: sectors A, C and D.")
        self.hl(q, q.wash("loses money", "green"))
        self.play(*[secs[n].animate.set_fill(opacity=0.55) for n in "ACD"], run_time=0.6)
        self.show(B.line(text=r"David loses money if the prize $< \$15.8$, i.e. sectors A, C and D."))

        self.click("Add their angles.")
        self.show(B.line(lhs=r"$\therefore\ P(\text{David loses money})$",
                         rhs=r"$= \dfrac{108^\circ + 75^\circ + 135^\circ}{360^\circ}$"))
        self.show(B.line(rhs=r"$= \U{\dfrac{53}{60}}$"))
        self.done()


def value_table(x, y, head, cols, rows, hw=118, cw=66, rh=(30, 30, 44)):
    T = Grid(x, y, [hw] + [cw] * len(cols), list(rh))
    cells = [[T.put(0, 0, label(head, size=13, color=GREY))] + [T.put(0, j + 1, label(c, size=14, color=BLUE)) for j, c in enumerate(cols)]]
    for i, (name, vals) in enumerate(rows):
        cells.append([T.put(i + 1, 0, label(name, size=13, color=GREY))] +
                     [T.put(i + 1, j + 1, label(v, size=14)) for j, v in enumerate(vals)])
    return T, cells


class Q20(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 20", 9, (40, 76, 576, 111), (64, 131, 132, 225))
        B = Board(self, x=176, y=stem.bottom + 16, eq_x=478, right=940, size=19)
        T, cells = value_table(612, 392, r"Amount", [r"$\$10$", r"$\$20$", r"$\$50$"],
                               [(r"No. of notes", ["6", "8", "1"]),
                                (r"Probability", [r"$\dfrac{6}{15}$", r"$\dfrac{8}{15}$", r"$\dfrac{1}{15}$"])])
        table = VGroup(T, *[c for row in cells for c in row])
        self.register(table, "visual")

        self.click("Read the question: 6 × $10, 8 × $20 and 1 × $50.")
        self.hl(stem, stem.wash("6 $10 banknotes", "blue"), stem.wash("8 $20 banknotes", "green"),
                stem.wash("a $50 banknote", "orange"))
        self.play(Create(T.lines), run_time=0.6)
        self.show(VGroup(*cells[0]), VGroup(*cells[1]), rt=0.8)

        self.click("Total number of banknotes.")
        r1 = B.line(lhs=r"Total number of banknotes", rhs=r"$= 6 + 8 + 1 = [[1|15]]$", colors={1: RED})
        self.show(r1)

        self.click("Probability of each amount = number of notes ÷ 15.")
        self.show(VGroup(*cells[2]), rt=0.8)

        self.click("Expected value = sum of (amount × probability).")
        self.hl(stem, stem.wash("expected value", "pink"))
        c = {1: BLUE, 2: GREEN, 3: ORANGE}
        r2 = B.line(lhs=r"Expected value",
                    rhs=r"$= \$\left([[1|10 \times \dfrac{6}{15}]] + [[2|20 \times \dfrac{8}{15}]] + [[3|50 \times \dfrac{1}{15}]]\right)$",
                    colors=c)
        self.show(r2.untagged(1, 2, 3))
        for k in (1, 2, 3):
            self.play(Indicate(cells[2][k], color=None, scale_factor=1.15), run_time=0.4)
            self.show(r2.tag(k), rt=0.5)

        self.click("Add the products.")
        self.show(B.line(rhs=r"$= \$\dfrac{60 + 160 + 50}{15}$"))
        self.show(B.line(rhs=r"$= \U{\$18}$"))
        self.answer(B, opts, (66, 152, 120, 169), "B")
        self.done()


class Q21(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 21", 9, (40, 241, 576, 333), (64, 352, 116, 431), k=1.2)
        B = Board(self, x=160, y=stem.bottom + 14, eq_x=454, right=940, size=19)
        T, cells = value_table(600, 404, r"Colour", ["Gold", "Silver", "Bronze"],
                               [(r"Tokens", ["100", "20", "10"]),
                                (r"Probability", [r"$\dfrac{1}{20}$", r"$\dfrac{7}{20}$", r"$\dfrac{12}{20}$"])],
                               hw=96, cw=78)
        table = VGroup(T, *[c for row in cells for c in row])
        self.register(table, "visual")

        self.click("Read the question: 1 golden, 7 silver and 12 bronze balls.")
        self.hl(stem, stem.wash("1 golden ball", "yellow"), stem.wash("7 silver balls", "blue"),
                stem.wash("12 bronze balls", "orange"))

        self.click("Total number of balls.")
        r1 = B.line(lhs=r"Total number of balls", rhs=r"$= 1 + 7 + 12 = [[1|20]]$", colors={1: RED})
        self.show(r1)

        self.click("Probability of each colour = number of balls ÷ 20.")
        self.play(Create(T.lines), run_time=0.6)
        self.show(VGroup(*cells[0]), VGroup(*cells[1]), rt=0.6)
        self.show(VGroup(*cells[2]), rt=0.8)

        self.click("Expected number of tokens = sum of (tokens × probability).")
        self.hl(stem, stem.wash("expected number of tokens", "pink"))
        c = {1: GOLD, 2: BLUE, 3: ORANGE}
        r2 = B.line(lhs=r"Expected number of tokens",
                    rhs=r"$= [[1|100 \times \dfrac{1}{20}]] + [[2|20 \times \dfrac{7}{20}]] + [[3|10 \times \dfrac{12}{20}]]$",
                    colors=c)
        self.show(r2.untagged(1, 2, 3))
        for k in (1, 2, 3):
            self.play(Indicate(cells[2][k], color=None, scale_factor=1.15), run_time=0.4)
            self.show(r2.tag(k), rt=0.5)

        self.click("Work out each product.")
        self.show(B.line(rhs=r"$= [[1|5]] + [[2|7]] + [[3|6]]$", colors=c))
        self.show(B.line(rhs=r"$= \U{18}$"))
        self.answer(B, opts, (66, 353, 114, 368), "A")
        self.done()
