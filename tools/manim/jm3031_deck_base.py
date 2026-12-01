"""Title, group-title and summary slides for the JM3031 class deck (jm1517 look: plain Lucida Calligraphy)."""

from manim import LEFT, VGroup

from jm3031_deck_order import GROUPS, NAMES, qname  # noqa: F401  (NAMES re-exported for the group modules)
from jm3031_teach import CAL, TeachSlide, at, sx, sy, Piece


def _centre(p, x, y):
    (x0, x1), (y0, y1) = sx(p), sy(p)
    p.shift(at(x, y) - at((x0 + x1) / 2, (y0 + y1) / 2))
    return p


class Title(TeachSlide):
    def construct(self):
        a = _centre(Piece(r"JM30 Probabilities", size=44, font=r"\LCal"), 480, 218)
        b = _centre(Piece(r"JM31 Measures of Central Tendencies", size=40, font=r"\LCal"), 480, 270)
        c = _centre(Piece(r"Intensive Class", size=22, font=r"\LCal"), 480, 360)
        for m in (a, b, c):
            self.register(m, "title")
        self.add(a, b, c)
        self.done("Title.")


def make_group_title(g: int, title: str, subtitle: str, module=__name__):
    class GTitle(TeachSlide):
        def construct(self):
            a = _centre(Piece(r"Group %d" % g, size=24, font=r"\LCal"), 480, 200)
            b = _centre(Piece(title, size=44, font=r"\LCal"), 480, 262)
            c = _centre(Piece(subtitle, size=22, font=r"\LCal"), 480, 330)
            for m in (a, b, c):
                self.register(m, "title")
            self.add(a, b, c)
            self.done(f"Group {g}: {title}.")

    GTitle.__name__ = GTitle.__qualname__ = f"G{g}Title"
    GTitle.__module__ = module
    return GTitle


def make_concept_title(name: str, title: str, subtitle: str, module=__name__):
    class KTitle(TeachSlide):
        def construct(self):
            a = _centre(Piece(r"Key Concepts", size=24, font=r"\LCal"), 480, 200)
            b = _centre(Piece(title, size=44, font=r"\LCal"), 480, 262)
            c = _centre(Piece(subtitle, size=22, font=r"\LCal"), 480, 330)
            for m in (a, b, c):
                self.register(m, "title")
            self.add(a, b, c)
            self.done(f"Key concepts: {title}.")

    KTitle.__name__ = KTitle.__qualname__ = name
    KTitle.__module__ = module
    return KTitle


def make_practice(g: int, module=__name__):
    """The page after a group's T question: the A questions the class now tries on their own."""
    items = [qname(q) for q in GROUPS[g][1:]]

    class GPractice(TeachSlide):
        def construct(self):
            a = _centre(Piece(r"Group %d" % g, size=24, font=r"\LCal"), 480, 150)
            b = _centre(Piece(r"Practice Questions", size=44, font=r"\LCal"), 480, 212)
            for m in (a, b):
                self.register(m, "title")
            self.add(a, b)
            for i, s in enumerate(items):
                p = _centre(Piece(s, size=26, font=r"\LCal"), 480, 296 + 46 * i)
                self.register(p, "work")
                self.add(p)
            self.done(f"Group {g} practice: {', '.join(items)}.")

    GPractice.__name__ = GPractice.__qualname__ = f"G{g}Practice"
    GPractice.__module__ = module
    return GPractice


OUTLINE = [
    ("Basic probability", "count all outcomes, then the favourable ones"),
    ("Tabulation", "two-stage events in a table"),
    ("Tree diagrams", "three-stage events branch by branch"),
    ("Expected value", "sum of value $\\times$ probability"),
    ("Unknowns", "use the mean, median and mode to set up equations"),
    ("Choosing an average", "extreme values pull the mean"),
    ("Frequency distributions", "mean, median and mode from a table or graph"),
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
            q.place(450, y)
            g = VGroup(p, q)
            self.register(g, "work")
            self.click(a)
            self.show(g, rt=0.5)
            y += 50
        self.done("Summary complete.")
