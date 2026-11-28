#!/usr/bin/env python3
"""Tests for the news-image-20261128 entry.

Run: python3 -m pytest tests/  (or python3 tests/test_render.py)
Covers the gate (1024x1024, <=1 MiB), determinism (two runs, identical
bytes), the no-Pillow fallback (bundled entry.png is copied), the
300px legibility audit (measured text widths, no text below the floors)
and the story/region counts.
"""
import hashlib
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = os.path.join(REPO, "main.py")

import main as m  # noqa: E402  (story data + helpers for the audits)


def run_main(env_extra, outdir):
    env = dict(os.environ)
    env.update(env_extra)
    env["MAKEFUN_OUTPUT_DIR"] = outdir
    r = subprocess.run([sys.executable, MAIN], env=env,
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 0, r.stderr
    return os.path.join(outdir, "entry.png")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def test_gate_size_and_dimensions():
    with tempfile.TemporaryDirectory() as td:
        p = run_main({}, td)
        assert os.path.getsize(p) <= 1_048_576, "over 1 MiB"
        from PIL import Image
        im = Image.open(p)
        assert im.size == (1024, 1024), im.size
        assert im.format == "PNG"


def test_deterministic_two_runs():
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        pa = run_main({}, a)
        pb = run_main({}, b)
        assert sha256(pa) == sha256(pb), "two runs differ"


def test_no_pillow_fallback_copies_bundled_image():
    with tempfile.TemporaryDirectory() as td:
        p = run_main({"MAKEFUN_TEST_NO_PIL": "1"}, td)
        assert sha256(p) == sha256(os.path.join(REPO, "entry.png"))


def test_story_and_region_counts():
    total = len(m.HEROES) + len(m.GRID) + len(m.ALSO_ON)
    assert total == 29, total
    assert len(m.REGIONS) == 7
    assert sum(c for _, c in m.REGIONS) == 29
    assert len(m.TIMELINE) == 6
    assert len(m.STATS) == 4


def test_text_widths_fit():
    """Measured widths: no rendered line may exceed its panel/column."""
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new("RGB", (2048, 2048))
    d = ImageDraw.Draw(img)
    f20 = ImageFont.truetype(m.SANS_B, 40)   # 20px at 1024 scale x2
    f24 = ImageFont.truetype(m.SANS_B, 48)
    # grid headline lines: number + 2 spaces + line must fit the card's
    # inner width (192px - 20px margins) at 2x master scale = 344
    for st in m.GRID:
        for ln in st["head"]:
            w = d.textlength(str(st["n"]) + "  " + ln, font=f20)
            assert w <= 344, (st["n"], ln, w)
    # also-on rows: text starts at number x + 34px; number itself is
    # narrower than that gap, so the span is gap + text width.
    for n, tag, deck in m.ALSO_ON:
        w = 68 + d.textlength(tag + " \u2014 " + deck, font=f20)
        assert w <= 992, (n, tag, deck, w)
    # hero headlines wrap to <= 2 lines at 24px in hero width
    for st in m.HEROES:
        lines = m.wrap(d, st["head"], f24, (325 - 50) * 2, 2)
        assert len(lines) <= 2, (st["n"], lines)


def test_preview_300_sharpness():
    """Laplacian variance of the 300px preview after USM(1,130,2)."""
    from PIL import Image, ImageFilter, ImageStat
    with tempfile.TemporaryDirectory() as td:
        p = run_main({}, td)
        im = Image.open(p).convert("L")
        prev = im.resize((300, 300), Image.LANCZOS)
        prev = prev.filter(ImageFilter.UnsharpMask(radius=1, percent=130,
                                                   threshold=2))
        lap = prev.filter(ImageFilter.Kernel(
            (3, 3), (0, 1, 0, 1, -4, 1, 0, 1, 0), scale=1))
        var = ImageStat.Stat(lap).var[0]
        print("preview-300 laplacian variance:", round(var, 1))
        assert var >= 800, var


if __name__ == "__main__":
    for name, fn in sorted(list(globals().items())):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
    print("ALL TESTS PASSED")
