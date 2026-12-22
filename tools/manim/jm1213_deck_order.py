"""Slide order and titles for the JM12 + JM13 intensive class deck (no scene imports).

Each group lists MC questions first, then long questions, each in ascending order. The first question
of a group is its T (teach) question; a practice page listing the remaining A (apply) questions follows it.
"""

GROUPS = {
    1: ["Q6", "Q7", "Q10", "Q11", "Q12", "S5"],
    2: ["Q14", "Q15", "Q16", "S14", "S25", "S26"],
    3: ["Q17", "Q18", "Q19", "S16", "S23", "S24"],
    4: ["Q22", "Q21", "Q24", "Q25", "S49", "S53"],
    5: ["Q29", "Q26", "Q27", "Q28", "Q30", "Q31"],
    6: ["Q33", "Q34", "Q35", "Q37", "Q38", "S38"],
    7: ["S54", "S55", "S56", "S57", "X1", "X2"],
}


def qname(q: str) -> str:
    """X = extra question from the refined set, not in the students' booklet."""
    return {"Q": "MC Question ", "S": "Long Question ", "X": "Extra Question "}[q[0]] + q[1:]


def _group(g):
    t, *a = GROUPS[g]
    return [f"G{g}Title", t, f"G{g}Practice", *a]


DECK = [
    "Title",
    "KATitle", "KA1", "KA2", "KA3", "KA4", "KA5",
    *_group(1), *_group(2), *_group(3),
    "KBTitle", "KB1", "KB2", "KB3", "KB4",
    *_group(4), *_group(5), *_group(6), *_group(7),
    "Summary",
]

GROUP_NAMES = {
    1: "Grouping terms",
    2: "Finding unknown constants",
    3: "Proving and determining identities",
    4: "Algebraic fractions",
    5: "Substitution",
    6: "Change of subject",
    7: "Formulae and change in value",
}

NAMES = {
    "Title": "Title",
    "Summary": "Summary",
    "KATitle": "Key concepts · Factorization and identities",
    "KA1": "Concept · Steps of factorization",
    "KA2": "Concept · Grouping terms",
    "KA3": "Concept · Identities for factorization",
    "KA4": "Concept · Comparing like terms",
    "KA5": "Concept · Prove vs determine",
    "KBTitle": "Key concepts · Algebraic fractions and formulae",
    "KB1": "Concept · Multiplying and dividing fractions",
    "KB2": "Concept · Adding and subtracting fractions",
    "KB3": "Concept · Change of subject",
    "KB4": "Concept · Substitution and change in value",
}
for _g, _qs in GROUPS.items():
    NAMES[f"G{_g}Title"] = f"Group {_g} · {GROUP_NAMES[_g]}"
    NAMES[f"G{_g}Practice"] = f"Group {_g} · Practice questions"
    for _i, _q in enumerate(_qs):
        NAMES[_q] = ("T · " if _i == 0 else "A · ") + qname(_q)
