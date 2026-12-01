"""Slide order and titles for the JM3031 intensive class deck (no scene imports).

Each group lists MC questions first, then short questions, each in ascending order. The first question
of a group is its T (teach) question; a practice page listing the remaining A (apply) questions follows it.
"""

GROUPS = {
    1: ["Q5", "Q9", "Q10"],
    2: ["Q11", "Q12", "S10"],
    3: ["Q15", "S6", "S7"],
    4: ["Q20", "Q21", "S16"],
    5: ["Q31", "Q32", "Q36", "Q38"],
    6: ["Q42", "S26", "S27", "S29"],
    7: ["Q44", "S19", "S23", "S25"],
}


def qname(q: str) -> str:
    return ("MC Question " if q[0] == "Q" else "Short Question ") + q[1:]


def _group(g):
    t, *a = GROUPS[g]
    return [f"G{g}Title", t, f"G{g}Practice", *a]


DECK = [
    "Title",
    "KPTitle", "KP1", "KP2", "KP3", "KP4",
    *_group(1), *_group(2), *_group(3), *_group(4),
    "KSTitle", "KS1", "KS2", "KS3", "KS4", "KS5", "KS6",
    *_group(5), *_group(6), *_group(7),
    "Summary",
]

GROUP_NAMES = {
    1: "Basic probability",
    2: "Tabulation",
    3: "Tree diagrams",
    4: "Expected value",
    5: "Unknowns",
    6: "Choosing an average",
    7: "Frequency distributions",
}

NAMES = {
    "Title": "Title",
    "Summary": "Summary",
    "KPTitle": "Key concepts · Probabilities",
    "KP1": "Concept · Probability of an event",
    "KP2": "Concept · Tree diagrams",
    "KP3": "Concept · Experimental probability",
    "KP4": "Concept · Expected value",
    "KSTitle": "Key concepts · Central tendency",
    "KS1": "Concept · Mean",
    "KS2": "Concept · Median",
    "KS3": "Concept · Median from a CF polygon",
    "KS4": "Concept · Mode",
    "KS5": "Concept · Weighted mean",
    "KS6": "Concept · Adding / multiplying a constant",
}
for _g, _qs in GROUPS.items():
    NAMES[f"G{_g}Title"] = f"Group {_g} · {GROUP_NAMES[_g]}"
    NAMES[f"G{_g}Practice"] = f"Group {_g} · Practice questions"
    for _i, _q in enumerate(_qs):
        NAMES[_q] = ("T · " if _i == 0 else "A · ") + qname(_q)
