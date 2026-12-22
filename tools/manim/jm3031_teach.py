"""JM3031 class-deck engine in the jm1517 intensive-slide format.

White 960 x 540 pt page. Aptos title, the question cropped straight from the QUE PDF (always on
screen, key phrases washed with highlighter), HK exam-style working in bold Lucida Handwriting
typeset by XeLaTeX (every symbol is LaTeX, every fraction one \\dfrac), '=' aligned in a column,
and a teaching visual in its own zone. Every click is audited for overlaps and page bounds.
"""

from __future__ import annotations

import os
from pathlib import Path

import numpy as np
from manim import (
    BLACK, LEFT, RIGHT, UP, DOWN, WHITE, Create, FadeIn, FadeOut, ImageMobject, Indicate,
    LaggedStart, Line, Rectangle, Tex, TexTemplate, TransformFromCopy, VGroup, VMobject, config,
)
from manim_slides import Slide

ROOT = Path(__file__).resolve().parents[2]
# TEACH_DECK picks the booklet; deck modules set it before importing this engine
DECKS = {
    "jm3031": ("S3 Intensive Set - JM30 and JM31 (QUE) (1).pdf", "S3 Intensive Set - JM30 and JM31 (ANS).pdf"),
    "jm1213": ("Intensive Set_JM12 + JM 13_(QUE).pdf", "Intensive Set_JM12 + JM 13_(ANS).pdf"),
}
DECK_ID = os.environ.get("TEACH_DECK", "jm3031")
BOOK = ROOT / "books" / DECK_ID
QUE = BOOK / "source" / DECKS[DECK_ID][0]
ANS = BOOK / "source" / DECKS[DECK_ID][1]
ORDER_MODULE = f"{DECK_ID}_deck_order"
CROPS = BOOK / "reference" / "class" / "crops2"
AUDIT_LOG = BOOK / "reference" / "class" / "layout-audit.log"
STRICT = os.environ.get("JM3031_STRICT_AUDIT", "1") == "1"
FAST = os.environ.get("JM3031_FAST") == "1"

W_FONTS = "C:/Windows/Fonts/"
CLOUD = "C:/Users/Kinny/AppData/Local/Microsoft/FontCache/4/CloudFonts/"
NTAGS = 24
PREAMBLE = r"""
\usepackage{fontspec}
\usepackage{unicode-math}
\usepackage{xcolor}
\setmathfont{Cambria Math}
\setmathfont{LHANDW.TTF}[Path=%(w)s, range={up/{num,latin,Latin}, it/{latin,Latin}}, FakeBold=1.6]
\setmathfont{Cambria Math}[range={"002B,"2212,"00D7,"00F7,"003D,"003C,"003E,"2264,"2265,"2260,"2234,"2235,"0028,"0029,"002E,"002C,"0024,"00B0,"2192}, FakeBold=1.2]
\newfontfamily\LHand{LHANDW.TTF}[Path=%(w)s, BoldFont=LHANDW.TTF, BoldFeatures={FakeBold=2}]
\newfontfamily\LCal{LCALLIG.TTF}[Path=%(w)s, BoldFont=LCALLIG.TTF, BoldFeatures={FakeBold=2}]
\newfontfamily\AptosD{30169865670.ttf}[Path=%(c)sAptos Display/, BoldFont=32677218994.ttf]
\newfontfamily\Aptos{30153066857.ttf}[Path=%(c)sAptos/, BoldFont=32483553004.ttf]
\newcommand{\U}[1]{\underline{\underline{#1}}}
""" % {"w": W_FONTS, "c": CLOUD} + "".join(
    r"\definecolor{k%d}{RGB}{%d,0,%d}" % (k, 10 * k + 5, 250 - 10 * k) + "\n" for k in range(NTAGS)
)
TEMPLATE = TexTemplate(tex_compiler="xelatex", output_format=".xdv", preamble=PREAMBLE)

config.background_color = WHITE
PT = 8.0 / 540.0
HAND = r"\LHand\bfseries"
CAL = r"\LCal\bfseries"

# jm1517 palette: one colour per quantity, black for operators and words.
INK = "#111111"
RED = "#e0262f"
GREEN = "#1e9e3c"
BLUE = "#1f5fd1"
PURPLE = "#8e3fb8"
GOLD = "#c98a00"
ORANGE = "#e8730c"
GREY = "#6b6b6b"
TEAL = "#0f8f8f"
PINK = "#d0287a"
# translucent highlighter washes (jm1517 question marks)
HL = {"yellow": "#ffe35a", "pink": "#ff9ec9", "blue": "#8fd3ff", "green": "#9be39b", "orange": "#ffbe73", "purple": "#d5b3ff"}
HL_OPACITY = 0.5


def at(x, y):
    """Slide point (960 x 540, origin top-left) -> scene coordinates."""
    return np.array([-config.frame_width / 2 + x * PT, config.frame_height / 2 - y * PT, 0.0])


def sx(m):
    return (m.get_left()[0] + config.frame_width / 2) / PT, (m.get_right()[0] + config.frame_width / 2) / PT


def sy(m):
    return (config.frame_height / 2 - m.get_top()[1]) / PT, (config.frame_height / 2 - m.get_bottom()[1]) / PT


def box(m):
    (x0, x1), (y0, y1) = sx(m), sy(m)
    return x0, y0, x1, y1


_UNIT = None


def _unit():
    """Scale that makes 1 bp of TeX = 1 slide point."""
    global _UNIT
    if _UNIT is None:
        probe = Tex(r"\rule{10bp}{100bp}", tex_template=TEMPLATE)
        _UNIT = 100 * PT / probe.height
    return _UNIT


def _leaves(m):
    return [s for s in m.family_members_with_points() if isinstance(s, VMobject)]


def _hex(m):
    try:
        return m.get_fill_color().to_hex().lower()
    except Exception:
        return ""


def _defuse(src):
    """Manim splits Tex source at '{{' and '}}'; keep TeX meaning but break the pairs."""
    while "{{" in src or "}}" in src:
        src = src.replace("{{", r"{\relax{").replace("}}", r"}\relax}")
    return src


_OPS = r"(?:=|\+|-|<|>|\\leq|\\geq|\\times|\\neq)"


def _breathe(src):
    """Bold Lucida letters overhang their advance width; kern before a following operator."""
    import re

    src = re.sub(r"(?<![\\A-Za-z])((?:[A-Za-z]{2,}|[A-Za-z]))\s+\$", lambda m: m.group(1) + r"\kern0.12em\ $", src)
    parts = re.split(r"(?<!\\)\$", src)

    def letter(m):
        g = m.group(0)
        if g.startswith("\\"):
            return g
        return g + (r"\mkern2mu" if g.isdigit() else r"\mkern5mu")

    for i in range(1, len(parts), 2):
        parts[i] = re.sub(r"\\[A-Za-z]+|[A-Za-z0-9](?=\s*%s)" % _OPS, letter, parts[i])
    return "$".join(parts)


TAG_HEX = {("#%02x%02x%02x" % (10 * k + 5, 0, 250 - 10 * k)): k for k in range(NTAGS)}


class Piece(VGroup):
    """One TeX run positioned by its baseline anchor; leaves grouped by colour tag."""

    def __init__(self, body, size=19, font=HAND, colors=None, anchor="l"):
        # A white Aptos full stop marks the baseline (Manim misplaces \rule boxes, glyphs are exact).
        mark = r"{\Aptos\fontsize{8bp}{8bp}\selectfont\textcolor{white}{.}}"
        body = r"\mbox{%s}" % _breathe(body)
        if anchor == "l":
            src = r"{%s\fontsize{%sbp}{%sbp}\selectfont \leavevmode\llap{%s}%s}" % (font, size, round(size * 1.25, 2), mark, body)
        else:
            src = r"{%s\fontsize{%sbp}{%sbp}\selectfont \leavevmode %s\rlap{%s}}" % (font, size, round(size * 1.25, 2), body, mark)
        t = Tex(_defuse(src), tex_template=TEMPLATE, color=INK)
        t.scale(_unit())
        leaves = _leaves(t)
        marks = [l for l in leaves if _hex(l) == "#ffffff"]
        if len(marks) != 1:
            raise LayoutError(f"baseline mark not unique in {body!r}")
        anchor_leaf = marks[0]
        super().__init__()
        self.size = size
        corner = anchor_leaf.get_corner(DOWN + (RIGHT if anchor == "l" else LEFT))
        self._anchor = corner.copy()
        self.tags: dict[int, list] = {}
        colors = colors or {}
        for leaf in leaves:
            if leaf is anchor_leaf:
                continue
            k = TAG_HEX.get(_hex(leaf))
            if k is not None:
                self.tags.setdefault(k, []).append(leaf)
                c = colors.get(k, INK)
                leaf.set_fill(c, opacity=1).set_stroke(c, width=0, opacity=0)
            self.add(leaf)

    def place(self, x, baseline):
        """Put the anchor (left end, or right end for anchor='r') on (x, baseline) in slide pt."""
        self.shift(at(x, baseline) - self._anchor)
        self._anchor = at(x, baseline)
        return self

    def tag(self, *ks):
        return VGroup(*[l for k in ks for l in self.tags.get(k, [])])

    @property
    def baseline(self):
        return (config.frame_height / 2 - self._anchor[1]) / PT


BIN = {"+", "-", r"\times", r"\div", r"\pm"}
REL = {"=", "<", ">", r"\leq", r"\geq", r"\neq"}


def tagged(s):
    """[[k|text]] -> \\textcolor{k<k>}{text}; a lone operator keeps its TeX spacing (\\mathbin / \\mathrel)."""
    import re

    def sub(m):
        k, body = m.group(1), m.group(2)
        if body.strip() in BIN:
            return r"\mathbin{\textcolor{k%s}{%s}}" % (k, body.strip())
        if body.strip() in REL:
            return r"\mathrel{\textcolor{k%s}{%s}}" % (k, body.strip())
        return r"\textcolor{k%s}{%s}" % (k, body)

    return re.sub(r"\[\[(\d+)\|(.*?)\]\]", sub, s)


class Row(VGroup):
    def __init__(self, pieces):
        super().__init__(*pieces)
        self.pieces = pieces

    def tag(self, *ks):
        return VGroup(*[l for p in self.pieces for k in ks for l in p.tags.get(k, [])])

    def untagged(self, *skip):
        skip_ids = {id(l) for p in self.pieces for k in skip for l in p.tags.get(k, [])}
        return VGroup(*[l for p in self.pieces for l in p.submobjects if id(l) not in skip_ids])


class Board:
    """Working column: rows of [part] [lhs][= rhs][(reason)] or free text, '=' in one column."""

    def __init__(self, scene, x, y, eq_x=None, reason_x=None, right=None, bottom=528, size=19, gap=9, pitch=27):
        self.s, self.x, self.y0, self.eq_x, self.reason_x = scene, x, y, eq_x, reason_x
        self.right = right
        self.bottom, self.size, self.gap, self.pitch = bottom, size, gap, pitch
        self.cursor = y
        self.last_base = None
        self.rows: list[Row] = []

    def _fit(self, pieces):
        top = min(sy(p)[0] for p in pieces)
        bot = max(sy(p)[1] for p in pieces)
        base = pieces[0].baseline
        return base - top, bot - base

    def line(self, text=None, lhs=None, rhs=None, reason=None, part=None, colors=None, indent=0, x=None, eq_x=None,
             size=None, gap=None):
        size = size or self.size
        colors = colors or {}
        eq_x = eq_x or self.eq_x
        x0 = self.x if x is None else x
        pieces = []
        if part:
            pieces.append(Piece(part, size=size, font=CAL, colors=colors).place(x0 - 2, 0))
        if text is not None:
            pieces.append(Piece(tagged(text), size=size, colors=colors).place(x0 + indent, 0))
        if lhs is not None:
            pieces.append(Piece(tagged(lhs), size=size, colors=colors, anchor="r").place(eq_x - 9, 0))
        if rhs is not None:
            pieces.append(Piece(tagged(rhs), size=size, colors=colors).place(eq_x, 0))
        if reason is not None:
            rx = self.reason_x or (max(sx(p)[1] for p in pieces) + 16)
            pieces.append(Piece(tagged(reason), size=size, colors=colors).place(rx, 0))
        if part and len(pieces) > 1:
            # the label sits in the margin to the left of its first line
            lab = pieces[0]
            lab.place(x0 - 2 - (sx(lab)[1] - sx(lab)[0]) - 10, 0)
        asc, desc = self._fit(pieces)
        base = self.cursor + asc
        if self.last_base is not None:
            base = max(base, self.last_base + self.pitch)
        for p in pieces:
            p.place((p._anchor[0] + config.frame_width / 2) / PT, base)
        self.last_base = base
        self.cursor = base + desc + (self.gap if gap is None else gap)
        row = Row(pieces)
        if self.cursor - (self.gap if gap is None else gap) > self.bottom:
            raise LayoutError(f"{type(self.s).__name__}: working runs past y={self.bottom} ({self.cursor:.0f})")
        body = pieces[1:] if part else pieces
        if body and min(sx(p)[0] for p in body) < self.x - 1:
            raise LayoutError(f"{type(self.s).__name__}: row starts left of the working column "
                              f"({min(sx(p)[0] for p in body):.0f} < {self.x}); move eq_x right")
        if self.right is not None and max(sx(p)[1] for p in pieces) > self.right:
            raise LayoutError(f"{type(self.s).__name__}: row wider than working column ({max(sx(p)[1] for p in pieces):.0f} > {self.right})")
        self.rows.append(row)
        self.s.register(row, "work")
        return row

    def space(self, h):
        self.cursor += h
        self.last_base = None if h > 0 else self.last_base

    def clear(self):
        rows, self.rows = self.rows, []
        self.cursor, self.last_base = self.y0, None
        for r in rows:
            self.s.unregister(r)
        return rows


class LayoutError(RuntimeError):
    pass


class Crop:
    """A rectangle of the QUE PDF placed at a fixed scale; phrases can be washed with highlighter."""

    def __init__(self, scene, page, rect, x, y, scale=1.3, transparent=True, hide=(), ans=False, src=None):
        import fitz
        from PIL import Image

        self.page_no, self.rect, self.x, self.y, self.k = page, rect, x, y, scale
        CROPS.mkdir(parents=True, exist_ok=True)
        zoom = 2 * scale * config.pixel_width / 1920
        tag = "".join(f"_h{'-'.join(str(round(v)) for v in h)}" for h in hide)
        name = f"{Path(src).stem + '_' if src else 'a' if ans else 'p'}{page}_{'_'.join(str(round(v)) for v in rect)}_{zoom:.3f}_{int(transparent)}{tag}.png"
        path = CROPS / name
        doc = fitz.open(src or (ANS if ans else QUE))
        self.page = doc[page - 1]
        if not path.exists():
            pix = self.page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=fitz.Rect(*rect), alpha=False)
            im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            if hide:
                # hide: whiten the black ink (e.g. the next box's number badge) in these PDF rects; grey box borders stay
                a = np.asarray(im).copy()
                lum = a.mean(axis=2)
                for h in hide:
                    x0, y0 = max(0, int((h[0] - rect[0]) * zoom)), max(0, int((h[1] - rect[1]) * zoom))
                    x1, y1 = int((h[2] - rect[0]) * zoom) + 1, int((h[3] - rect[1]) * zoom) + 1
                    ink = lum[y0:y1, x0:x1] < 100
                    for _ in range(3):  # take in the anti-aliased rim of the ink too
                        grown = ink.copy()
                        grown[1:] |= ink[:-1]
                        grown[:-1] |= ink[1:]
                        grown[:, 1:] |= ink[:, :-1]
                        grown[:, :-1] |= ink[:, 1:]
                        ink = grown
                    a[y0:y1, x0:x1][ink] = 255
                im = Image.fromarray(a)
            if transparent:
                g = np.asarray(im.convert("L"), dtype=np.uint8)
                rgba = np.zeros((g.shape[0], g.shape[1], 4), dtype=np.uint8)
                rgba[..., 3] = 255 - g
                im = Image.fromarray(rgba, "RGBA")
            im.save(path)
        self.img = ImageMobject(str(path))
        self.img.set_resampling_algorithm(2)  # bilinear; pixels are 1:1 at 1080p anyway
        w = (rect[2] - rect[0]) * scale
        self.img.width = w * PT
        self.img.move_to(at(x, y), aligned_edge=UP + LEFT)
        self.w, self.h = w, (rect[3] - rect[1]) * scale
        self.scene = scene
        scene.register(self.img, "question")

    @property
    def bottom(self):
        return self.y + self.h

    @property
    def right(self):
        return self.x + self.w

    def to_slide(self, px, py):
        return self.x + (px - self.rect[0]) * self.k, self.y + (py - self.rect[1]) * self.k

    def find(self, phrase, n=0):
        import fitz
        hits = self.page.search_for(phrase, clip=fitz.Rect(*self.rect))
        if len(hits) <= n:
            raise LayoutError(f"phrase {phrase!r} not found in crop p{self.page_no} {self.rect}")
        return hits[n]

    def word(self, text, n=0, line_y=None):
        """PDF rect of the n-th whole word `text` inside the crop (optionally on the line at line_y)."""
        hits = [w for w in self.page.get_text("words")
                if w[4] == text and w[0] >= self.rect[0] and w[2] <= self.rect[2] and w[1] >= self.rect[1] - 1
                and w[3] <= self.rect[3] + 1 and (line_y is None or w[1] - 2 <= line_y <= w[3] + 2)]
        hits.sort(key=lambda w: (round(w[1]), w[0]))
        if len(hits) <= n:
            raise LayoutError(f"word {text!r} not found in crop p{self.page_no} {self.rect}")
        return hits[n][:4]

    def at_pdf(self, mob, px, py):
        """Centre a mobject on a PDF point inside the crop (e.g. to fill in a table cell)."""
        mob.move_to(at(*self.to_slide(px, py)))
        return mob

    def wash(self, phrase=None, color="yellow", n=0, rect=None, pad=1.5):
        """Translucent highlighter over a phrase (or a PDF rect), drawn beneath the transparent crop."""
        r = rect if rect is not None else self.find(phrase, n)
        x0, y0 = self.to_slide(r[0], r[1])
        x1, y1 = self.to_slide(r[2], r[3])
        m = Rectangle(width=(x1 - x0 + 2 * pad) * PT, height=(y1 - y0 + 2 * pad) * PT, stroke_width=0,
                      fill_color=HL.get(color, color), fill_opacity=HL_OPACITY)
        m.move_to(at((x0 + x1) / 2, (y0 + y1) / 2))
        return m

    def region(self, rect):
        x0, y0 = self.to_slide(rect[0], rect[1])
        x1, y1 = self.to_slide(rect[2], rect[3])
        return x0, y0, x1, y1


def label(body, size=16, font=HAND, color=INK):
    """A visual's text (LaTeX); centre it with .move_to(at(x, y))."""
    p = Piece(body, size=size, font=font)
    p.set_color(color)
    return p


def wash_box(x0, y0, x1, y1, color="yellow", opacity=HL_OPACITY):
    m = Rectangle(width=(x1 - x0) * PT, height=(y1 - y0) * PT, stroke_width=0, fill_color=HL.get(color, color),
                  fill_opacity=opacity)
    return m.move_to(at((x0 + x1) / 2, (y0 + y1) / 2))


class Grid(VGroup):
    """Ruled table in slide points; cell(r, c) gives the centre, put(r, c, mob) places a label."""

    def __init__(self, x, y, col_w, row_h, stroke=1.4, color=INK, header_fill=None, header_rows=1, header_cols=1):
        super().__init__()
        self.x, self.y, self.cw, self.rh = x, y, list(col_w), list(row_h)
        self.xs = [x + sum(self.cw[:i]) for i in range(len(self.cw) + 1)]
        self.ys = [y + sum(self.rh[:i]) for i in range(len(self.rh) + 1)]
        self.fills = VGroup()
        if header_fill:
            if header_rows:
                self.fills.add(wash_box(self.xs[0], self.ys[0], self.xs[-1], self.ys[header_rows], header_fill, 0.35))
            if header_cols:
                self.fills.add(wash_box(self.xs[0], self.ys[header_rows], self.xs[header_cols], self.ys[-1], header_fill, 0.35))
        lines = VGroup()
        for xx in self.xs:
            lines.add(Line(at(xx, self.ys[0]), at(xx, self.ys[-1]), color=color, stroke_width=stroke))
        for yy in self.ys:
            lines.add(Line(at(self.xs[0], yy), at(self.xs[-1], yy), color=color, stroke_width=stroke))
        self.lines = lines
        self.add(self.fills, lines)

    def cell(self, r, c):
        return (self.xs[c] + self.xs[c + 1]) / 2, (self.ys[r] + self.ys[r + 1]) / 2

    def cell_box(self, r, c, r1=None, c1=None, inset=2.0):
        r1 = r if r1 is None else r1
        c1 = c if c1 is None else c1
        return self.xs[c] + inset, self.ys[r] + inset, self.xs[c1 + 1] - inset, self.ys[r1 + 1] - inset

    def put(self, r, c, mob):
        mob.move_to(at(*self.cell(r, c)))
        return mob


def grow(*levels):
    """Uniform tree: grow(['M','F'], ['M','F']) -> nested [(label, children), ...]."""
    if not levels:
        return []
    return [(lab, grow(*levels[1:])) for lab in levels[0]]


class Tree(VGroup):
    """Left-to-right tree diagram. nodes = [(label, children), ...]; xs = label x per depth (slide pt)."""

    def __init__(self, nodes, root_x, xs, y0, pitch, size=14, color=INK, colors=None):
        super().__init__()
        self.levels = [VGroup() for _ in xs]
        self.leaf_paths, self.leaf_y = [], []
        colors = colors or {}

        def leaves(n):
            return 1 if not n[1] else sum(leaves(c) for c in n[1])

        def build(children, depth, start, parent_pt, path):
            i = start
            for lab, kids in children:
                n_leaf = leaves((lab, kids))
                y = y0 + pitch * (i + (n_leaf - 1) / 2)
                txt = label(lab, size=size, color=colors.get(lab, color)).move_to(at(xs[depth], y))
                lx0, lx1 = sx(txt)
                ln = Line(parent_pt, at(lx0 - 4, y), color=GREY, stroke_width=1.6)
                self.levels[depth].add(VGroup(ln, txt))
                if kids:
                    build(kids, depth + 1, i, at(lx1 + 4, y), path + (lab,))
                else:
                    self.leaf_paths.append(path + (lab,))
                    self.leaf_y.append(y)
                i += n_leaf

        total = sum(leaves(n) for n in nodes)
        root = at(root_x, y0 + pitch * (total - 1) / 2)
        build(nodes, 0, 0, root, ())
        self.add(*self.levels)


def cards(values, x, y, w=30, h=30, gap=6, size=15, color=INK, stroke=INK):
    """A row of boxed data values (top-left at x, y)."""
    out = VGroup()
    for i, v in enumerate(values):
        cx = x + i * (w + gap) + w / 2
        r = Rectangle(width=w * PT, height=h * PT, stroke_color=stroke, stroke_width=1.5, fill_opacity=0).move_to(at(cx, y + h / 2))
        t = label(v, size=size, color=color).move_to(at(cx, y + h / 2))
        out.add(VGroup(r, t))
    return out


class TeachSlide(Slide):
    """Base scene: title + question crop are on screen from the first frame; one click per step."""

    TITLE = ""

    def render(self, *args, **kwargs):
        if FAST:  # layout check only: no manim-slides bookkeeping
            from manim import Scene
            return Scene.render(self, *args, **kwargs)
        return super().render(*args, **kwargs)

    def next_slide(self, *args, **kwargs):
        if not FAST:
            super().next_slide(*args, **kwargs)

    def setup(self):
        super().setup()
        self.camera.background_color = WHITE
        self.zones: dict[int, tuple[str, object]] = {}
        self.clicks = 0
        self.step_notes: list[str] = []

    # --- bookkeeping -------------------------------------------------------------------------
    def register(self, mob, zone):
        self.zones[id(mob)] = (zone, mob)

    def unregister(self, mob):
        self.zones.pop(id(mob), None)

    def head(self):
        import importlib
        order = importlib.import_module(ORDER_MODULE)
        DECK, NAMES = order.DECK, order.NAMES
        name = type(self).__name__
        return f"Slide {DECK.index(name) + 1}/{len(DECK)}: {NAMES.get(name, name)}"

    def title(self, text):
        t = Piece(text, size=24, font=r"\AptosD")
        t.place(40, 40)
        self.register(t, "title")
        return t

    def mc(self, title, page, stem_rect, opts_rect, k=1.3, gap=8):
        """jm1517 MC layout: question across the top, options in a column underneath at the left."""
        t = self.title(title)
        stem = Crop(self, page, stem_rect, 40, 54, k)
        opts = Crop(self, page, opts_rect, 40 + (opts_rect[0] - stem_rect[0]) * k, stem.bottom + gap, k)
        self.add(t, stem.img, opts.img)
        return stem, opts

    def answer(self, board, opts, rect, letter, **kw):
        self.click(f"Match the option: the answer is {letter}.")
        self.hl(opts, opts.wash(rect=rect, color="green"))
        self.show(board.line(text=r"$\therefore$ The answer is %s." % letter, **kw))

    def click(self, note):
        self.audit()
        self.wait(0.15)
        self.clicks += 1
        self.next_slide(notes=f"{self.head()}\nClick {self.clicks}: {note}")
        self.note, self.rows_in_click = note, 0

    def done(self, note="Answer complete."):
        self.audit()
        self.wait(0.15)
        self.clicks += 1
        self.next_slide(notes=f"{self.head()}\nClick {self.clicks}: {note}")
        self.wait(0.3)

    # --- animation helpers -------------------------------------------------------------------
    def show(self, *mobs, rt=0.8):
        """PowerPoint-style wipe: glyphs fade in left to right. Each working row gets a click of its own."""
        if sum(isinstance(m, Row) for m in mobs) > 1:
            for m in mobs:
                self.show(m, rt=rt)
            return
        if any(isinstance(m, Row) for m in mobs):
            if getattr(self, "rows_in_click", 0) >= 1:
                self.audit()
                self.wait(0.15)
                self.clicks += 1
                self.next_slide(notes=f"{self.head()}\nClick {self.clicks}: {getattr(self, 'note', '')} (next line)")
            self.rows_in_click = getattr(self, "rows_in_click", 0) + 1
        anims = []
        for m in mobs:
            if isinstance(m, ImageMobject):
                anims.append(FadeIn(m))
                continue
            leaves = sorted(_leaves(m), key=lambda l: l.get_left()[0])
            if not leaves:
                continue
            anims.append(LaggedStart(*[FadeIn(l) for l in leaves], lag_ratio=min(0.08, 2.0 / max(len(leaves), 1)),
                                     run_time=rt))
        if anims:
            self.play(*anims)

    def hl(self, crop_or_none, *washes, under=(), rt=0.5):
        """Washes go under the question (or under the visual items in `under`) so ink stays crisp."""
        targets = [w.get_fill_opacity() for w in washes]
        for w in washes:
            w.set_fill(opacity=0)
            self.add(w)
        if crop_or_none is not None:
            self.bring_to_front(crop_or_none.img)
        keep = {id(x) for m in under for x in m.get_family()}
        lift = [t for t in self.mobjects if id(t) in keep or any(id(x) in keep for x in t.get_family())]
        if lift:
            self.bring_to_front(*lift)
        self.play(*[w.animate.set_fill(opacity=o) for w, o in zip(washes, targets)], run_time=rt)

    def link(self, src, dst, rt=0.9):
        """Copy a quantity from where it was found to where it is used (e.g. total -> denominator)."""
        self.play(Indicate(src, color=None, scale_factor=1.15), run_time=0.5)
        self.play(TransformFromCopy(src, dst), run_time=rt)

    def clear_board(self, board, rt=0.5):
        rows = board.clear()
        live = [r for r in rows if r in self.mobjects or any(l in self.mobjects for l in _leaves(r))]
        if live:
            self.play(*[FadeOut(r) for r in rows], run_time=rt)

    # --- audit -------------------------------------------------------------------------------
    def audit(self):
        fam = {id(x) for m in self.mobjects for x in m.get_family()}

        def shown(leaf):
            return id(leaf) in fam and (leaf.get_fill_opacity() > 0.05 or leaf.get_stroke_opacity() > 0.05)

        items = []
        for zone, m in self.zones.values():
            if isinstance(m, ImageMobject):
                if id(m) in fam:
                    items.append((zone, m, m))
                continue
            if isinstance(m, Row):
                for p in m.pieces:
                    on = [l for l in p.submobjects if shown(l)]
                    if on:
                        items.append((zone, VGroup(*on), m))
                continue
            on = [l for l in _leaves(m) if shown(l)]
            if on:
                items.append((zone, VGroup(*on), m))
        errors = []
        for zone, m, owner in items:
            x0, y0, x1, y1 = box(m)
            if x0 < 6 or y0 < 6 or x1 > 954 or y1 > 534:
                errors.append(f"{zone} out of page ({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f})")
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                za, a, oa = items[i]
                zb, b, ob = items[j]
                if oa is ob:
                    continue
                if za == zb == "visual" or {za, zb} == {"overlay", "question"}:
                    continue
                A, B = box(a), box(b)
                ix = min(A[2], B[2]) - max(A[0], B[0])
                iy = min(A[3], B[3]) - max(A[1], B[1])
                if ix > 1.0 and iy > 1.0:
                    errors.append(f"{za} {tuple(round(v) for v in A)} overlaps {zb} {tuple(round(v) for v in B)}")
        if errors:
            msg = f"{type(self).__name__} click {self.clicks}: " + "; ".join(errors)
            with open(AUDIT_LOG, "a", encoding="utf-8") as fh:
                fh.write(msg + "\n")
            if STRICT:
                raise LayoutError(msg)
