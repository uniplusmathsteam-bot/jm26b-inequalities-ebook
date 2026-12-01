"""Key concepts, page 2 of the notes (Measures of Central Tendencies): one slide per numbered box."""

from manim import LEFT, Create, Dot, FadeIn, LaggedStart, Line, VGroup

from jm3031_teach import (
    BLUE, GOLD, GREEN, GREY, INK, ORANGE, PINK, PT, PURPLE, RED, Board, Crop, Grid, TeachSlide, at, box, cards, label,
    wash_box,
)
from jm3031_deck_base import make_concept_title
from jm3031_deck_g4 import value_table

KSTitle = make_concept_title("KSTitle", "Central Tendency", "Page 2 of the notes", __name__)
GROUP = "KSTitle KS1 KS2 KS3 KS4 KS5 KS6".split()


def card_box(card, inset=1.5):
    x0, y0, x1, y1 = box(card[0])
    return x0 + inset, y0 + inset, x1 - inset, y1 - inset


def card_row(values, x, y, cap, w=44, gap=8, size=18):
    row = cards(values, x, y, w=w, h=36, gap=gap, size=size)
    c = label(cap, size=14, color=GREY)
    c.move_to(at(x, y - 14), aligned_edge=LEFT)
    return c, row


class KS1(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 1: Mean")
        note = Crop(self, 2, (8, 118, 319, 322), 40, 54, 0.95, hide=[(7, 317, 33, 333)])
        ex = Crop(self, 2, (326, 108, 582, 240), 352, 54, 1.15)
        self.add(title, note.img, ex.img)
        B = Board(self, x=60, y=note.bottom + 18, eq_x=130, right=920, size=18)

        T = Grid(664, 60, [106, 56, 92], [30, 26, 26, 26, 26, 28])
        head = [T.put(0, 0, label(r"Class mark $x$", 12, color=GREY)), T.put(0, 1, label(r"$f$", 14, color=BLUE)),
                T.put(0, 2, label(r"$x \times f$", 14, color=RED))]
        xs = ["34.5", "44.5", "54.5", "64.5"]
        fs = ["3", "10", "6", "1"]
        xf = ["103.5", "445", "327", "64.5"]
        colx = [T.put(i + 1, 0, label(v, 14, color=PINK)) for i, v in enumerate(xs)]
        colf = [T.put(i + 1, 1, label(v, 14, color=BLUE)) for i, v in enumerate(fs)]
        colxf = [T.put(i + 1, 2, label(v, 14, color=RED)) for i, v in enumerate(xf)]
        tot = [T.put(5, 0, label(r"Total", 13, color=GREY)), T.put(5, 1, label(r"20", 14, color=BLUE)),
               T.put(5, 2, label(r"940", 14, color=RED))]
        table = VGroup(T, *head, *colx, *colf, *colxf, *tot)
        self.register(table, "visual")

        self.click("Mean = sum of data ÷ number of data.")
        self.hl(note, note.wash(rect=(20, 133, 152, 168), color="yellow"))

        self.click("With frequencies: multiply each datum by its frequency, then divide by the total frequency.")
        self.hl(note, note.wash(rect=(20, 169, 262, 241), color="blue"))

        self.click("Grouped data: use the class marks as the data.")
        self.hl(note, note.wash(rect=(20, 241, 316, 313), color="pink"))

        self.click("Example 1: read the class marks and the frequencies.")
        self.hl(ex, ex.wash(rect=(383, 153, 429, 218), color="pink"), ex.wash(rect=(431, 153, 480, 218), color="blue"),
                ex.wash("mean weight", "yellow"))
        self.play(Create(T.lines), run_time=0.5)
        self.show(VGroup(*head), rt=0.5)
        self.show(VGroup(*colx), VGroup(*colf), rt=0.8)

        self.click("Multiply each class mark by its frequency.")
        self.play(LaggedStart(*[FadeIn(c) for c in colxf], lag_ratio=0.25), run_time=0.9)

        self.click("Add up: total frequency 20, sum of x × f = 940.")
        self.show(VGroup(*tot), rt=0.6)

        self.click("Mean = sum of (class mark × frequency) ÷ total frequency.")
        c = {1: RED, 2: BLUE}
        r1 = B.line(lhs=r"Mean",
                    rhs=r"$= \dfrac{[[1|34.5 \times 3 + 44.5 \times 10 + 54.5 \times 6 + 64.5 \times 1]]}{[[2|3 + 10 + 6 + 1]]}$",
                    colors=c)
        self.show(r1.untagged(1, 2))
        self.link(VGroup(*colxf), r1.tag(1))
        self.link(VGroup(*colf), r1.tag(2))

        self.click("Simplify.")
        self.show(B.line(rhs=r"$= \dfrac{940}{20}$"))
        self.show(B.line(rhs=r"$= \U{47 \text{ kg}}$"))
        self.done("Mean complete.")


class KS2(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 2: Median")
        note = Crop(self, 2, (6, 348, 327, 480), 40, 54, 1.1)
        self.add(title, note.img)
        B = Board(self, x=60, y=note.bottom + 16, eq_x=170, right=920, size=18)

        cap1, odd = card_row(["3", "5", "6", "8", "9"], 560, 92, r"$n = 5$ (odd)")
        cap2, even = card_row(["3", "5", "6", "8", "9", "10"], 560, 172, r"$n = 6$ (even)")
        pos1 = VGroup(*[label(r"%d" % (i + 1), 10, color=GREY).move_to(at(560 + 22 + 52 * i, 136)) for i in range(5)])
        pos2 = VGroup(*[label(r"%d" % (i + 1), 10, color=GREY).move_to(at(560 + 22 + 52 * i, 216)) for i in range(6)])
        v1 = VGroup(cap1, odd, pos1)
        v2 = VGroup(cap2, even, pos2)
        self.register(v1, "visual")
        self.register(v2, "visual")

        self.click("First arrange the data in ascending (or descending) order.")
        self.hl(note, note.wash("arranged in ascending or descending order", "yellow"))

        self.click("n odd: the median is the middle datum.")
        self.hl(note, note.wash(rect=(20, 398, 250, 433), color="blue"))
        self.show(cap1, rt=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in odd], lag_ratio=0.15), FadeIn(pos1), run_time=0.8)
        self.show(B.line(text=r"e.g. 1: 3, 5, 6, 8, 9  ($n = 5$, odd)"))

        self.click("The middle position is (n + 1)/2.")
        self.hl(note, note.wash(rect=(284, 412, 325, 448), color="pink"))
        self.show(B.line(lhs=r"Position", rhs=r"$= \dfrac{5 + 1}{2} = 3$", reason=r"(the 3rd datum)"))
        self.hl(None, wash_box(*card_box(odd[2]), "pink", 0.6), under=[v1])

        self.click("Read the 3rd datum.")
        self.show(B.line(lhs=r"Median", rhs=r"$= \U{6}$"))

        self.click("n even: the median is the mean of the middle two data.")
        self.hl(note, note.wash(rect=(20, 433, 250, 468), color="green"))
        self.show(cap2, rt=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in even], lag_ratio=0.15), FadeIn(pos2), run_time=0.8)
        self.show(B.line(text=r"e.g. 2: 3, 5, 6, 8, 9, 10  ($n = 6$, even)"))

        self.click("(n + 1)/2 = 3.5: the middle two are the 3rd and 4th data.")
        self.show(B.line(lhs=r"Position", rhs=r"$= \dfrac{6 + 1}{2} = 3.5$", reason=r"(the 3rd and 4th data)"))
        self.hl(None, wash_box(*card_box(even[2]), "green", 0.6), wash_box(*card_box(even[3]), "green", 0.6), under=[v2])

        self.click("Take the mean of the 3rd and 4th data.")
        self.show(B.line(lhs=r"Median", rhs=r"$= \dfrac{6 + 8}{2}$"))
        self.show(B.line(rhs=r"$= \U{7}$"))
        self.done("Median complete.")


class KS3(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 2: Median from a Cumulative Frequency Polygon")
        note = Crop(self, 2, (6, 480, 326, 578), 40, 54, 1.1)
        ex = Crop(self, 2, (337, 336, 580, 500), 575, 54, 1.5)
        self.add(title, note.img, ex.img)
        B = Board(self, x=60, y=note.bottom + 18, eq_x=150, right=555, size=18)

        def pdf(px, py):
            return at(*ex.to_slide(px, py))

        y10, xm, yax, xax = 414.3, 424.7, 458.4, 366.0
        across = Line(pdf(xax, y10), pdf(xm, y10), color=GREEN, stroke_width=4)
        down = Line(pdf(xm, y10), pdf(xm, yax - 0.6), color=RED, stroke_width=4)
        meet = Dot(pdf(xm, y10), radius=4 * PT, color=RED)
        foot = Dot(pdf(xm, yax), radius=4 * PT, color=RED)
        for m in (across, down, meet, foot):
            self.register(m, "overlay")

        self.click("Step 1: find the total frequency n from the top of the polygon.")
        self.hl(note, note.wash("Find the total frequency", "blue"))
        self.hl(ex, ex.wash(rect=(350, 366, 363, 376), color="blue"), ex.wash("Find the median", "yellow"))
        self.show(B.line(text=r"From the graph, total frequency $n = 20$."))

        self.click("Step 2: work out n/2.")
        self.hl(note, note.wash(rect=(20, 520, 310, 572), color="green"))
        self.show(B.line(lhs=r"$\dfrac{n}{2}$", rhs=r"$= \dfrac{20}{2} = 10$"))
        self.show(B.line(lhs=r"Median", rhs=r"$=$ the 10th datum"))

        self.click("Read across from cumulative frequency 10 to the polygon.")
        self.hl(ex, ex.wash(rect=(350, 409, 363, 419), color="green"))
        self.play(Create(across), run_time=0.8)
        self.play(FadeIn(meet, scale=0.5), run_time=0.3)

        self.click("Then read down to the horizontal axis.")
        self.play(Create(down), run_time=0.7)
        self.play(FadeIn(foot, scale=0.5), run_time=0.3)
        self.show(B.line(rhs=r"$= \U{142.5 \text{ cm}}$"))
        self.done("Median from a cumulative frequency polygon complete.")


class KS4(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 3: Mode")
        note = Crop(self, 2, (11, 614, 272, 685), 40, 54, 1.3)
        self.add(title, note.img)
        B = Board(self, x=60, y=note.bottom + 16, eq_x=170, right=540, size=18)

        capA, A = card_row(["2", "3", "3", "5", "7", "7", "7", "9"], 566, 86, r"Set A", w=38, gap=6)
        capB, Bs = card_row(["2", "2", "5", "5", "8"], 566, 176, r"Set B", w=38, gap=6)
        capC, C = card_row(["1", "4", "6", "9"], 566, 266, r"Set C", w=38, gap=6)
        vA, vB, vC = VGroup(capA, A), VGroup(capB, Bs), VGroup(capC, C)
        for v in (vA, vB, vC):
            self.register(v, "visual")

        def reveal(cap, row):
            self.show(cap, rt=0.3)
            self.play(LaggedStart(*[FadeIn(c) for c in row], lag_ratio=0.12), run_time=0.8)

        self.click("Mode = the datum with the highest frequency.")
        self.hl(note, note.wash("highest frequency", "yellow"))
        reveal(capA, A)
        self.show(B.line(text=r"Set A: 2, 3, 3, 5, 7, 7, 7, 9"))

        self.click("7 appears 3 times, more than any other datum.")
        self.hl(None, *[wash_box(*card_box(A[i]), "green", 0.6) for i in (4, 5, 6)], under=[vA])
        self.show(B.line(text=r"7 appears 3 times (the most)."))
        self.show(B.line(lhs=r"$\therefore$ Mode", rhs=r"$= \U{7}$"))

        self.click("There can be more than one mode.")
        self.hl(note, note.wash("more than one mode", "pink"))
        reveal(capB, Bs)
        self.hl(None, *[wash_box(*card_box(Bs[i]), "pink", 0.6) for i in (0, 1, 2, 3)], under=[vB])
        self.show(B.line(text=r"Set B: 2, 2, 5, 5, 8"))
        self.show(B.line(text=r"2 and 5 both appear twice."))
        self.show(B.line(lhs=r"$\therefore$ Modes", rhs=r"$= \U{2 \text{ and } 5}$"))

        self.click("There can also be no mode.")
        self.hl(note, note.wash("no mode", "blue"))
        reveal(capC, C)
        self.show(B.line(text=r"Set C: 1, 4, 6, 9"))
        self.show(B.line(text=r"Each datum appears once only."))
        self.show(B.line(text=r"$\therefore$ There is \U{no mode}."))
        self.done("Mode complete.")


class KS5(TeachSlide):
    def construct(self):
        title = self.title("Key Concept 4: Weighted Mean")
        note = Crop(self, 2, (5, 726, 360, 776), 40, 54, 1.3)
        self.add(title, note.img)
        B = Board(self, x=60, y=note.bottom + 16, eq_x=236, right=545, size=18)

        T, cells = value_table(560, 150, r"Item", ["Test", "Project", "Exam"],
                               [(r"Mark", ["80", "90", "70"]), (r"Weight", ["1", "1", "2"]),
                                (r"Mark $\times$ weight", ["80", "90", "140"])],
                               hw=128, cw=80, rh=(30, 30, 30, 30))
        for c in cells[2][1:]:
            c.set_color(BLUE)
        for c in cells[3][1:]:
            c.set_color(RED)
        table = VGroup(T, *[c for row in cells for c in row])
        self.register(table, "visual")

        self.click("Weighted mean: multiply each datum by its weight, add, then divide by the sum of weights.")
        self.hl(note, note.wash("multipled by corresponding weight", "pink"), note.wash("Sum of weights", "blue"))

        self.click("Example: an exam counts twice as much as a test or a project.")
        self.show(B.line(text=r"e.g. Test 80, Project 90, Exam 70"))
        self.show(B.line(text=r"with weights $1 : 1 : 2$."))
        self.play(Create(T.lines), run_time=0.5)
        self.show(VGroup(*cells[0]), VGroup(*cells[1]), VGroup(*cells[2]), rt=0.8)

        self.click("Multiply each mark by its weight.")
        self.show(VGroup(*cells[3]), rt=0.8)

        self.click("Sum of (mark × weight) over sum of weights.")
        c = {1: RED, 2: BLUE}
        r1 = B.line(lhs=r"Weighted mean", rhs=r"$= \dfrac{[[1|80 \times 1 + 90 \times 1 + 70 \times 2]]}{[[2|1 + 1 + 2]]}$", colors=c)
        self.show(r1.untagged(1, 2))
        self.link(VGroup(*cells[3][1:]), r1.tag(1))
        self.link(VGroup(*cells[2][1:]), r1.tag(2))

        self.click("Simplify.")
        self.show(B.line(rhs=r"$= \dfrac{310}{4}$"))
        self.show(B.line(rhs=r"$= \U{77.5}$"))

        self.click("Compare with the ordinary mean.")
        self.show(B.line(text=r"Ordinary mean $= \dfrac{80 + 90 + 70}{3} = 80$"))
        self.show(B.line(text=r"The exam has more weight, so the weighted"))
        self.show(B.line(text=r"mean is pulled towards the exam mark 70."))
        self.done("Weighted mean complete.")


class KS6(TeachSlide):
    def construct(self):
        title = self.title("Key Concepts 5 and 6: Adding / Multiplying a Common Constant")
        add = Crop(self, 2, (366, 590, 577, 683), 40, 54, 1.2, hide=[(359, 682, 385, 698)])
        mul = Crop(self, 2, (362, 712, 584, 804), 306, 54, 1.2)
        self.add(title, add.img, mul.img)
        B = Board(self, x=60, y=max(add.bottom, mul.bottom) + 16, right=590, size=17)

        T = Grid(598, 70, [72, 96, 52, 66, 56], [28, 30, 30, 30])
        head = [T.put(0, j, label(h, 12, color=GREY)) for j, h in enumerate(["", "Data", "Mean", "Median", "Mode"]) if h]
        rows = [(r"Original", "2, 3, 3, 8", "4", "3", "3", INK),
                (r"$+\,5$", "7, 8, 8, 13", "9", "8", "8", GREEN),
                (r"$\times\,2$", "4, 6, 6, 16", "8", "6", "6", PURPLE)]
        cells = []
        for i, (nm, data, mean, med, mode, col) in enumerate(rows):
            cells.append([T.put(i + 1, 0, label(nm, 12, color=GREY)), T.put(i + 1, 1, label(data, 13, color=col)),
                          T.put(i + 1, 2, label(mean, 14, color=col)), T.put(i + 1, 3, label(med, 14, color=col)),
                          T.put(i + 1, 4, label(mode, 14, color=col))])
        table = VGroup(T, *head, *[c for r in cells for c in r])
        self.register(table, "visual")

        self.click("Start with a small set of data.")
        self.play(Create(T.lines), run_time=0.5)
        self.show(VGroup(*head), rt=0.4)
        self.show(B.line(text=r"e.g. Data: 2, 3, 3, 8"))
        self.show(B.line(text=r"Mean $= \dfrac{2 + 3 + 3 + 8}{4} = 4$,  Median $= \dfrac{3 + 3}{2} = 3$,  Mode $= 3$"))
        self.show(VGroup(*cells[0]), rt=0.8)

        self.click("Add 5 to every datum.")
        self.hl(add, add.wash("is added to each datum", "yellow"))
        self.show(B.line(text=r"Add 5 to each datum: 7, 8, 8, 13"))
        self.show(VGroup(*cells[1][:2]), rt=0.5)

        self.click("Mean, median and mode all increase by 5.")
        self.hl(add, add.wash(rect=(376, 615, 566, 670), color="green"))
        self.show(B.line(text=r"New mean $= 4 + 5 = 9$,  new median $= 3 + 5 = 8$"))
        self.show(B.line(text=r"New mode $= 3 + 5 = 8$"))
        self.show(VGroup(*cells[1][2:]), rt=0.6)

        self.click("Multiply every datum by 2.")
        self.hl(mul, mul.wash("multiplyed", "yellow"))
        self.show(B.line(text=r"Multiply each datum by 2: 4, 6, 6, 16"))
        self.show(VGroup(*cells[2][:2]), rt=0.5)

        self.click("Mean, median and mode are all multiplied by 2.")
        self.hl(mul, mul.wash(rect=(369, 737, 578, 791), color="purple"))
        self.show(B.line(text=r"New mean $= 4 \times 2 = 8$,  new median $= 3 \times 2 = 6$"))
        self.show(B.line(text=r"New mode $= 3 \times 2 = 6$"))
        self.show(VGroup(*cells[2][2:]), rt=0.6)
        self.done("Common constant complete.")
