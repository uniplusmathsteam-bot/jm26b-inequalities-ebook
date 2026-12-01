"""Group 6 — choosing an average: work out mean, median and mode, then judge which one fits."""

from manim import Arrow, Circle, Create, FadeIn, LaggedStart, Line, VGroup

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PINK, PT, PURPLE, RED, Board, Crop, TeachSlide, at, box, cards, label,
    wash_box,
)
from jm3031_deck_base import GROUPS, make_group_title, make_practice

G6Title = make_group_title(6, "Choosing an average", "Extreme values pull the mean", __name__)
G6Practice = make_practice(6, __name__)
GROUP = ["G6Title", "G6Practice", *GROUPS[6]]


class S29(TeachSlide):
    def construct(self):
        title = self.title("Short Question 29")
        stem = Crop(self, 33, (40, 76, 576, 111), 40, 54, 1.1)
        diag = Crop(self, 33, (168, 116, 392, 237), 656, stem.bottom + 6, 1.25)
        parts = Crop(self, 33, (64, 238, 576, 346), 64, stem.bottom + 6, 1.0)
        self.add(title, stem.img, diag.img, parts.img)
        B = Board(self, x=90, y=parts.bottom + 14, eq_x=262, right=640, size=18, gap=7)

        Y4, Y5, Y6, Y7 = 167, 187, 207, 227

        def leaf(t, y, n=0, color="yellow"):
            return diag.wash(rect=diag.word(t, n=n, line_y=y), color=color, pad=2.5)

        self.click("Read the question: mean 55.5 kg, mode 66 kg, median 58 kg.")
        self.hl(stem, stem.wash("55.5 kg, 66 kg and 58 kg", "yellow"), stem.wash("mean, the mode and", "blue"),
                stem.wash("the median", "blue"))

        self.click("(a) 18 students: the median is the mean of the 9th and 10th weights.")
        self.hl(parts, parts.wash("Find the values of a, b and c", "pink"))
        self.hl(diag, leaf("b", Y5, color="pink"), leaf("8", Y5, color="pink"))
        self.show(B.line(part="(a)", text=r"There are 18 students."))
        self.show(B.line(text=r"Median = mean of the 9th and 10th data"))
        self.show(B.line(lhs=r"$\dfrac{(50 + b) + 58}{2}$", rhs=r"$= 58$"))

        self.click("Solve for b.")
        self.show(B.line(lhs=r"$108 + b$", rhs=r"$= 116$"))
        self.show(B.line(lhs=r"$b$", rhs=r"$= \U{8}$"))

        self.click("Mode = 66 kg: 66 must appear the most, so c = 6.")
        self.hl(diag, leaf("6", Y6, 1, "green"), leaf("6", Y6, 2, "green"), leaf("c", Y6, color="green"))
        self.show(B.line(text=r"$\because$ Mode $= 66$ kg  $\therefore\ c = \U{6}$"))

        self.click("Mean = 55.5 kg: add up all 18 weights.")
        self.clear_board(B)
        self.hl(diag, leaf("a", Y4, color="orange"))
        self.show(B.line(lhs=r"Sum", rhs=r"$= 41 + 42 + (40 + a) + 44 \times 2$"))
        self.show(B.line(rhs=r"$\quad + 50 + 51 + 52 + 58 \times 2$"))
        self.show(B.line(rhs=r"$\quad + 59 \times 2 + 61 + 62 + 66 \times 3 + 77$"))
        self.show(B.line(rhs=r"$= 996 + a$"))

        self.click("Set up the equation and solve for a.")
        self.show(B.line(lhs=r"$\dfrac{996 + a}{18}$", rhs=r"$= 55.5$"))
        self.show(B.line(lhs=r"$996 + a$", rhs=r"$= 999$"))
        self.show(B.line(lhs=r"$a$", rhs=r"$= \U{3}$"))

        self.click("(b)(i) Remove the two lightest (41 kg, 42 kg); the mean stays 55.5 kg.")
        self.clear_board(B)
        self.hl(parts, parts.wash("the two lightest students left the group", "pink"), parts.wash("remains unchanged", "pink"))
        self.hl(diag, leaf("1", Y4, color="#c8c8c8"), leaf("2", Y4, color="#c8c8c8"))
        self.show(B.line(part="(b)(i)", x=128, text=r"Let $x$ kg and $y$ kg be the weights of Amy and Paul."))
        self.show(B.line(lhs=r"$\dfrac{999 - 41 - 42 - x - y}{14}$", rhs=r"$= 55.5$", eq_x=330))

        self.click("Solve for x + y.")
        self.show(B.line(lhs=r"$916 - x - y$", rhs=r"$= 777$", eq_x=330))
        self.show(B.line(lhs=r"$x + y$", rhs=r"$= 139$", eq_x=330))

        self.click("Find two weights in the diagram that add up to 139.")
        self.hl(diag, leaf("2", Y6, color="blue"), leaf("7", Y7, n=1, color="blue"))
        self.show(B.line(text=r"From the diagram, $62 + 77 = 139$."))
        self.show(B.line(text=r"$\therefore$ Amy: \U{62 kg}, Paul: \U{77 kg}"))

        self.click("(ii) 14 students remain; count those heavier than 60 kg.")
        self.clear_board(B)
        self.hl(parts, parts.wash("greater than 60 kg", "green"))
        self.hl(diag, leaf("1", Y6, color="green"), leaf("6", Y6, 1, "green"), leaf("6", Y6, 2, "green"),
                leaf("c", Y6, color="green"))
        self.show(B.line(part="(ii)", text=r"Weights greater than 60 kg: 61, 66, 66, 66"))
        self.show(B.line(lhs=r"$\therefore\ P(\text{greater than } 60 \text{ kg})$", rhs=r"$= \dfrac{4}{14}$", eq_x=420))
        self.show(B.line(rhs=r"$= \U{\dfrac{2}{7}}$", eq_x=420))
        self.done()


class S27(TeachSlide):
    def construct(self):
        title = self.title("Short Question 27")
        q = Crop(self, 31, (40, 421, 576, 548), 40, 54, 1.2)
        self.add(title, q.img)
        B = Board(self, x=78, y=q.bottom + 14, eq_x=176, right=668, size=18, gap=7)

        # dot plot: wages on a number line
        def X(v):
            return 700 + (v - 30) * 228 / 230

        axis = Line(at(692, 420), at(936, 420), color=INK, stroke_width=1.5)
        ticks = VGroup()
        for v in (40, 100, 150, 200, 250):
            ticks.add(Line(at(X(v), 416), at(X(v), 424), color=INK, stroke_width=1.2),
                      label(r"%d" % v, size=11, color=GREY).move_to(at(X(v), 434)))
        dots = VGroup()
        for v, n in ((40, 8), (46, 2), (50, 3), (250, 1)):
            for k in range(n):
                dots.add(Circle(radius=3.2 * PT, fill_color=BLUE if v < 250 else RED, fill_opacity=1, stroke_width=0)
                         .move_to(at(X(v), 412 - 8 * k)))
        cap = label(r"Hourly wages (\$)", size=12, color=GREY).move_to(at(814, 452))
        plot = VGroup(axis, ticks, dots, cap)
        self.register(plot, "visual")

        self.click("Read the question: the employer claims the average is $58.")
        self.hl(q, q.wash("$58", "yellow"), q.wash("average hourly wage", "pink"))

        self.click("(a) Work out the mean.")
        self.show(B.line(part="(a)", lhs=r"Mean", rhs=r"$= \$\dfrac{40 \times 8 + 46 \times 2 + 50 \times 3 + 250 \times 1}{14}$"))
        self.show(B.line(rhs=r"$= \$58$"))

        self.click("14 data: the median is the mean of the 7th and 8th data.")
        self.show(B.line(lhs=r"Median", rhs=r"$= \$\dfrac{40 + 40}{2} = \$40$"))

        self.click("The mode is the most frequent wage.")
        self.show(B.line(lhs=r"Mode", rhs=r"$= \$40$"))
        self.show(B.line(text=r"$\therefore$ The employer uses the \U{mean}."))

        self.click("(b) Look at the data: one wage is far away from the rest.")
        self.clear_board(B)
        self.hl(q, q.wash("reasonably reflect the central tendency", "green"))
        self.play(Create(axis), FadeIn(ticks), FadeIn(cap), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.06), run_time=1.0)
        mean_m = VGroup(Line(at(X(58), 300), at(X(58), 418), color=RED, stroke_width=2),
                        label(r"mean $\$58$", size=12, color=RED).move_to(at(X(58) + 34, 292)))
        med_m = VGroup(Line(at(X(40), 462), at(X(40), 443), color=GREEN, stroke_width=2),
                       label(r"median $\$40$", size=12, color=GREEN).move_to(at(X(40) + 20, 472)))
        marks = VGroup(mean_m, med_m)
        self.register(marks, "visual")
        self.show(marks, rt=0.6)
        self.show(B.line(part="(b)", text=r"No."))

        self.click("Explain: the extreme value pulls the mean up.")
        self.show(B.line(text=r"The mean (\$58) is affected by the extreme"))
        self.show(B.line(text=r"value \$250. 13 of the 14 staff members earn"))
        self.show(B.line(text=r"\$50 or less, so the mean cannot reasonably"))
        self.show(B.line(text=r"reflect the central tendency."))
        self.done()


class S26(TeachSlide):
    def construct(self):
        title = self.title("Short Question 26")
        q = Crop(self, 31, (40, 76, 576, 166), 40, 54, 1.2)
        self.add(title, q.img)
        B = Board(self, x=78, y=q.bottom + 56, eq_x=170, right=940, size=18, gap=7)
        srt = [5000, 5000, 5000, 5500, 5500, 5600, 5800, 6500, 7200, 7600]
        row = cards([r"$\$%d$" % v for v in srt], 70, q.bottom + 14, w=72, h=28, gap=6, size=13)
        cap = label(r"ascending order", size=10, color=GREY).move_to(at(898, q.bottom + 28))
        vis = VGroup(row, cap)
        self.register(vis, "visual")

        def cw(i, color):
            x0, y0, x1, y1 = box(row[i][0])
            return wash_box(x0 + 1.5, y0 + 1.5, x1 - 1.5, y1 - 1.5, color, 0.55)

        self.click("Read the question: the owner claims the average salary is $5000.")
        self.hl(q, q.wash("average salary of the part-time staff members is $5000", "yellow"),
                q.wash("Is it reasonable?", "pink"))

        self.click("(a) Arrange the salaries in ascending order.")
        self.play(LaggedStart(*[FadeIn(c) for c in row], lag_ratio=0.08), FadeIn(cap), run_time=1.0)

        self.click("The mode is the most frequent salary.")
        self.hl(None, cw(0, "yellow"), cw(1, "yellow"), cw(2, "yellow"), under=[vis])
        self.show(B.line(part="(a)", lhs=r"Mode", rhs=r"$= \$5000$"))

        self.click("Work out the mean.")
        self.show(B.line(lhs=r"Mean", rhs=r"$= \$\dfrac{5000 \times 3 + 5500 \times 2 + 5600 + 5800 + 6500 + 7200 + 7600}{10}$"))
        self.show(B.line(rhs=r"$= \$5870$"))

        self.click("10 data: the median is the mean of the 5th and 6th data.")
        self.hl(None, cw(4, "pink"), cw(5, "pink"), under=[vis])
        self.show(B.line(lhs=r"Median", rhs=r"$= \$\dfrac{5500 + 5600}{2} = \$5550$"))

        self.click("Compare: $5000 is the mode, the lowest salary.")
        self.show(B.line(text=r"The owner uses the mode (\$5000), which is the lowest salary."))
        self.show(B.line(text=r"7 of the 10 staff members earn more than \$5000."))
        self.show(B.line(text=r"$\therefore$ The claim is \U{not reasonable}."))

        self.click("(b) Which average reflects the central tendency?")
        self.hl(q, q.wash("Which average is more suitable", "green"))
        self.show(B.line(part="(b)", text=r"The \U{mean} or the \U{median}."))
        self.done()


class Q42(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 42", 16, (40, 421, 562, 439), (64, 457, 197, 529), k=1.2)
        B = Board(self, x=80, y=opts.bottom + 16, eq_x=150, right=590, size=18)
        heads = VGroup(label(r"Data", size=12, color=GREY).move_to(at(712, 96)),
                       label(r"Mean", size=12, color=GREY).move_to(at(874, 96)))
        rows = [(r"$a,\ b,\ c,\ d,\ e$", r"$m$", INK), (r"$10a,\ 10b,\ \dots,\ 10e$", r"$10m$", BLUE),
                (r"$10a - 3,\ \dots,\ 10e - 3$", r"$10m - 3$", RED)]
        lines = []
        for k, (d, m, c) in enumerate(rows):
            y = 126 + 70 * k
            lines.append(VGroup(label(d, size=15, color=c).move_to(at(712, y)), label(m, size=15, color=c).move_to(at(874, y))))
        steps = []
        for k, (op, c) in enumerate([(r"$\times 10$", BLUE), (r"$-\,3$", RED)]):
            y0 = 126 + 70 * k
            steps.append(VGroup(Arrow(at(712, y0 + 12), at(712, y0 + 58), buff=0, color=c, stroke_width=2.5,
                                      max_tip_length_to_length_ratio=0.2),
                                Arrow(at(874, y0 + 12), at(874, y0 + 58), buff=0, color=c, stroke_width=2.5,
                                      max_tip_length_to_length_ratio=0.2),
                                label(op, size=13, color=c).move_to(at(793, y0 + 35))))
        vis = VGroup(heads, *lines, *steps)
        self.register(vis, "visual")

        self.click("Read the question: the mean of a, b, c, d and e is m.")
        self.hl(stem, stem.wash("the mean of a, b, c, d and e is m", "pink"))
        self.show(heads, lines[0], rt=0.5)

        self.click("Multiply every datum by 10: the mean is multiplied by 10.")
        self.hl(stem, stem.wash("10a", "blue"))
        self.play(FadeIn(steps[0]), run_time=0.5)
        self.show(lines[1], rt=0.5)
        self.show(B.line(text=r"For the data set $10a,\ 10b,\ 10c,\ 10d,\ 10e$,"))
        self.show(B.line(text=r"mean $= 10m$"))

        self.click("Subtract 3 from every datum: the mean decreases by 3.")
        self.hl(stem, stem.wash("10a – 3", "yellow"))
        self.play(FadeIn(steps[1]), run_time=0.5)
        self.show(lines[2], rt=0.5)
        self.show(B.line(text=r"Therefore, for the data set"))
        self.show(B.line(text=r"$10a - 3,\ 10b - 3,\ 10c - 3,\ 10d - 3,\ 10e - 3$,"))
        self.show(B.line(text=r"mean $= \U{10m - 3}$"))

        self.click("Check with the definition of the mean.")
        self.clear_board(B)
        self.show(B.line(text=r"$\because\ a + b + c + d + e = 5m$"))
        self.show(B.line(lhs=r"Mean", rhs=r"$= \dfrac{(10a - 3) + (10b - 3) + \dots + (10e - 3)}{5}$"))
        self.show(B.line(rhs=r"$= \dfrac{10(5m) - 15}{5}$"))
        self.show(B.line(rhs=r"$= 10m - 3$"))
        self.answer(B, opts, (66, 494, 131, 510), "C")
        self.done()
