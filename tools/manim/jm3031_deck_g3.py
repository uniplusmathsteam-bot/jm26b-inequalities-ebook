"""Group 3 — tree diagrams: branch stage by stage, list the outcomes, then count."""

from manim import Create, FadeIn, LaggedStart, VGroup

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PINK, PURPLE, RED, Board, Crop, TeachSlide, Tree, at, grow, label, wash_box,
)
from jm3031_deck_base import GROUPS, make_group_title, make_practice

G3Title = make_group_title(3, "Tree diagrams", "Branch stage by stage, then count", __name__)
G3Practice = make_practice(3, __name__)
GROUP = ["G3Title", "G3Practice", *GROUPS[3]]


def grow_tree(scene, tree, heads, notes):
    """One click per stage of the tree."""
    for d, (lvl, note) in enumerate(zip(tree.levels, notes)):
        scene.click(note)
        if heads is not None:
            scene.show(heads[d], rt=0.3)
        scene.play(LaggedStart(*[Create(g[0]) for g in lvl], lag_ratio=0.05), run_time=0.8)
        scene.play(LaggedStart(*[FadeIn(g[1]) for g in lvl], lag_ratio=0.05), run_time=0.6)


def leaf_box(tree, i, x0, x1, pitch):
    y = tree.leaf_y[i]
    return x0, y - pitch / 2 + 1, x1, y + pitch / 2 - 1


class S7(TeachSlide):
    def construct(self):
        title = self.title("Short Question 7")
        stem = Crop(self, 21, (40, 94, 576, 200), 40, 54, 1.1)
        self.add(title, stem.img)
        B = Board(self, x=78, y=stem.bottom + 16, eq_x=394, right=550, size=17)

        P = 25
        xs = [598, 654, 708, 790, 912]
        col = {"T": BLUE, "F": RED, "A": INK, "B": INK, "C": INK}
        tree = Tree(grow(["T", "F"], ["T", "F"], ["A", "B", "C"]), 562, xs[:3], 208, P, size=15, colors=col)
        heads = VGroup(*[label(h, size=12, color=GREY).move_to(at(x, 190)) for h, x in
                         zip(["1st", "2nd", "3rd", "Outcome", "Correct"], xs)])
        right = ("T", "F", "C")
        outs, cnt = VGroup(), VGroup()
        counts = []
        for i, path in enumerate(tree.leaf_paths):
            n = sum(a == b for a, b in zip(path, right))
            counts.append(n)
            outs.add(label(r"%s, %s, %s" % path, size=14).move_to(at(xs[3], tree.leaf_y[i])))
            cnt.add(label(r"%d" % n, size=14, color=GREEN if n else GREY).move_to(at(xs[4], tree.leaf_y[i])))
        vis = VGroup(tree, heads, outs, cnt)
        self.register(vis, "visual")

        self.click("Read the question: the correct answers are true, false and C.")
        self.hl(stem, stem.wash("‘true’, ‘false’ and ‘C’", "yellow"), stem.wash("true-or-false questions", "blue"),
                stem.wash("3 choices: A, B and C", "purple"))
        r0 = B.line(text=r"Let T and F stand for ‘true’ and ‘false’.")
        self.show(r0)
        grow_tree(self, tree, heads, ["1st question: T or F.", "2nd question: T or F.", "3rd question: A, B or C."])

        self.click("Read off the 12 outcomes.")
        self.show(heads[3], rt=0.3)
        self.play(LaggedStart(*[FadeIn(o) for o in outs], lag_ratio=0.06), run_time=1.0)
        c = {1: BLUE, 2: RED, 3: PURPLE, 4: ORANGE}
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|2]] \times [[2|2]] \times [[3|3]] = [[4|12]]$", colors=c)
        self.show(r1)

        self.click("Count the correct answers in each outcome.")
        self.show(heads[4], rt=0.3)
        self.play(LaggedStart(*[FadeIn(o) for o in cnt], lag_ratio=0.06), run_time=1.0)

        self.click("(a) Only one correct: the outcomes with 1 correct answer.")
        self.hl(stem, stem.wash("only one of the answers correct", "pink"))
        one = [i for i, n in enumerate(counts) if n == 1]
        wa = [wash_box(*leaf_box(tree, i, 742, 935, P), "pink", 0.45) for i in one]
        self.hl(None, *wa, under=[vis])
        r2 = B.line(part="(a)", text=r"TTA, TTB, FTC, FFA, FFB")
        r3 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[5|5]]$", colors={5: PINK})
        self.show(r2)
        self.show(r3)

        self.click("Denominator: 12 outcomes; numerator: 5.")
        r4 = B.line(lhs=r"$\therefore\ P(\text{only one correct})$", rhs=r"$= \U{\dfrac{[[5|5]]}{[[4|12]]}}$",
                    colors={4: ORANGE, 5: PINK})
        self.show(r4.untagged(4, 5))
        self.link(r1.tag(4), r4.tag(4))
        self.link(r3.tag(5), r4.tag(5))

        self.click("(b) Only two correct: the outcomes with 2 correct answers.")
        self.clear_board(B)
        self.play(*[w.animate.set_fill(opacity=0) for w in wa], run_time=0.3)
        self.hl(stem, stem.wash("only two of the answers correct", "green"))
        two = [i for i, n in enumerate(counts) if n == 2]
        wb = [wash_box(*leaf_box(tree, i, 742, 935, P), "green", 0.5) for i in two]
        self.hl(None, *wb, under=[vis])
        r5 = B.line(part="(b)", text=r"TTC, TFA, TFB, FFC")
        r6 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[5|4]]$", colors={5: GREEN})
        self.show(r5)
        self.show(r6)

        self.click("Probability, then simplify.")
        r7 = B.line(lhs=r"$\therefore\ P(\text{only two correct})$", rhs=r"$= \dfrac{[[5|4]]}{[[4|12]]}$",
                    colors={4: ORANGE, 5: GREEN})
        self.show(r7)
        self.show(B.line(rhs=r"$= \U{\dfrac{1}{3}}$"))
        self.done()


class Q15(TeachSlide):
    def construct(self):
        stem, opts = self.mc("MC Question 15", 7, (40, 313, 576, 349), (64, 368, 122, 511))
        B = Board(self, x=162, y=stem.bottom + 16, eq_x=494, right=630, size=18)

        notes = [10, 20, 50, 100]
        nodes = [(r"$\$%d$" % a, [(r"$\$%d$" % b, []) for b in notes if b != a]) for a in notes]
        P = 29
        xs = [676, 752, 866]
        tree = Tree(nodes, 642, xs[:2], 150, P, size=15, colors={})
        heads = VGroup(*[label(h, size=12, color=GREY).move_to(at(x, 128)) for h, x in zip(["1st note", "2nd note", "Total"], xs)])
        totals, sums = VGroup(), []
        for i, path in enumerate(tree.leaf_paths):
            a, b = [int(p.strip("$\\")) for p in path]
            sums.append(a + b)
            totals.add(label(r"$%d + %d = \$%d$" % (a, b, a + b), size=14).move_to(at(xs[2], tree.leaf_y[i])))
        vis = VGroup(tree, heads, totals)
        self.register(vis, "visual")

        self.click("Read the question: 4 notes, she takes 2 of them one after the other.")
        self.hl(stem, stem.wash("a $10 note, a $20 note, a $50 note and a $100 note", "blue"))
        grow_tree(self, tree, heads, ["1st note: 4 choices.", "2nd note: 3 notes are left."])

        self.click("Find the total amount for each outcome.")
        self.show(heads[2], rt=0.3)
        self.play(LaggedStart(*[FadeIn(t) for t in totals], lag_ratio=0.06), run_time=1.2)
        c = {1: BLUE, 2: PURPLE, 3: RED}
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|4]] \times [[2|3]] = [[3|12]]$", colors=c)
        self.show(r1)

        self.click("Favourable outcomes: at least $70.")
        self.hl(stem, stem.wash("at least $70", "pink"))
        good = [i for i, s in enumerate(sums) if s >= 70]
        self.hl(None, *[wash_box(*leaf_box(tree, i, 806, 912, P), "green", 0.55) for i in good], under=[vis])
        r2 = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= [[4|%d]]$" % len(good), colors={4: GREEN})
        self.show(r2)

        self.click("Denominator: 12 outcomes.")
        r3 = B.line(lhs=r"$\therefore\ P(\text{at least } \$70)$", rhs=r"$= \dfrac{[[4|8]]}{[[3|12]]}$", colors={3: RED, 4: GREEN})
        self.show(r3.untagged(3, 4))
        self.link(r1.tag(3), r3.tag(3))

        self.click("Numerator: 8 favourable outcomes.")
        self.link(r2.tag(4), r3.tag(4))

        self.click("Simplify.")
        self.show(B.line(rhs=r"$= \U{\dfrac{2}{3}}$"))
        self.answer(B, opts, (66, 479, 111, 511), "D")
        self.done()


class S6(TeachSlide):
    def construct(self):
        title = self.title("Short Question 6")
        stem = Crop(self, 20, (40, 440, 470, 511), 40, 54, 1.3)
        self.add(title, stem.img)
        B = Board(self, x=80, y=stem.bottom + 16, eq_x=412, right=566, size=18)

        P = 36
        xs = [640, 712, 784, 872]
        col = {"M": BLUE, "F": PINK}
        tree = Tree(grow(["M", "F"], ["M", "F"], ["M", "F"]), 604, xs[:3], 196, P, size=16, colors=col)
        heads = VGroup(*[label(h, size=12, color=GREY).move_to(at(x, 172)) for h, x in
                         zip(["1st", "2nd", "3rd", "Outcome"], xs)])
        outs = VGroup(*[label("".join(p), size=16).move_to(at(xs[3], tree.leaf_y[i])) for i, p in enumerate(tree.leaf_paths)])
        vis = VGroup(tree, heads, outs)
        self.register(vis, "visual")
        fem = [p.count("F") for p in tree.leaf_paths]

        self.click("Read the question: each kitten is male or female.")
        self.hl(stem, stem.wash("3 kittens", "yellow"), stem.wash("tree diagram", "blue"))
        r0 = B.line(text=r"Let M and F stand for male and female.")
        self.show(r0)
        grow_tree(self, tree, heads, ["1st kitten: M or F.", "2nd kitten: M or F.", "3rd kitten: M or F."])

        self.click("Read off the 8 outcomes.")
        self.show(heads[3], rt=0.3)
        self.play(LaggedStart(*[FadeIn(o) for o in outs], lag_ratio=0.08), run_time=1.0)
        c = {1: BLUE, 2: PURPLE, 3: GOLD, 4: RED}
        r1 = B.line(lhs=r"Number of possible outcomes", rhs=r"$= [[1|2]] \times [[2|2]] \times [[3|2]] = [[4|8]]$", colors=c)
        self.show(r1)

        def part(tag, phrase, hl, pick, lab, fav, lhs, ans, simp=None):
            self.click(f"{tag} {phrase}")
            self.hl(stem, stem.wash(phrase, hl))
            ws = [wash_box(*leaf_box(tree, i, 846, 900, P), hl, 0.55) for i in pick]
            self.hl(None, *ws, under=[vis])
            ra = B.line(part=tag, text=lab)
            rb = B.line(lhs=r"Number of favourable outcomes", rhs=r"$= %s$" % fav)
            self.show(ra)
            self.show(rb)
            self.click("Probability.")
            self.show(B.line(lhs=lhs, rhs=ans))
            return ws

        w1 = part("(a)", "all 3 kittens are female", "pink", [i for i, f in enumerate(fem) if f == 3], r"FFF",
                  r"1", r"$\therefore\ P(\text{all female})$", r"$= \U{\dfrac{1}{8}}$")
        self.clear_board(B)
        self.play(*[w.animate.set_fill(opacity=0) for w in w1], run_time=0.3)
        w2 = part("(b)", "exactly one of the kittens is female", "yellow", [i for i, f in enumerate(fem) if f == 1],
                  r"MMF, MFM, FMM", r"3", r"$\therefore\ P(\text{exactly one female})$", r"$= \U{\dfrac{3}{8}}$")
        self.clear_board(B)
        self.play(*[w.animate.set_fill(opacity=0) for w in w2], run_time=0.3)
        part("(c)", "at least one of the kittens is female", "green", [i for i, f in enumerate(fem) if f >= 1],
             r"All outcomes except MMM", r"8 - 1 = 7", r"$\therefore\ P(\text{at least one female})$", r"$= \U{\dfrac{7}{8}}$")
        self.done()
