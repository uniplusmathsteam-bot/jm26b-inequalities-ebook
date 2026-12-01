"""Group 7 — frequency distributions: mean, median and mode from a table, histogram or polygon."""

from manim import Create, DashedLine, Dot, FadeIn, FadeOut, LaggedStart, Line, Rectangle, VGroup, VMobject

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PINK, PT, PURPLE, RED, TEAL, Board, Crop, Grid, TeachSlide, at, label,
    wash_box,
)
from jm3031_deck_base import GROUPS, make_group_title, make_practice

G7Title = make_group_title(7, "Frequency distributions", "Mean, median and mode from a table or graph", __name__)
G7Practice = make_practice(7, __name__)
GROUP = ["G7Title", "G7Practice", *GROUPS[7]]


class S19(TeachSlide):
    def construct(self):
        title = self.title("Short Question 19")
        q = Crop(self, 26, (40, 493, 584, 656), 40, 54, 1.1)
        self.add(title, q.img)
        B = Board(self, x=88, y=q.bottom + 14, eq_x=168, right=652, size=18, gap=7)

        # bar chart of the frequency table
        freq = [6, 22, 9, 2, 5, 2, 4]
        base, unit = 262, 4.6
        bars, nums, ticks = VGroup(), VGroup(), VGroup()
        for k, f in enumerate(freq):
            x = 690 + 34 * k
            bars.add(Rectangle(width=24 * PT, height=f * unit * PT, fill_color=BLUE, fill_opacity=0.35, stroke_color=BLUE,
                               stroke_width=1.5).move_to(at(x, base - f * unit / 2)))
            nums.add(label(r"%d" % f, size=12, color=BLUE).move_to(at(x, base - f * unit - 9)))
            ticks.add(label(r"%d" % (k + 1), size=12, color=GREY).move_to(at(x, base + 11)))
        axis = Line(at(668, base), at(932, base), color=INK, stroke_width=1.5)
        cap = label(r"Number of times", size=11, color=GREY).move_to(at(792, base + 28))
        chart = VGroup(bars, nums, ticks, axis, cap)
        self.register(chart, "visual")

        self.click("Read the table: the number of times and the frequency.")
        self.hl(q, q.wash(rect=(70, 511, 480, 548), color="blue"))
        self.play(Create(axis), FadeIn(ticks), FadeIn(cap), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.1), FadeIn(nums), run_time=0.9)

        self.click("(a) Mean = sum of (value × frequency) ÷ total frequency.")
        self.hl(q, q.wash("Find the mean of the distribution", "pink"))
        self.show(B.line(part="(a)", lhs=r"Mean",
                         rhs=r"$= \dfrac{1(6) + 2(22) + 3(9) + 4(2) + 5(5) + 6(2) + 7(4)}{6 + 22 + 9 + 2 + 5 + 2 + 4}$"))

        self.click("Add up the top and the bottom.")
        self.show(B.line(rhs=r"$= \dfrac{150}{50}$"))
        self.show(B.line(rhs=r"$= \U{3}$"))

        self.click("(b) 50 adults: the median is the mean of the 25th and 26th data.")
        self.clear_board(B)
        self.hl(q, q.wash("Are the median and the mode of the distribution equal?", "green"))
        self.show(B.line(part="(b)", text=r"Total frequency $= 50$"))
        self.show(B.line(text=r"Median = mean of the 25th and 26th data"))

        self.click("Cumulative count: 6 adults went once, 6 + 22 = 28 went at most twice.")
        self.hl(None, wash_box(674, 150, 740, 266, "pink", 0.35), under=[chart])
        self.show(B.line(text=r"$6 < 25$ and $6 + 22 = 28 \geq 26$"))
        self.show(B.line(text=r"$\therefore$ Median $= 2$"))

        self.click("Mode: the value with the highest frequency (22).")
        self.show(B.line(text=r"Mode $= 2$ (highest frequency 22)"))
        self.show(B.line(text=r"$\therefore$ The median and the mode are \U{equal}."))

        self.click("(c)(i) x more adults, each 6 times; the new mean is 3 + 2 = 5.")
        self.clear_board(B)
        self.hl(q, q.wash("the mean of the distribution is increased by 2", "yellow"))
        grow = Rectangle(width=24 * PT, height=40 * PT, fill_color=ORANGE, fill_opacity=0.35, stroke_color=ORANGE,
                         stroke_width=1.5).move_to(at(690 + 34 * 5, base - 2 * unit - 20))
        gx = label(r"$+x$", size=12, color=ORANGE).move_to(at(690 + 34 * 5, base - 2 * unit - 48))
        extra = VGroup(grow, gx)
        self.register(extra, "visual")
        self.play(FadeIn(grow), FadeOut(nums[5]), FadeIn(gx), run_time=0.6)
        self.show(B.line(part="(c)(i)", x=128, text=r"New mean $= 3 + 2 = 5$"))
        self.show(B.line(lhs=r"$\dfrac{150 + 6x}{50 + x}$", rhs=r"$= 5$", eq_x=262))

        self.click("Solve for x.")
        self.show(B.line(lhs=r"$150 + 6x$", rhs=r"$= 250 + 5x$", eq_x=262))
        self.show(B.line(lhs=r"$x$", rhs=r"$= \U{100}$", eq_x=262))

        self.click("(ii) For the median to become 3, fewer than half of the data can be 1 or 2.")
        self.clear_board(B)
        self.hl(q, q.wash("the median of the distribution is increased by 1", "yellow"))
        self.show(B.line(part="(ii)", x=118, text=r"For the median to be 3:"))
        self.show(B.line(lhs=r"$6 + 22$", rhs=r"$< 9 + 2 + 5 + 2 + 4 + x$", eq_x=232))

        self.click("Solve the inequality.")
        self.show(B.line(lhs=r"$28$", rhs=r"$< 22 + x$", eq_x=232))
        self.show(B.line(lhs=r"$x$", rhs=r"$> 6$", eq_x=232))
        self.show(B.line(text=r"$\therefore$ The least possible value of $x$ is \U{7}."))

        self.click("(iii) For the mode to stay 2, the frequency of 6 must stay below 22.")
        self.clear_board(B)
        self.hl(q, q.wash("the mode of the distribution remains unchanged", "yellow"))
        self.show(B.line(part="(iii)", x=118, text=r"For the mode to remain 2:"))
        self.show(B.line(lhs=r"$2 + x$", rhs=r"$< 22$", eq_x=232))
        self.show(B.line(lhs=r"$x$", rhs=r"$< 20$", eq_x=232))
        self.show(B.line(text=r"$\therefore$ The greatest possible value of $x$ is \U{19}."))
        self.done()


class S23(TeachSlide):
    def construct(self):
        title = self.title("Short Question 23")
        stem = Crop(self, 29, (40, 76, 566, 94), 40, 54, 1.1)
        hist = Crop(self, 29, (64, 94, 242, 310), 40, stem.bottom + 4, 1.0)
        parts = Crop(self, 29, (64, 310, 566, 400), 236, stem.bottom + 4, 1.0)
        p2 = Crop(self, 29, (88, 652, 345, 672), 260, parts.bottom + 2, 1.0)
        self.add(title, stem.img, hist.img, parts.img, p2.img)
        B = Board(self, x=262, y=p2.bottom + 12, eq_x=380, right=622, size=17, gap=6)

        # cumulative frequency polygon
        def P(a, cf):
            return at(672 + (a - 5.5) * 10.4, 500 - cf * 2.55)

        axes = VGroup(Line(at(664, 500), at(940, 500), color=INK, stroke_width=1.5),
                      Line(at(672, 508), at(672, 236), color=INK, stroke_width=1.5))
        tk = VGroup()
        for a in (5.5, 10.5, 15.5, 20.5, 25.5, 30.5):
            tk.add(label(r"%.1f" % a, size=10, color=GREY).move_to(P(a, 0) + at(0, 10) - at(0, 0)))
        for cf in (20, 40, 60, 80, 100):
            tk.add(label(r"%d" % cf, size=10, color=GREY).move_to(P(5.5, cf) + at(-14, 0) - at(0, 0)))
        cap = label(r"Age (years)", size=11, color=GREY).move_to(at(806, 524))
        cap2 = label(r"Cumulative frequency", size=11, color=GREY).move_to(at(760, 226))
        pts_v = [(5.5, 0), (10.5, 14), (15.5, 36), (20.5, 66), (25.5, 90), (30.5, 100)]
        dots = VGroup(*[Dot(P(a, c), radius=3 * PT, color=RED) for a, c in pts_v])
        poly = VMobject(color=RED, stroke_width=2.2).set_points_as_corners([P(a, c) for a, c in pts_v])
        graph = VGroup(axes, tk, cap, cap2, dots, poly)
        self.register(graph, "visual")

        self.click("Read the question: the first class is 6–10 years.")
        self.hl(stem, stem.wash("6 years – 10 years", "yellow"))

        self.click("(a) Class marks 8, 13, 18, 23, 28 with frequencies 14, 22, 30, 24, 10.")
        self.hl(parts, parts.wash("Find the mean age of these trees", "pink"))
        self.show(B.line(part="(a)", x=290, text=r"Class marks: 8, 13, 18, 23, 28"))

        self.click("Sum of ages and total number of trees.")
        self.show(B.line(lhs=r"Sum", rhs=r"$= 8(14) + 13(22) + 18(30)$"))
        self.show(B.line(rhs=r"$\quad + 23(24) + 28(10) = 1770$"))
        self.show(B.line(lhs=r"Total", rhs=r"$= 14 + 22 + 30 + 24 + 10$"))
        self.show(B.line(rhs=r"$= 100$"))

        self.click("Mean = sum ÷ total.")
        self.show(B.line(lhs=r"Mean age", rhs=r"$= \dfrac{1770}{100}$"))
        self.show(B.line(rhs=r"$= \U{17.7 \text{ years}}$"))

        self.click("(b) Cumulative frequency: add up the frequencies.")
        self.clear_board(B)
        self.hl(parts, parts.wash("Complete the following table", "pink"))
        xs = [243, 286, 328, 371, 413, 456]
        cfs = [0, 14, 36, 66, 90, 100]
        vals = VGroup(*[parts.at_pdf(label(r"%d" % c, size=12, color=RED), x, 374) for x, c in zip(xs, cfs)])
        self.register(vals, "overlay")
        self.show(B.line(part="(b)", x=290, text=r"$0,\ 14,\ 14 + 22 = 36,\ 36 + 30 = 66,$"))
        self.show(B.line(text=r"$66 + 24 = 90,\ 90 + 10 = 100$", x=290))
        self.play(LaggedStart(*[FadeIn(v) for v in vals], lag_ratio=0.25), run_time=1.2)

        self.click("(c)(i) Plot (upper boundary, cumulative frequency) and join the points.")
        self.clear_board(B)
        self.play(Create(axes), FadeIn(tk), FadeIn(cap), FadeIn(cap2), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.2), run_time=1.0)
        self.play(Create(poly), run_time=1.0)
        self.show(B.line(part="(c)(i)", x=318, text=r"Plot $(5.5, 0),\ (10.5, 14),$"))
        self.show(B.line(text=r"$(15.5, 36),\ (20.5, 66),$", x=318))
        self.show(B.line(text=r"$(25.5, 90),\ (30.5, 100)$", x=318))
        self.show(B.line(text=r"and join them.", x=318))

        self.click("(ii) Median: the 50th tree. Read across at 50, then down.")
        self.hl(p2, p2.wash("Find the median age", "green"))
        y50 = 500 - 50 * 2.55
        xm = 672 + (15.5 + 5 * 14 / 30 - 5.5) * 10.4
        guide = VGroup(DashedLine(at(672, y50), at(xm, y50), color=GREEN, stroke_width=2),
                       DashedLine(at(xm, y50), at(xm, 500), color=GREEN, stroke_width=2),
                       label(r"50", size=11, color=GREEN).move_to(at(656, y50)),
                       label(r"18", size=11, color=GREEN).move_to(at(xm, 488)))
        self.register(guide, "visual")
        self.play(Create(guide[0]), FadeIn(guide[2]), run_time=0.6)
        self.play(Create(guide[1]), FadeIn(guide[3]), run_time=0.6)
        self.show(B.line(part="(ii)", x=318, text=r"$\dfrac{100}{2} = 50$"))
        self.show(B.line(text=r"From the graph,", x=290))
        self.show(B.line(text=r"median age $= \U{18 \text{ years}}$", x=290))
        self.done()


class S25(TeachSlide):
    def construct(self):
        title = self.title("Short Question 25")
        # from the ANS copy: in the QUE copy the graph covers the end of (b)
        stem = Crop(self, 31, (40, 364, 552, 436), 40, 54, 1.1, ans=True)
        graph = Crop(self, 31, (330, 444, 578, 606), 593, stem.bottom + 8, 1.4, ans=True, hide=[(330, 588, 380, 606)])
        self.add(title, stem.img, graph.img)
        B = Board(self, x=60, y=stem.bottom + 14, eq_x=196, right=572, size=17, gap=6)

        def G(a, c):
            return graph.to_slide(369 + 2.5375 * a, 580.125 - 1.27 * c)

        def dash(p, q, color):
            return DashedLine(at(*p), at(*q), color=color, stroke_width=2, dash_length=4 * PT)

        def tag(text, p, dx, dy, color):
            t = label(text, size=11, color=color).move_to(at(p[0] + dx, p[1] + dy))
            bg = Rectangle(width=t.width + 3 * PT, height=t.height + 2 * PT, stroke_width=0, fill_color="#ffffff",
                           fill_opacity=0.9).move_to(t.get_center())
            return VGroup(bg, t)

        def reading(c, a, color):
            """Across from c (thousand) to the curve, then down to the age a."""
            return VGroup(dash(G(0, c), G(a, c), color), dash(G(a, c), G(a, 0), color),
                          tag(r"%d" % c, G(0, c), 11, -7, color))

        male = reading(60, 44, BLUE)
        male.add(tag(r"44", G(44, 0), -9, -8, BLUE))
        female = reading(36, 48, PINK)
        female.add(tag(r"48", G(48, 0), 9, -8, PINK))
        guides = VGroup(male, female)
        self.register(guides, "overlay")

        self.click("Read the question: two cumulative frequency curves, males and females.")
        self.hl(stem, stem.wash("cumulative frequency curves", "yellow"), stem.wash("males and the females", "blue"))

        self.click("(a) Males: 80 000 in total, so the 3rd quartile is the 60 000th datum.")
        self.hl(stem, stem.wash("Find the 3rd quartiles", "pink"))
        self.show(B.line(part="(a)", text=r"For males,"))
        self.show(B.line(lhs=r"3rd quartile", rhs=r"$=$ the $\left(80\,000 \times \dfrac{3}{4}\right)$th datum"))
        self.show(B.line(rhs=r"$=$ the $60\,000$th datum"))

        self.click("Read across at 60 (thousand) to the male curve, then down.")
        self.play(Create(male[0]), FadeIn(male[2]), run_time=0.6)
        self.play(Create(male[1]), FadeIn(male[3]), run_time=0.6)
        self.show(B.line(rhs=r"$= \U{44}$"))

        self.click("Females: 48 000 in total, so the 3rd quartile is the 36 000th datum.")
        self.show(B.line(text=r"For females,"))
        self.show(B.line(lhs=r"3rd quartile", rhs=r"$=$ the $\left(48\,000 \times \dfrac{3}{4}\right)$th datum"))
        self.show(B.line(rhs=r"$=$ the $36\,000$th datum"))
        self.play(Create(female[0]), FadeIn(female[2]), run_time=0.6)
        self.play(Create(female[1]), FadeIn(female[3]), run_time=0.6)
        self.show(B.line(rhs=r"$= \U{48}$"))

        self.click("(b) The mean of the two 3rd quartiles is 46.")
        self.clear_board(B)
        self.play(FadeOut(guides), run_time=0.4)
        self.unregister(guides)
        self.hl(stem, stem.wash("mean of the two 3rd quartiles", "pink"))
        self.show(B.line(part="(b)", text=r"Mean of the two 3rd quartiles $= \dfrac{44 + 48}{2} = 46$"))

        self.click("Total number of citizens: the top of each curve.")
        self.show(B.line(text=r"From the graph,"))
        self.show(B.line(text=r"total number of citizens $= 80\,000 + 48\,000 = 128\,000$"))

        self.click("Read up at age 46 to each curve, then across.")
        up = VGroup(dash(G(46, 0), G(46, 64), GREEN), tag(r"46", G(46, 0), 9, -8, GREEN))
        across = VGroup(dash(G(46, 64), G(0, 64), BLUE), tag(r"64", G(0, 64), 11, -7, BLUE),
                        dash(G(46, 34), G(0, 34), PINK), tag(r"34", G(0, 34), 11, -7, PINK))
        self.register(VGroup(up, across), "overlay")
        self.play(Create(up[0]), FadeIn(up[1]), run_time=0.6)
        self.play(Create(across[0]), FadeIn(across[1]), Create(across[2]), FadeIn(across[3]), run_time=0.7)
        self.show(B.line(text=r"number of males with ages less than 46 $= 64\,000$"))
        self.show(B.line(text=r"number of females with ages less than 46 $= 34\,000$"))

        self.click("Percentage of all citizens younger than 46; compare with 75%.")
        self.clear_board(B)
        self.hl(stem, stem.wash("more than 75 %", "yellow"))
        self.show(B.line(text=r"$\therefore$ Percentage of citizens with ages less than 46"))
        self.show(B.line(rhs=r"$= \dfrac{64\,000 + 34\,000}{128\,000} \times 100\%$", eq_x=110))
        self.show(B.line(rhs=r"$= 76.5625\%$", eq_x=110))
        self.show(B.line(rhs=r"$> 75\%$", eq_x=110))
        self.show(B.line(text=r"$\therefore$ The claim is \U{agreed}."))
        self.done()


class Q44(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 44", 17, (40, 76, 450, 149), (64, 168, 118, 239), k=1.2)
        B = Board(self, x=150, y=stem.bottom + 50, eq_x=566, right=940, size=18, gap=7)
        marks = [59, 64, 69, 74, 80]
        wts = ["0.3", "$x$", "0.3", "0.2", "0.1"]
        prods = ["17.7", "$64x$", "20.7", "14.8", "8"]
        T = Grid(574, 56, [92] + [54] * 5, [28, 28, 32])
        cells = [T.put(0, 0, label(r"Marks", size=12, color=GREY)), T.put(1, 0, label(r"Weight", size=12, color=GREY)),
                 T.put(2, 0, label(r"Mark $\times$ weight", size=10, color=GREY))]
        top = [T.put(0, j + 1, label(r"%d" % m, size=13)) for j, m in enumerate(marks)]
        mid = [T.put(1, j + 1, label(w, size=13, color=BLUE)) for j, w in enumerate(wts)]
        bot = [T.put(2, j + 1, label(p, size=13, color=RED)) for j, p in enumerate(prods)]
        sums = label(r"Sum: $61.2 + 64x$ \quad Weights: $0.9 + x$", size=13, color=PURPLE).move_to(at(756, 160))
        table = VGroup(T, *cells, *top, *mid, *bot, sums)
        self.register(table, "visual")

        self.click("Read the question: the weighted mean is 67.")
        self.hl(stem, stem.wash("weighted mean mark", "pink"), stem.wash("67", "yellow"))
        self.play(Create(T.lines), FadeIn(VGroup(*cells, *top, *mid)), run_time=0.8)

        self.click("Multiply each mark by its weight.")
        self.play(LaggedStart(*[FadeIn(b) for b in bot], lag_ratio=0.2), run_time=1.0)
        self.show(sums, rt=0.6)

        self.click("Weighted mean = sum of (mark × weight) ÷ sum of weights.")
        self.show(B.line(lhs=r"$\dfrac{59(0.3) + 64x + 69(0.3) + 74(0.2) + 80(0.1)}{0.3 + x + 0.3 + 0.2 + 0.1}$", rhs=r"$= 67$"))

        self.click("Simplify the top and the bottom.")
        self.show(B.line(lhs=r"$\dfrac{61.2 + 64x}{0.9 + x}$", rhs=r"$= 67$"))
        self.show(B.line(lhs=r"$61.2 + 64x$", rhs=r"$= 67(0.9 + x)$"))
        self.show(B.line(rhs=r"$= 60.3 + 67x$"))

        self.click("Solve for x.")
        self.show(B.line(lhs=r"$0.9$", rhs=r"$= 3x$"))
        self.show(B.line(lhs=r"$x$", rhs=r"$= \U{0.3}$"))
        self.answer(B, opts, (66, 205, 116, 220), "C")
        self.done()
