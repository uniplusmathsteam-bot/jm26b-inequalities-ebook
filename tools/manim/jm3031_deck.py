"""JM3031 intensive class deck — key concepts plus seven learning-point groups, click-by-click manim-slides.

    python -X utf8 tools/build_jm3031_deck.py [scene ...]
"""

from jm3031_deck_order import DECK, NAMES
from jm3031_deck_base import Summary, Title

Title.__module__ = Summary.__module__ = __name__
import jm3031_deck_c1 as c1
import jm3031_deck_c2 as c2
import jm3031_deck_g1 as g1
import jm3031_deck_g2 as g2
import jm3031_deck_g3 as g3
import jm3031_deck_g4 as g4
import jm3031_deck_g5 as g5
import jm3031_deck_g6 as g6
import jm3031_deck_g7 as g7

MODULES = {
    "jm3031_deck_c1.py": c1,
    "jm3031_deck_c2.py": c2,
    "jm3031_deck_g1.py": g1,
    "jm3031_deck_g2.py": g2,
    "jm3031_deck_g3.py": g3,
    "jm3031_deck_g4.py": g4,
    "jm3031_deck_g5.py": g5,
    "jm3031_deck_g6.py": g6,
    "jm3031_deck_g7.py": g7,
}
for mod in MODULES.values():
    for q in mod.GROUP:
        if q.endswith("Title"):
            continue
        globals()[q] = getattr(mod, q)

SCENE_SCRIPT = {"Title": "jm3031_deck.py", "Summary": "jm3031_deck.py"}
for path, mod in MODULES.items():
    for q in mod.GROUP:
        SCENE_SCRIPT[q] = path

SCRIPTS = ["jm3031_deck.py", *MODULES]

SCENES = DECK
