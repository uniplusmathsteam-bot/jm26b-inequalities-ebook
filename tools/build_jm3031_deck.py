"""Build and publish the JM30 JM31 Intensive probability class deck.

    python -X utf8 tools/build_jm3031_deck.py [--workers 4] [-r 1920,1080] [--no-publish] [--deck jm1213] [scene ...]

Renders tools/manim/jm3031_deck.py (manim-slides scenes) in books/jm3031/reference/class/deck,
which is gitignored, converts them with `manim-slides convert` into one offline HTML deck, then
copies index.html and index_assets/ to books/jm3031/class/deck/ and cuts one thumbnail per slide
(the last frame of its last click) into books/jm3031/class/thumbs/. Naming scenes re-renders only
those; the deck is always converted from every scene. Bump CACHE in sw.js after publishing.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import importlib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "manim"))
DECK_ID = sys.argv[sys.argv.index("--deck") + 1] if "--deck" in sys.argv else "jm3031"
os.environ["TEACH_DECK"] = DECK_ID
DECK = importlib.import_module(f"{DECK_ID}_deck_order").DECK
SCENE_SCRIPT = importlib.import_module(f"{DECK_ID}_deck").SCENE_SCRIPT
MAIN_SCRIPT = f"{DECK_ID}_deck.py"
DECK_TITLE = {"jm3031": "JM30 + JM31 Intensive: Probability",
              "jm1213": "JM12 + JM13 Intensive: Identities, Factorization, Algebraic Fractions and Formulae"}[DECK_ID]

BUILD = ROOT / "books" / DECK_ID / "reference" / "class" / "deck"
OUT = ROOT / "books" / DECK_ID / "class"
MANIM = ROOT / "tools" / "manim"
SECTION = re.compile(r'<section[^>]*data-background-video="([^"]+)"[\s\S]*?<aside class="notes"[^>]*>Slide (\d+)/(\d+):')


def run(cmd, log, env=None):
    env = env or dict(os.environ, PYTHONIOENCODING="utf-8")
    with open(log, "w", encoding="utf-8") as fh:
        return subprocess.run(cmd, cwd=BUILD, env=env, stdout=fh, stderr=subprocess.STDOUT).returncode


def merge_media():
    """manim-slides convert expects one tree; parallel renders use media0, media1, …"""
    target = BUILD / "media"
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True, exist_ok=True)
    for mdir in sorted(BUILD.glob("media[0-9]*")):
        for path in mdir.rglob("*"):
            if not path.is_file():
                continue
            rel = path.relative_to(mdir)
            dest = target / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)
    for name in ("slides", "videos"):
        src = BUILD / "media" / name
        dst = BUILD / name
        if src.is_dir():
            shutil.copytree(src, dst, dirs_exist_ok=True)
    # manim-slides convert resolves clips from jm3031_deck.py, not the per-group render modules.
    flat = BUILD / "media" / "videos" / f"{DECK_ID}_deck" / "1080p30"
    flat.mkdir(parents=True, exist_ok=True)
    for mdir in sorted(BUILD.glob("media[0-9]*")):
        for mp4 in mdir.glob("videos/*/1080p30/*.mp4"):
            if "partial_movie" in str(mp4):
                continue
            dest = flat / mp4.name
            shutil.copy2(mp4, dest)


def publish():
    import imageio_ffmpeg

    shutil.rmtree(OUT / "deck", ignore_errors=True)
    (OUT / "deck").mkdir(parents=True)
    shutil.copy2(BUILD / "index.html", OUT / "deck" / "index.html")
    shutil.copytree(BUILD / "index_assets", OUT / "deck" / "index_assets")
    last = {}
    for video, slide, total in SECTION.findall((OUT / "deck" / "index.html").read_text(encoding="utf-8")):
        last[int(slide)] = video
    if sorted(last) != list(range(1, len(DECK) + 1)):
        raise SystemExit(f"deck notes name slides {sorted(last)}, expected 1..{len(DECK)}")
    shutil.rmtree(OUT / "thumbs", ignore_errors=True)
    (OUT / "thumbs").mkdir()
    shutil.rmtree(OUT / "finals", ignore_errors=True)
    (OUT / "finals").mkdir()
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    for slide, video in last.items():
        thumb = OUT / "thumbs" / f"S{slide:02d}.jpg"
        subprocess.run([ffmpeg, "-v", "error", "-y", "-sseof", "-0.1", "-i", str(OUT / "deck" / video),
                        "-frames:v", "1", "-vf", "scale=384:-2", "-q:v", "4", str(thumb)], check=True)
        final = OUT / "finals" / f"{DECK[slide - 1]}.png"
        subprocess.run([ffmpeg, "-v", "error", "-y", "-sseof", "-0.1", "-i", str(OUT / "deck" / video),
                        "-frames:v", "1", str(final)], check=True)
    files = [f for f in (OUT / "deck").rglob("*") if f.is_file()]
    print(f"{len(last)} thumbnails, deck {len(files)} files, {sum(f.stat().st_size for f in files) / 2**20:.1f} MB -> {OUT}")
    write_slides_html()


def write_slides_html():
    """Copy the jm3031 viewer (pen, snap, question menu) and swap in this deck's titles."""
    import json
    from importlib import import_module

    order = import_module(f"{DECK_ID}_deck_order")
    titles = [order.NAMES[s] for s in DECK]
    src = (ROOT / "books" / "jm3031" / "class" / "slides.html").read_text(encoding="utf-8")
    heading = {
        "jm3031": ("JM30 + JM31 intensive · key concepts + 7 groups",
                   "JM30 + JM31 intensive class: Key concepts and seven learning points"),
        "jm1213": ("JM12 + JM13 intensive · key concepts + 7 groups",
                   "JM12 + JM13 intensive class: Identities, factorization, fractions and formulae"),
    }[DECK_ID]
    html = src.replace("JM30 + JM31 intensive · key concepts + 7 groups", heading[0])
    html = html.replace("JM30 + JM31 intensive class: Key concepts and seven learning points", heading[1])
    block = "const TITLES = [\n" + "".join(f"  {json.dumps(t)},\n" for t in titles) + "];"
    html, n = re.subn(r"const TITLES = \[[\s\S]*?\n\];", lambda m: block, html, count=1)
    if n != 1:
        raise SystemExit(f"slides.html TITLES replace failed ({n})")
    parts = []
    if "KATitle" in DECK:
        parts.append(["JM12 Factorization & identities", DECK.index("KATitle")])
    if "KBTitle" in DECK:
        parts.append(["JM13 Fractions & formulae", DECK.index("KBTitle")])
    if "KPTitle" in DECK:
        parts.append(["Probability", DECK.index("KPTitle")])
    if "KSTitle" in DECK:
        parts.append(["Statistics", DECK.index("KSTitle")])
    html, n = re.subn(r"const PARTS = \[.*?\];", lambda m: f"const PARTS = {json.dumps(parts)};", html, count=1)
    if n != 1:
        raise SystemExit(f"slides.html PARTS replace failed ({n})")
    (OUT / "slides.html").write_text(html, encoding="utf-8")
    print("wrote", OUT / "slides.html")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("-r", "--resolution", default="1920,1080")
    ap.add_argument("--no-publish", action="store_true")
    ap.add_argument("--deck", default="jm3031")
    ap.add_argument("scenes", nargs="*")
    args = ap.parse_args()
    BUILD.mkdir(parents=True, exist_ok=True)
    (ROOT / "books" / DECK_ID / "reference" / "class" / "layout-audit.log").unlink(missing_ok=True)
    if not args.scenes:
        shutil.rmtree(BUILD / "slides", ignore_errors=True)
    todo = args.scenes or DECK
    buckets: dict[str, list[str]] = {}
    for scene in todo:
        script = SCENE_SCRIPT.get(scene, MAIN_SCRIPT)
        buckets.setdefault(script, []).append(scene)

    def render(job):
        k, script, scenes = job
        cmd = [
            sys.executable, "-X", "utf8", "-m", "manim", "render", "-r", args.resolution, "--fps", "30",
            "--disable_caching", "--media_dir", f"media{k}", "--progress_bar", "none", "-v", "WARNING",
            str(MANIM / script), *scenes,
        ]
        tex = BUILD / f"texcache{k}"
        tex.mkdir(exist_ok=True)
        manim_path = os.pathsep.join([str(ROOT / "tools" / "pycairo128"), str(MANIM)])
        env = dict(
            os.environ,
            PYTHONIOENCODING="utf-8",
            PYTHONPATH=manim_path + (os.pathsep + os.environ["PYTHONPATH"] if os.environ.get("PYTHONPATH") else ""),
            MANIM_TEX_TEMPLATE_CACHE=str(tex),
            JM3031_STRICT_AUDIT=os.environ.get("JM3031_STRICT_AUDIT", "1"),
            TEACH_DECK=DECK_ID,
        )
        code = run(cmd, BUILD / f"render{k}_{Path(script).stem}.log", env=env)
        print(f"worker {k} ({script}): {' '.join(scenes)} -> exit {code}", flush=True)
        return code

    jobs = []
    for k, (script, scenes) in enumerate(buckets.items()):
        jobs.append((k, script, scenes))
    n = min(args.workers, len(jobs)) or 1
    batches = [jobs[i::n] for i in range(n)]
    flat = [j for batch in batches for j in batch]
    with ThreadPoolExecutor(n) as pool:
        if any(pool.map(render, flat)):
            sys.exit(f"render failed; see {BUILD}/render*_*.log")
    merge_media()
    # manim-slides names assets by content hash and keeps old files, so start the HTML afresh.
    shutil.rmtree(BUILD / "index_assets", ignore_errors=True)
    (BUILD / "index.html").unlink(missing_ok=True)
    cmd = [sys.executable, "-X", "utf8", "-m", "manim_slides", "convert", "--to", "html", "--offline",
           f"-ctitle={DECK_TITLE}", "-cprogress=true", "-chash=true", "-ccontrols=true",
           "-cbackground_color=#ffffff", *DECK, "index.html"]
    code = run(cmd, BUILD / "convert.log",)
    print("convert -> exit", code)
    if code:
        sys.exit(f"convert failed; see {BUILD / 'convert.log'}")
    if not args.no_publish:
        publish()


if __name__ == "__main__":
    main()
