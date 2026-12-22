"""Render JM3031 deck scenes and save the last frame of every click for review.

    python -X utf8 tools/jm3031_preview.py jm3031_deck_g1.py Q5 [Q9 ...]

Frames go to books/jm3031/reference/class/preview/<Scene>/cNN.png (gitignored).
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]


def main():
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    script, scenes = args[0], args[1:]
    WORK = ROOT / "books" / script.split("_")[0] / "reference" / "class" / "preview"
    WORK.mkdir(parents=True, exist_ok=True)
    tex = WORK / f"tex_{Path(script).stem}"
    tex.mkdir(exist_ok=True)
    (WORK / f"pmedia_{Path(script).stem}" / "Tex").mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONIOENCODING="utf-8", MANIM_TEX_TEMPLATE_CACHE=str(tex),
               PYTHONPATH=os.pathsep.join([str(ROOT / "tools" / "pycairo128"), str(ROOT / "tools" / "manim")]),
               JM3031_STRICT_AUDIT=os.environ.get("JM3031_STRICT_AUDIT", "1"))
    cmd = [sys.executable, "-X", "utf8", "-m", "manim", "render", "-r", "1920,1080", "--fps", "30", "--disable_caching",
           "--media_dir", f"pmedia_{Path(script).stem}", "--progress_bar", "none", "-v", "WARNING", str(ROOT / "tools" / "manim" / script), *scenes]
    if dry:
        cmd.insert(cmd.index("render") + 1, "-s")
        env["JM3031_FAST"] = "1"
    code = subprocess.run(cmd, cwd=WORK, env=env).returncode
    if code or dry:
        sys.exit(code)
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    for scene in scenes:
        meta = json.loads((WORK / "slides" / f"{scene}.json").read_text(encoding="utf-8"))
        out = WORK / scene
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir()
        for i, s in enumerate(meta["slides"]):
            src = WORK / "slides" / s["file"] if not Path(s["file"]).is_absolute() else Path(s["file"])
            if not src.exists():
                src = WORK / s["file"]
            subprocess.run([ff, "-v", "error", "-y", "-sseof", "-0.05", "-i", str(src), "-frames:v", "1",
                            str(out / f"c{i:02d}.png")], check=True)
        print(scene, len(meta["slides"]), "clicks ->", out)


if __name__ == "__main__":
    main()
