"""JM12 + JM13 intensive class deck — key concepts plus seven learning-point groups, click-by-click manim-slides.

    python -X utf8 tools/build_jm3031_deck.py --deck jm1213 [scene ...]
"""

import os

os.environ["TEACH_DECK"] = "jm1213"

from jm1213_deck_order import DECK, NAMES  # noqa: E402,F401
from jm1213_deck_base import Summary, Title  # noqa: E402

Title.__module__ = Summary.__module__ = __name__
import jm1213_deck_c1 as c1  # noqa: E402
import jm1213_deck_c2 as c2  # noqa: E402
import jm1213_deck_g1 as g1  # noqa: E402
import jm1213_deck_g2 as g2  # noqa: E402
import jm1213_deck_g3 as g3  # noqa: E402
import jm1213_deck_g4 as g4  # noqa: E402
import jm1213_deck_g5 as g5  # noqa: E402
import jm1213_deck_g6 as g6  # noqa: E402
import jm1213_deck_g7 as g7  # noqa: E402

MODULES = {f"jm1213_deck_{m.__name__.split('_')[-1]}.py": m for m in (c1, c2, g1, g2, g3, g4, g5, g6, g7)}
for mod in MODULES.values():
    for q in mod.GROUP:
        if q.endswith("Title"):
            continue
        globals()[q] = getattr(mod, q)

SCENE_SCRIPT = {"Title": "jm1213_deck.py", "Summary": "jm1213_deck.py"}
for path, mod in MODULES.items():
    for q in mod.GROUP:
        SCENE_SCRIPT[q] = path

SCRIPTS = ["jm1213_deck.py", *MODULES]

SCENES = DECK
