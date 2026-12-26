"""Build 'intensive JM12 JM13 TLA (new grouping).xlsx' for the seven-group class deck.

Same layout as the JM30 + JM31 TLA workbook: Sheet1 gives every question a learning point group,
T1/L1 for the demo question and A1 for the practice questions; a second sheet describes the groups.
"""
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "manim"))
from jm1213_deck_order import DECK, GROUPS as PICKS  # noqa: E402

OUT = Path.home() / "Downloads" / "intensive JM12 JM13 TLA (new grouping).xlsx"
GREEN = PatternFill("solid", fgColor="FFE2EFDA")
YELLOW = PatternFill("solid", fgColor="FFFFF2CC")
BLUE = PatternFill("solid", fgColor="FFD9E1F2")
WRAP = Alignment(wrap_text=True, vertical="top")


def span(*parts):
    return [n for a, b in parts for n in range(a, b + 1)]


# group: (name, what it covers, MC, LQ, estimated minutes for the demo, why the demo was picked)
G = {
    1: ("Factorization: grouping terms and identities",
        "Common factor → group terms (2+2, 3+1, 3+2, 3+3) → identities; use part (a) in part (b)",
        span((5, 13)), span((1, 11)), 4, "Six terms in three pairs, so the class sees why each group must give the same bracket"),
    2: ("Finding unknown constants in an identity",
        "≡ is true for every x; compare like terms, or put in a value of x that makes a bracket 0",
        span((14, 16)), span((12, 15), (25, 34)), 4, "Two unknowns found by comparing the x terms and the constants"),
    3: ("Proving and determining identities",
        "Work out L.H.S. and R.H.S. separately; prove vs determine; fraction type",
        span((17, 19)), span((16, 24)), 4, "Three statements show an identity, a false statement and an equation side by side"),
    4: ("Algebraic fractions",
        "Factorize then cancel; L.C.M. for + and −; mixed operations: × and ÷ before + and −",
        span((20, 25)), span((39, 53)), 4, "Needs a common factor, grouping and cancelling in one question"),
    5: ("Substitution",
        "Put each value in brackets, then solve; word problems",
        span((26, 31)), [], 3, "The unknown is in the denominator"),
    6: ("Change of subject",
        "Clear fractions → expand → collect the subject → factorize → divide",
        span((32, 40)), span((35, 38)), 4, "The new subject appears on both sides"),
    7: ("Formulae in context and change in value",
        "(a) change the subject, (b) substitute; change = new value − original value",
        [], span((54, 57)), 5, "Change of subject and substitution in one word problem with units"),
}


def key(kind, n):
    return ("Q" if kind == "MC" else "S") + str(n)


def main():
    group = {key(k, n): g for g, v in G.items() for k, ns in (("MC", v[2]), ("LQ", v[3])) for n in ns}
    assert len(group) == sum(len(v[2]) + len(v[3]) for v in G.values())
    assert set(group) == {key("MC", n) for n in range(5, 41)} | {key("LQ", n) for n in range(1, 58)}
    for g, qs in PICKS.items():
        assert all(group.get(q) == g for q in qs if q[0] != "X"), (g, qs)
        group.update({q: g for q in qs if q[0] == "X"})

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    for col, w in zip("ABCDE", (16, 10, 48, 13, 12)):
        ws.column_dimensions[col].width = w

    def header(sheet, r, vals):
        for i, v in enumerate(vals, 1):
            c = sheet.cell(row=r, column=i, value=v)
            c.font, c.fill, c.alignment = Font(bold=True), BLUE, WRAP

    r = 1
    for kind, title, total in (("MC", "MC Question", 40), ("LQ", "Long Question", 57)):
        header(ws, r, [title, "TLA", "Learning point group", "time (mins)", "Slide no."])
        for n in range(1, total + 1):
            r += 1
            q = key(kind, n)
            g = group.get(q)
            picked = q in DECK
            demo = picked and PICKS[g][0] == q
            vals = [n, (f"T{g}/L{g}" if demo else f"A{g}") if picked else None,
                    f"G{g} {G[g][0]}" if g else "Expansion (revision)",
                    G[g][4] if demo else None, DECK.index(q) + 1 if picked else None]
            for i, v in enumerate(vals, 1):
                c = ws.cell(row=r, column=i, value=v)
                if picked:
                    c.fill = GREEN if demo else YELLOW
        r += 2
    header(ws, r, ["Extra Question", "TLA", "Learning point group", "time (mins)", "Slide no."])
    for q in [q for q in DECK if q[0] == "X"]:
        r += 1
        g = group[q]
        for i, v in enumerate([int(q[1:]), f"A{g}", f"G{g} {G[g][0]}", None, DECK.index(q) + 1], 1):
            ws.cell(row=r, column=i, value=v).fill = YELLOW
    r += 2
    for text in ("T/L = demo question worked by the teacher (green). A = practice question: students try it, then the "
                 "slides show every step (yellow). Blank = not on the slides.",
                 "Times are estimates for the demo questions only."):
        ws.cell(row=r, column=1, value=text)
        r += 1

    ws2 = wb.create_sheet("Learning point groups")
    for col, w in zip("ABCDEFGHI", (8, 32, 48, 22, 26, 8, 14, 24, 44)):
        ws2.column_dimensions[col].width = w
    header(ws2, 1, ["Group", "Learning point group", "What it covers", "MC questions", "Long questions", "Count",
                    "Demo (T/L)", "Practice (A)", "Why the demo was picked"])

    def label(q):
        return {"Q": "MC ", "S": "Long Q ", "X": "Extra Q "}[q[0]] + q[1:]

    for i, (g, (name, covers, mc, lq, _, why)) in enumerate(G.items(), 2):
        vals = [f"G{g}", name, covers, ", ".join(map(str, mc)), ", ".join(map(str, lq)), len(mc) + len(lq),
                label(PICKS[g][0]), ", ".join(map(label, PICKS[g][1:])), why]
        for j, v in enumerate(vals, 1):
            ws2.cell(row=i, column=j, value=v).alignment = WRAP
    notes = ["Not used, because the S2 JM12 / JM13 notes do not cover them: MC 7 and Long 7(b), (c) need the cross method; "
             "Long 49 to 53 are stacked fractions.",
             "Answer key: MC 29 is printed as A, but its working gives u = −1, which is B. The slides use B.",
             "Answer key: the working printed for MC 15 belongs to another question. The slides use m = 5, which is D.",
             "Extra Q 1 and 2 are Long 58 and 59 of the refined set. They are not in the students' booklet, so the full "
             "question is shown on the slide."]
    for i, t in enumerate(notes, len(G) + 3):
        ws2.cell(row=i, column=1, value=t)
    wb.save(OUT)
    print("saved", OUT, "| demo/practice rows:", sum(q in DECK for q in group))


if __name__ == "__main__":
    main()
