"""Group 7 — formulae in context and change in value: (a) change the subject, (b) use it."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm3031_teach import BLUE, BOOK, GREEN, RED, Board, Crop, TeachSlide  # noqa: E402
from jm1213_deck_base import GROUPS, make_group_title, make_practice  # noqa: E402

G7Title = make_group_title(7, "Formulae and Change in Value", "Change in value $=$ new value $-$ original value", __name__)
G7Practice = make_practice(7, __name__)
GROUP = ["G7Title", "G7Practice", *GROUPS[7]]


class S54(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 54"))
        k = 1.12
        q1 = Crop(self, 43, (44, 308, 521, 421), 40, 54, k)
        q2 = Crop(self, 43, (68, 421, 370, 440), 40 + (68 - 44) * k, 54 + (421 - 308) * k, k)
        cone = Crop(self, 43, (410, 429, 557, 576), 790, 250, 1.0)
        self.add(q1.img, q2.img, cone.img)
        L = Board(self, x=110, y=q2.bottom + 18, eq_x=200, right=440, size=19, pitch=44)
        R = Board(self, x=480, y=q2.bottom + 18, eq_x=520, right=780, size=19, pitch=44)
        c = {1: RED}

        self.click("(a) Make l the subject: keep the l term alone.")
        self.hl(q1, q1.wash(rect=(260, 337, 341, 355), color="yellow"), q1.wash(rect=(69, 388, 267, 402), color="blue"))
        self.show(L.line(part="(a)", lhs=r"$A$", rhs=r"$= \pi r^2 + [[1|\pi r l]]$", colors=c))
        self.show(L.line(lhs=r"$A - \pi r^2$", rhs=r"$= [[1|\pi r l]]$", colors=c))

        self.click("Divide both sides by πr.")
        self.show(L.line(lhs=r"$l$", rhs=r"$= \U{\dfrac{A - \pi r^2}{\pi r}}$"))

        self.click("(b) r = 5 and A = 60π: substitute into the formula from (a).")
        self.hl(q1, q1.wash(rect=(69, 406, 517, 420), color="green"))
        self.hl(q2, q2.wash(rect=(93, 423, 368, 438), color="green"))
        self.show(R.line(part="(b)", text=r"When $r = 5$ and $A = 60\pi$,"))
        self.show(R.line(lhs=r"$l$", rhs=r"$= \dfrac{60\pi - \pi(5)^2}{\pi(5)}$"))

        self.click("Simplify.")
        self.show(R.line(rhs=r"$= \dfrac{35\pi}{5\pi}$"))
        self.show(R.line(rhs=r"$= 7$"))
        self.show(R.line(text=r"$\therefore$ The slant height is \U{7 cm}."))
        self.done()


def change_in_value(scene, page, rect, a, b, k=1.3):
    """(a) rows, then (b) rows written on the right; each item is (note, [line kwargs, ...])."""
    q = Crop(scene, page, rect, 40, 54, k)
    scene.add(q.img)
    L = Board(scene, x=100, y=q.bottom + 22, eq_x=240, right=460, size=19, pitch=44)
    R = Board(scene, x=500, y=q.bottom + 22, eq_x=600, right=944, size=18, pitch=44, gap=15)
    for board, steps in ((L, a), (R, b)):
        for note, rows in steps:
            scene.click(note)
            for row in rows:
                scene.show(board.line(**row))
    scene.done()


class S55(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 55"))
        c = {1: RED, 2: BLUE}
        change_in_value(self, 44, (43, 76, 472, 130), [
            ("(a) Make n the subject: expand, then keep the n term alone.", [
                dict(part="(a)", lhs=r"$2(3m + n)$", rhs=r"$= m + 7$"),
                dict(lhs=r"$6m + 2n$", rhs=r"$= m + 7$"),
                dict(lhs=r"$2n$", rhs=r"$= 7 - 5m$"),
            ]),
            ("Divide by 2.", [dict(lhs=r"$n$", rhs=r"$= \U{\dfrac{7 - 5m}{2}}$")]),
        ], [
            ("(b) m increases by 2: replace m by (m + 2) to get the new n.", [
                dict(part="(b)", text=r"Change in the value of $n$"),
                dict(rhs=r"$= [[1|\dfrac{7 - 5(m + 2)}{2}]] - [[2|\dfrac{7 - 5m}{2}]]$", colors=c),
            ]),
            ("New value minus original value: the m terms cancel.", [
                dict(rhs=r"$= \dfrac{7 - 5m - 10 - 7 + 5m}{2}$"),
                dict(rhs=r"$= -5$"),
                dict(text=r"$\therefore$ $n$ is \U{decreased by 5}."),
            ]),
        ])


class S56(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 56"))
        c = {1: RED, 2: BLUE}
        change_in_value(self, 44, (43, 417, 434, 471), [
            ("(a) Make b the subject: expand, then keep the b term alone.", [
                dict(part="(a)", lhs=r"$3(4a + b)$", rhs=r"$= a + 9$"),
                dict(lhs=r"$12a + 3b$", rhs=r"$= a + 9$"),
                dict(lhs=r"$3b$", rhs=r"$= 9 - 11a$"),
            ]),
            ("Divide by 3.", [dict(lhs=r"$b$", rhs=r"$= \U{\dfrac{9 - 11a}{3}}$")]),
        ], [
            ("(b) a increases by 3: replace a by (a + 3).", [
                dict(part="(b)", text=r"Change in the value of $b$"),
                dict(rhs=r"$= [[1|\dfrac{9 - 11(a + 3)}{3}]] - [[2|\dfrac{9 - 11a}{3}]]$", colors=c),
            ]),
            ("Subtract: the a terms cancel.", [
                dict(rhs=r"$= \dfrac{9 - 11a - 33 - 9 + 11a}{3}$"),
                dict(rhs=r"$= -11$"),
                dict(text=r"$\therefore$ $b$ is \U{decreased by 11}."),
            ]),
        ])


class S57(TeachSlide):
    def construct(self):
        self.add(self.title("Long Question 57"))
        c = {1: RED, 2: BLUE}
        change_in_value(self, 45, (43, 76, 436, 130), [
            ("(a) Make y the subject: expand, then collect the y terms.", [
                dict(part="(a)", lhs=r"$2(x + 2y)$", rhs=r"$= y + 8$"),
                dict(lhs=r"$2x + 4y$", rhs=r"$= y + 8$"),
                dict(lhs=r"$3y$", rhs=r"$= 8 - 2x$"),
            ]),
            ("Divide by 3.", [dict(lhs=r"$y$", rhs=r"$= \U{\dfrac{8 - 2x}{3}}$")]),
        ], [
            ("(b) x decreases by 3: replace x by (x − 3).", [
                dict(part="(b)", text=r"Change in the value of $y$"),
                dict(rhs=r"$= [[1|\dfrac{8 - 2(x - 3)}{3}]] - [[2|\dfrac{8 - 2x}{3}]]$", colors=c),
            ]),
            ("Subtract: the x terms cancel.", [
                dict(rhs=r"$= \dfrac{8 - 2x + 6 - 8 + 2x}{3}$"),
                dict(rhs=r"$= 2$"),
                dict(text=r"$\therefore$ $y$ is \U{increased by 2}."),
            ]),
        ])


REFINED = BOOK / "source" / "refined_QUE.pdf"  # Long 58 and 59 of the refined set; not in the students' booklet


class X1(TeachSlide):
    def construct(self):
        self.add(self.title("Extra Question 1"))
        q = Crop(self, 35, (78, 84, 555, 196), 40, 54, 1.3, src=REFINED)
        self.add(q.img)
        L = Board(self, x=90, y=q.bottom + 18, eq_x=220, right=460, size=19, pitch=42)
        R = Board(self, x=520, y=q.bottom + 18, eq_x=560, right=944, size=19, pitch=42)
        c = {1: RED}

        self.click("(a) Make C the subject: keep the C term alone.")
        self.hl(q, q.wash(rect=(512, 86, 534, 100), color="yellow"), q.wash(rect=(78, 109, 124, 133), color="yellow"),
                q.wash(rect=(78, 141, 270, 154), color="blue"))
        self.show(L.line(part="(a)", lhs=r"$F$", rhs=r"$= [[1|\dfrac{9}{5}C]] + 32$", colors=c))
        self.show(L.line(lhs=r"$F - 32$", rhs=r"$= [[1|\dfrac{9}{5}C]]$", colors=c))

        self.click("Multiply by 5, then divide by 9.")
        self.show(L.line(lhs=r"$C$", rhs=r"$= \U{\dfrac{5(F - 32)}{9}}$"))

        self.click("(b) F = 95: substitute into the formula from (a).")
        self.hl(q, q.wash(rect=(364, 160, 393, 174), color="green"))
        self.show(R.line(part="(b)", text=r"When $F = 95$,"))
        self.show(R.line(lhs=r"$C$", rhs=r"$= \dfrac{5(95 - 32)}{9}$"))

        self.click("Simplify and state the unit.")
        self.show(R.line(rhs=r"$= \dfrac{5(63)}{9}$"))
        self.show(R.line(rhs=r"$= 35$"))
        self.show(R.line(text=r"$\therefore$ The temperature was \U{$35°$C}."))
        self.done()


class X2(TeachSlide):
    def construct(self):
        self.add(self.title("Extra Question 2"))
        q = Crop(self, 35, (78, 420, 557, 527), 40, 54, 1.3, src=REFINED)
        self.add(q.img)
        L = Board(self, x=90, y=q.bottom + 18, eq_x=200, right=460, size=19, pitch=42)
        R = Board(self, x=520, y=q.bottom + 18, eq_x=560, right=944, size=19, pitch=42)
        c = {1: RED}

        self.click("(a) Make b the subject: first clear the fraction.")
        self.hl(q, q.wash(rect=(293, 422, 346, 445), color="yellow"), q.wash(rect=(78, 473, 269, 486), color="blue"))
        self.show(L.line(part="(a)", lhs=r"$A$", rhs=r"$= \dfrac{h(a + b)}{2}$"))
        self.show(L.line(lhs=r"$2A$", rhs=r"$= h(a + b)$"))

        self.click("Divide by h, then subtract a.")
        self.show(L.line(lhs=r"$\dfrac{2A}{h}$", rhs=r"$= a + [[1|b]]$", colors=c))
        self.show(L.line(lhs=r"$b$", rhs=r"$= \U{\dfrac{2A}{h} - a}$"))

        self.click("(b) A = 54, h = 6 and a = 7: substitute.")
        self.hl(q, q.wash(rect=(95, 492, 547, 505), color="green"))
        self.show(R.line(part="(b)", text=r"When $A = 54$, $h = 6$ and $a = 7$,"))
        self.show(R.line(lhs=r"$b$", rhs=r"$= \dfrac{2(54)}{6} - 7$"))

        self.click("Simplify and state the unit.")
        self.show(R.line(rhs=r"$= 18 - 7$"))
        self.show(R.line(rhs=r"$= 11$"))
        self.show(R.line(text=r"$\therefore$ The other side is \U{11 cm} long."))
        self.done()
