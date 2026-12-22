"""Title, group-title, practice and summary slides for the JM12 + JM13 class deck."""

import os

os.environ["TEACH_DECK"] = "jm1213"

from manim import VGroup  # noqa: E402

from jm1213_deck_order import GROUPS, NAMES, qname  # noqa: E402,F401  (NAMES re-exported for the group modules)
from jm3031_teach import TeachSlide, at, sx, sy, Piece  # noqa: E402


def _centre(p, x, y):
    (x0, x1), (y0, y1) = sx(p), sy(p)
    p.shift(at(x, y) - at((x0 + x1) / 2, (y0 + y1) / 2))
    return p


class Title(TeachSlide):
    def construct(self):
        a = _centre(Piece(r"JM12 Identities and Factorization", size=40, font=r"\LCal"), 480, 214)
        b = _centre(Piece(r"JM13 Algebraic Fractions and Formulae", size=40, font=r"\LCal"), 480, 268)
        c = _centre(Piece(r"Intensive Class", size=22, font=r"\LCal"), 480, 360)
        for m in (a, b, c):
            self.register(m, "title")
        self.add(a, b, c)
        self.done("Title.")


def _big_title(name, top, title, subtitle, note, module):
    class T(TeachSlide):
        def construct(self):
            a = _centre(Piece(top, size=24, font=r"\LCal"), 480, 200)
            b = _centre(Piece(title, size=44, font=r"\LCal"), 480, 262)
            c = _centre(Piece(subtitle, size=22, font=r"\LCal"), 480, 330)
            for m in (a, b, c):
                self.register(m, "title")
            self.add(a, b, c)
            self.done(note)

    T.__name__ = T.__qualname__ = name
    T.__module__ = module
    return T


def make_group_title(g: int, title: str, subtitle: str, module=__name__):
    return _big_title(f"G{g}Title", r"Group %d" % g, title, subtitle, f"Group {g}: {title}.", module)


def make_concept_title(name: str, title: str, subtitle: str, module=__name__):
    return _big_title(name, r"Key Concepts", title, subtitle, f"Key concepts: {title}.", module)


def make_practice(g: int, module=__name__):
    """The page after a group's T question: the A questions the class now tries on their own."""
    items = [qname(q) for q in GROUPS[g][1:]]

    class GPractice(TeachSlide):
        def construct(self):
            a = _centre(Piece(r"Group %d" % g, size=24, font=r"\LCal"), 480, 150)
            b = _centre(Piece(r"Practice Questions", size=44, font=r"\LCal"), 480, 212)
            d = _centre(Piece(r"Please do", size=24, font=r"\LCal"), 480, 282)
            for m in (a, b, d):
                self.register(m, "title")
            self.add(a, b, d)
            for i, s in enumerate(items):
                p = _centre(Piece(s, size=25, font=r"\LCal"), 480, 326 + 41 * i)
                self.register(p, "work")
                self.add(p)
            self.done(f"Group {g} practice: {', '.join(items)}.")

    GPractice.__name__ = GPractice.__qualname__ = f"G{g}Practice"
    GPractice.__module__ = module
    return GPractice


OUTLINE = [
    ("Grouping terms", "2+2, 3+1, 3+2, 3+3 until a common factor appears"),
    ("Unknown constants", "compare like terms, or put in a good value of $x$"),
    ("Identities", "work out L.H.S. and R.H.S. separately"),
    ("Algebraic fractions", "factorize first; use the L.C.M. to add or subtract"),
    ("Substitution", "put the values in brackets, then solve"),
    ("Change of subject", "collect the subject on one side, then factorize"),
    ("Change in value", "new value $-$ original value"),
]


class Summary(TeachSlide):
    def construct(self):
        head = Piece("Summary", size=36, font=r"\LCal")
        head.place(80, 86)
        self.register(head, "title")
        self.add(head)
        y = 150
        for a, b in OUTLINE:
            p = Piece(r"\textbullet\ %s" % a, size=24, font=r"\LCal")
            p.place(96, y)
            q = Piece(b, size=17, font=r"\LCal")
            q.place(430, y)
            g = VGroup(p, q)
            self.register(g, "work")
            self.click(a)
            self.show(g, rt=0.5)
            y += 50
        self.done("Summary complete.")
