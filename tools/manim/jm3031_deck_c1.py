"""Key concepts, page 1 of the notes (Probabilities): one slide per numbered box."""

from manim import Create, Dot, FadeIn, Indicate, LaggedStart, Line, VGroup

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PINK, PT, PURPLE, RED, Board, Crop, Grid, TeachSlide, Tree, at, box, cards, grow,
    label, wash_box,
)
from jm3031_deck_base import make_concept_title
from jm3031_deck_g3 import grow_tree, leaf_box
from jm3031_deck_g4 import value_table

KPTitle = make_concept_title("KPTitle", "Probabilities", "Page 1 of the notes", __name__)
GROUP = "KPTitle KP1 KP2 KP3 KP4".split()


def card_box(card, inset=1.5):
    x0, y0, x1, y1 = box(card[0])
    return x0 + inset, y0 + inset, x1 - inset, y1 - inset


class KP1(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 1: Probability of an Event")
        note = Crop(self, 1, (24, 144, 301, 245), 40, 54, 1.3)
        self.add(title, note.img)
        B = Board(self, x=60, y=note.bottom + 16, eq_x=376, right=575, size=17)

        die = cards([str(i) for i in range(1, 7)], 592, 92, w=46, h=46, gap=10, size=22)
        cap = label(r"A fair die: 6 equally likely outcomes", size=14, color=BLUE).move_to(at(755, 74))
        dvis = VGroup(cap, die)
        self.register(dvis, "visual")

        x0, x1, yl = 630, 890, 330
        axis = Line(at(x0, yl), at(x1, yl), color=INK, stroke_width=2)
        ticks = VGroup(*[Line(at(x, yl - 6), at(x, yl + 6), color=INK, stroke_width=2) for x in (x0, (x0 + x1) / 2, x1)])
        nums = VGroup(label("0", 15).move_to(at(x0, yl + 18)), label(r"$\dfrac{1}{2}$", 15).move_to(at((x0 + x1) / 2, yl + 26)),
                      label("1", 15).move_to(at(x1, yl + 18)))
        scale = VGroup(axis, ticks, nums)
        scale_cap = label(r"Probability scale", size=14, color=GREY).move_to(at(760, 262))
        self.register(VGroup(scale, scale_cap), "visual")
        t_half = label(r"$P(\text{even})$", 13, color=GREEN).move_to(at((x0 + x1) / 2, yl - 22))
        t0 = label(r"impossible", 13, color=RED).move_to(at(x0, yl - 22))
        t1 = label(r"certain", 13, color=BLUE).move_to(at(x1, yl - 22))
        dots = [Dot(at(x, yl), radius=4.5 * PT, color=c) for x, c in ((x0, RED), ((x0 + x1) / 2, GREEN), (x1, BLUE))]
        for t in (t_half, t0, t1, *dots):
            self.register(t, "visual")

        self.click("Read the definition: favourable outcomes over all possible outcomes.")
        self.hl(note, note.wash("number of outcomes favourable to event", "pink"),
                note.wash("total number of possible outcomes", "blue"))

        self.click("Example: a fair die is thrown once. List all the possible outcomes.")
        r0 = B.line(text=r"e.g. A fair die is thrown once.")
        self.show(r0)
        self.show(cap, rt=0.4)
        self.play(LaggedStart(*[FadeIn(c) for c in die], lag_ratio=0.15), run_time=0.9)
        self.hl(None, wash_box(585, 85, 925, 145, "blue", 0.25), under=[dvis], rt=0.4)
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|6]]$", colors={1: BLUE})
        self.show(r1)

        self.click("Favourable outcomes: the even numbers 2, 4 and 6.")
        self.hl(None, *[wash_box(*card_box(die[i]), "green", 0.6) for i in (1, 3, 5)], under=[dvis])
        r2 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[2|3]]$", reason=r"(2, 4, 6)", colors={2: GREEN})
        self.show(r2)

        self.click("Denominator: all 6 outcomes.")
        r3 = B.line(lhs=r"$\therefore\ P(\text{even number})$", rhs=r"$= \dfrac{[[2|3]]}{[[1|6]]}$", colors={1: BLUE, 2: GREEN})
        self.show(r3.untagged(1, 2))
        self.link(r1.tag(1), r3.tag(1))

        self.click("Numerator: the 3 even numbers.")
        self.link(r2.tag(2), r3.tag(2))

        self.click("Simplify, and mark it on the probability scale.")
        self.show(B.line(rhs=r"$= \U{\dfrac{1}{2}}$"))
        self.show(scale_cap, rt=0.3)
        self.play(Create(axis), Create(ticks), run_time=0.6)
        self.show(nums, rt=0.4)
        self.play(FadeIn(dots[1], scale=0.5), FadeIn(t_half), run_time=0.5)

        self.click("An impossible event never happens: its probability is 0.")
        self.clear_board(B)
        self.hl(note, note.wash("Impossibe", "pink"))
        self.show(B.line(text=r"$P(\text{getting } 7) = \dfrac{0}{6} = 0$  (impossible event)"))
        self.play(FadeIn(dots[0], scale=0.5), FadeIn(t0), run_time=0.5)

        self.click("A certain event always happens: its probability is 1.")
        self.hl(note, note.wash("certain", "blue"))
        self.show(B.line(text=r"$P(\text{getting } 1 \text{ to } 6) = \dfrac{6}{6} = 1$  (certain event)"))
        self.play(FadeIn(dots[2], scale=0.5), FadeIn(t1), run_time=0.5)

        self.click("Every probability lies on the scale from 0 to 1.")
        self.hl(note, note.wash("For any event", "yellow"))
        self.hl(None, wash_box(x0, yl - 7, x1, yl + 7, "yellow", 0.6), under=[scale])
        self.show(B.line(text=r"$\therefore$ For any event $E$, $\U{0 \leq P(E) \leq 1}$."))
        self.done("Probability of an event complete.")


class KP2(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 2: Tree Diagrams")
        stem = Crop(self, 1, (312, 147, 585, 203), 40, 54, 1.3)
        self.add(title, stem.img)
        B = Board(self, x=60, y=stem.bottom + 18, eq_x=394, right=590, size=18)

        P = 36
        xs = [640, 712, 784, 872]
        col = {"H": BLUE, "T": RED}
        tree = Tree(grow(["H", "T"], ["H", "T"], ["H", "T"]), 604, xs[:3], 178, P, size=16, colors=col)
        heads = VGroup(*[label(h, size=12, color=GREY).move_to(at(x, 152)) for h, x in
                         zip(["1st toss", "2nd toss", "3rd toss", "Outcome"], xs)])
        outs = VGroup(*[label("".join(p), size=16).move_to(at(xs[3], tree.leaf_y[i])) for i, p in enumerate(tree.leaf_paths)])
        vis = VGroup(tree, heads, outs)
        self.register(vis, "visual")
        two_h = [i for i, p in enumerate(tree.leaf_paths) if p.count("H") == 2]

        self.click("Read the question: three coins, each lands head or tail.")
        w2 = stem.word("2")
        wt = stem.word("tail.")
        self.hl(stem, stem.wash("Three coins are tossed", "yellow"),
                stem.wash(rect=(w2[0], w2[1], wt[2] - 2, wt[3]), color="pink"))
        self.show(B.line(text=r"Let H and T stand for head and tail."))

        grow_tree(self, tree, heads, ["1st toss: H or T.", "2nd toss: H or T on each branch.", "3rd toss: H or T again."])

        self.click("Read off the 8 equally likely outcomes.")
        self.show(heads[3], rt=0.3)
        self.play(LaggedStart(*[FadeIn(o) for o in outs], lag_ratio=0.08), run_time=1.0)
        c = {1: BLUE, 2: PURPLE, 3: GOLD, 4: RED}
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|2]] \times [[2|2]] \times [[3|2]] = [[4|8]]$", colors=c)
        self.show(r1)

        self.click("Favourable outcomes: exactly 2 heads and 1 tail.")
        self.hl(None, *[wash_box(*leaf_box(tree, i, 846, 900, P), "pink", 0.55) for i in two_h], under=[vis])
        r2 = B.line(text=r"2 heads and 1 tail: [[5|HHT, HTH, THH]]", colors={5: PINK})
        r3 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[6|3]]$", colors={6: GREEN})
        self.show(r2)
        self.show(r3)

        self.click("Denominator: the 8 outcomes.")
        r4 = B.line(lhs=r"$\therefore\ P(2 \text{ heads and } 1 \text{ tail})$", rhs=r"$= \U{\dfrac{[[6|3]]}{[[4|8]]}}$",
                    colors={4: RED, 6: GREEN})
        self.show(r4.untagged(4, 6))
        self.link(r1.tag(4), r4.tag(4))

        self.click("Numerator: the 3 favourable outcomes.")
        self.link(r3.tag(6), r4.tag(6))
        self.done("Tree diagram example complete.")


class KP3(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 3: Experimental Probability")
        note = Crop(self, 1, (14, 277, 306, 324), 40, 54, 1.3)
        self.add(title, note.img)
        B = Board(self, x=60, y=note.bottom + 18, eq_x=318, right=580, size=17)

        T = Grid(604, 150, [112, 80, 80], [32, 32])
        cells = [T.put(0, 0, label(r"Outcome", 14, color=GREY)), T.put(0, 1, label(r"Head", 14, color=BLUE)),
                 T.put(0, 2, label(r"Tail", 14, color=RED)), T.put(1, 0, label(r"Frequency", 14, color=GREY)),
                 T.put(1, 1, label(r"23", 15, color=BLUE)), T.put(1, 2, label(r"27", 15, color=RED))]
        tcap = label(r"Result of 50 tosses of a coin", size=14, color=GREY).move_to(at(740, 132))
        table = VGroup(tcap, T, *cells)
        self.register(table, "visual")

        x0, x1, yl = 630, 890, 330
        axis = Line(at(x0, yl), at(x1, yl), color=INK, stroke_width=2)
        ticks = VGroup(*[Line(at(x, yl - 6), at(x, yl + 6), color=INK, stroke_width=2) for x in (x0, (x0 + x1) / 2, x1)])
        nums = VGroup(label("0", 14).move_to(at(x0, yl + 18)), label("1", 14).move_to(at(x1, yl + 18)))
        scap = label(r"Probability of a head", size=14, color=GREY).move_to(at(760, 262))
        scale = VGroup(axis, ticks, nums, scap)
        self.register(scale, "visual")
        xe = x0 + 0.46 * (x1 - x0)
        xt = (x0 + x1) / 2
        de = Dot(at(xe, yl), radius=4.5 * PT, color=RED)
        dt = Dot(at(xt, yl), radius=4.5 * PT, color=BLUE)
        le = label(r"0.46 (experimental)", 13, color=RED).move_to(at(xe - 30, yl + 24))
        lt = label(r"0.5 (theoretical)", 13, color=BLUE).move_to(at(xt + 30, yl - 22))
        for m in (de, dt, le, lt):
            self.register(m, "visual")

        self.click("Experimental probability comes from doing the experiment many times.")
        self.hl(note, note.wash("number of times", "pink"), note.wash("total numbers happened", "blue"))

        self.click("Example: a coin is tossed 50 times and shows a head 23 times.")
        self.show(B.line(text=r"e.g. A coin is tossed 50 times and"))
        self.show(B.line(text=r"it shows a head 23 times."))
        self.show(tcap, rt=0.3)
        self.play(Create(T.lines), run_time=0.5)
        self.show(VGroup(*cells), rt=0.8)

        self.click("m = the number of heads, n = the number of tosses.")
        self.hl(None, wash_box(*T.cell_box(1, 1), "pink", 0.6), wash_box(*T.cell_box(0, 1, 1, 2), "blue", 0.2), under=[table])
        r1 = B.line(lhs=r"Number of heads, $m$", rhs=r"$= [[1|23]]$", colors={1: PINK})
        r2 = B.line(lhs=r"Number of tosses, $n$", rhs=r"$= [[2|50]]$", colors={2: BLUE})
        self.show(r1)
        self.show(r2)

        self.click("Experimental probability = m ÷ n.")
        r3 = B.line(lhs=r"$\therefore\ P(\text{head})$", rhs=r"$= \dfrac{[[1|23]]}{[[2|50]]}$", colors={1: PINK, 2: BLUE})
        self.show(r3.untagged(1, 2))
        self.link(r2.tag(2), r3.tag(2))
        self.link(r1.tag(1), r3.tag(1))

        self.click("As a decimal.")
        self.show(B.line(rhs=r"$= \U{0.46}$"))
        self.play(Create(axis), Create(ticks), FadeIn(nums), FadeIn(scap), run_time=0.6)
        self.play(FadeIn(de, scale=0.5), FadeIn(le), run_time=0.5)

        self.click("Compare with the theoretical probability 1/2.")
        self.show(B.line(text=r"Theoretical probability $= \dfrac{1}{2} = 0.5$"))
        self.play(FadeIn(dt, scale=0.5), FadeIn(lt), run_time=0.5)

        self.click("More trials bring the experimental value closer to 0.5.")
        self.show(B.line(text=r"The more times we toss, the closer the"))
        self.show(B.line(text=r"experimental probability is to 0.5."))
        self.done("Experimental probability complete.")


class KP4(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 4: Expected Value")
        note = Crop(self, 1, (18, 356, 299, 445), 40, 54, 1.15)
        ex = Crop(self, 1, (38, 448, 543, 622), 404, 54, 1.0)
        self.add(title, note.img, ex.img)
        B = Board(self, x=60, y=ex.bottom + 16, eq_x=222, right=548, size=17)

        T, cells = value_table(560, ex.bottom + 18, r"Number $x$", ["1", "2", "5", "6"],
                               [(r"Probability $p$", [r"$\dfrac{1}{4}$"] * 4),
                                (r"$x \times p$", [r"$\dfrac{1}{4}$", r"$\dfrac{2}{4}$", r"$\dfrac{5}{4}$", r"$\dfrac{6}{4}$"])],
                               hw=118, cw=64, rh=(30, 44, 44))
        for c in cells[2][1:]:
            c.set_color(RED)
        table = VGroup(T, *[c for row in cells for c in row])
        self.register(table, "visual")

        self.click("Read the definition: multiply each value by its probability, then add.")
        self.hl(note, note.wash("multiplying", "yellow"), note.wash("adding", "green"),
                note.wash(rect=(30, 417, 290, 436), color="pink"))

        self.click("Example 2: four balls, each drawn with probability 1/4.")
        self.hl(ex, ex.wash(rect=(45, 474, 213, 499), color="blue"), ex.wash("expected value", "pink"),
                ex.wash(rect=(42, 559, 252, 615), color="yellow"))
        self.play(Create(T.lines), run_time=0.5)
        self.show(VGroup(*cells[0]), VGroup(*cells[1]), rt=0.8)

        self.click("Multiply each number by its probability.")
        self.show(VGroup(*cells[2]), rt=0.8)

        self.click("Expected value = sum of the products.")
        c = {1: RED, 2: RED, 3: RED, 4: RED}
        r1 = B.line(lhs=r"Expected value",
                    rhs=r"$= [[1|1 \times \dfrac{1}{4}]] + [[2|2 \times \dfrac{1}{4}]] + [[3|5 \times \dfrac{1}{4}]] + [[4|6 \times \dfrac{1}{4}]]$",
                    colors=c)
        self.show(r1.untagged(1, 2, 3, 4))
        for k in (1, 2, 3, 4):
            self.play(Indicate(cells[2][k], color=None, scale_factor=1.15), run_time=0.35)
            self.show(r1.tag(k), rt=0.4)

        self.click("Add the numerators.")
        self.show(B.line(rhs=r"$= \dfrac{1 + 2 + 5 + 6}{4}$"))
        self.show(B.line(rhs=r"$= \dfrac{14}{4}$"))

        self.click("Expected value of the number obtained.")
        self.show(B.line(rhs=r"$= \U{3.5}$"))

        self.click("Meaning: the average value in the long run.")
        self.show(B.line(text=r"3.5 is not a number on any ball; it is the"))
        self.show(B.line(text=r"average number obtained in the long run."))
        self.done("Expected value complete.")
