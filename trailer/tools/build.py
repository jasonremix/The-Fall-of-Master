#!/usr/bin/env python3
"""Build the THE FALL OF MASTER reveal-trailer animatic and production docs.

    python3 trailer/tools/build.py --fonts <dir with Cinzel + Cormorant Garamond>   # everything
    python3 trailer/tools/build.py --docs-only                                       # only shotlist + SRTs
    python3 trailer/tools/build.py --from 45 --to 60                                 # preview a range

Outputs (trailer/build/ is git-ignored, docs are committed):
    trailer/build/animatic_1080p.mp4   120 s, 1920x1080, 30 fps, temp score
    trailer/shotlist.md                shot-by-shot production list with AI/capture prompts
    trailer/subtitles/de.srt           German subtitles
    trailer/subtitles/en.srt           English VO script as SRT

Every frame of the animatic carries a "CONCEPT VISUALIZATION" label: it is built
from concept art and storyboard cards, not from in-game footage.
"""
import argparse
import math
import os
import random
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
TRAILER = HERE.parent
sys.path.insert(0, str(HERE))
from crops import CROPS  # noqa: E402
from storyboard import (CHARACTER_BIBLE, END_LINES, LOGO_TAGLINE, NEGATIVE, SCENES,  # noqa: E402
                        SHOTS, STYLE_PREFIX, VO)

W, H = 1920, 1080
PW, PH = int(W * 1.2), int(H * 1.2)
GOLD = (214, 178, 110)
CRIMSON = (150, 28, 32)

# ----------------------------------------------------------------- fonts

FONT_FILES = {
    "title": ["cinzel-latin-700-normal.woff", "Cinzel-Bold.ttf", "Cinzel.ttf"],
    "caps": ["cinzel-latin-400-normal.woff", "Cinzel-Regular.ttf", "Cinzel.ttf"],
    "serif": ["cormorant-garamond-latin-700-normal.woff", "CormorantGaramond-Bold.ttf"],
    "italic": ["cormorant-garamond-latin-400-italic.woff", "CormorantGaramond-Italic.ttf"],
}
FALLBACK = {
    "title": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "caps": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "italic": "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
}
_font_dirs = []
_font_cache = {}


def font(kind, size):
    key = (kind, size)
    if key not in _font_cache:
        path = None
        for d in _font_dirs:
            for name in FONT_FILES[kind]:
                hits = list(Path(d).rglob(name))
                if hits:
                    path = str(hits[0])
                    break
            if path:
                break
        _font_cache[key] = ImageFont.truetype(path or FALLBACK[kind], size)
    return _font_cache[key]


def text_center(draw, cx, y, txt, fnt, fill, spacing=0):
    if spacing:
        widths = [draw.textlength(c, font=fnt) for c in txt]
        total = sum(widths) + spacing * (len(txt) - 1)
        x = cx - total / 2
        for c, w in zip(txt, widths):
            draw.text((x, y), c, font=fnt, fill=fill)
            x += w + spacing
        return total
    w = draw.textlength(txt, font=fnt)
    draw.text((cx - w / 2, y), txt, font=fnt, fill=fill)
    return w


def wrap(draw, txt, fnt, max_w):
    lines, cur = [], ""
    for word in txt.split():
        test = (cur + " " + word).strip()
        if draw.textlength(test, font=fnt) <= max_w:
            cur = test
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ----------------------------------------------------------------- plates

_src_cache = {}


def crop_image(name):
    fname, box = CROPS[name]
    if fname not in _src_cache:
        _src_cache[fname] = Image.open(TRAILER / "reference" / fname).convert("RGB")
    return _src_cache[fname].crop(box)


def vignette(size, strength=0.75):
    w, h = size
    y, x = np.ogrid[-1:1:h * 1j, -1:1:w * 1j]
    r = np.sqrt((x * 0.85) ** 2 + y ** 2)
    v = np.clip(1 - strength * np.clip(r - 0.35, 0, None) ** 1.6, 0, 1)
    return v[..., None]


def finish(img, vig=0.75, grain=6, seed=0):
    a = np.asarray(img).astype(np.float32)
    a *= vignette(img.size, vig)
    rng = np.random.default_rng(seed)
    a += rng.normal(0, grain, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def art_plate(name):
    src = crop_image(name)
    sw, sh = src.size
    s = max(PW / sw, PH / sh)
    bg = src.resize((int(sw * s) + 1, int(sh * s) + 1), Image.LANCZOS)
    bg = bg.crop(((bg.width - PW) // 2, (bg.height - PH) // 2, (bg.width - PW) // 2 + PW, (bg.height - PH) // 2 + PH))
    bg = bg.filter(ImageFilter.GaussianBlur(45))
    bg = Image.eval(bg, lambda v: int(v * 0.38))
    s = min(PW * 0.94 / sw, PH * 0.9 / sh)
    fg = src.resize((int(sw * s), int(sh * s)), Image.LANCZOS)
    # feathered mask so the art blends into its blurred surround
    m = Image.new("L", fg.size, 0)
    feather = max(8, int(min(fg.size) * 0.05))
    ImageDraw.Draw(m).rectangle((feather, feather, fg.width - feather, fg.height - feather), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(feather * 0.6))
    bg.paste(fg, ((PW - fg.width) // 2, (PH - fg.height) // 2), m)
    return finish(bg, 0.7, 5, hash(name) % 1000)


MOODS = {  # top colour, bottom colour, silhouette, fog, particles
    "snow": ((70, 92, 120), (18, 22, 30), "mountains", 0.5, "snow"),
    "dusk": ((120, 70, 52), (15, 12, 18), "city", 0.35, None),
    "forest": ((40, 62, 52), (8, 12, 10), "trees", 0.6, None),
    "plains": ((150, 120, 70), (30, 24, 16), "hills", 0.3, None),
    "city": ((88, 80, 70), (16, 14, 14), "city", 0.3, None),
    "ruin": ((70, 74, 80), (14, 14, 16), "ruin", 0.45, None),
    "cave": ((40, 28, 18), (4, 3, 2), None, 0.2, "embers"),
    "rain": ((60, 68, 76), (12, 14, 16), "hills", 0.55, "rain"),
    "duel": ((50, 56, 64), (10, 10, 12), "ruin", 0.5, "rain"),
    "magic": ((60, 30, 90), (8, 4, 14), None, 0.5, "sparks"),
    "boss": ((70, 40, 30), (10, 6, 5), "ruin", 0.5, "embers"),
    "market": ((140, 110, 70), (26, 20, 14), "city", 0.25, None),
    "house": ((90, 60, 30), (14, 9, 5), None, 0.15, "embers"),
    "winter": ((110, 120, 135), (22, 26, 32), "hills", 0.5, "snow"),
    "castle_night": ((24, 28, 44), (4, 4, 8), "castle", 0.4, "eyes"),
    "dragon": ((40, 16, 14), (5, 3, 3), "castle", 0.45, "eyes"),
    "fire": ((170, 70, 20), (20, 6, 4), "city", 0.4, "embers"),
}


def ridge(rng, n, base, amp, rough=0.55):
    pts = np.zeros(n)
    step, a = n - 1, amp
    pts[0], pts[-1] = rng.uniform(-amp, amp), rng.uniform(-amp, amp)
    while step > 1:
        half = step // 2
        for i in range(half, n - 1, step):
            pts[i] = (pts[i - half] + pts[i + half]) / 2 + rng.uniform(-a, a)
        step, a = half, a * rough
    return base + pts


def pending_plate(mood, seed, shot):
    top, bot, sil, fog, parts = MOODS[mood]
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, PH)[:, None, None]
    a = (np.array(top) * (1 - t) + np.array(bot) * t) * np.ones((PH, PW, 3))
    img = Image.fromarray(a.astype(np.uint8))
    d = ImageDraw.Draw(img)
    layers = 3 if sil in ("mountains", "hills", "trees") else 2
    for li in range(layers):
        shade = tuple(int(c * (0.55 - li * 0.17)) for c in bot)
        y0 = PH * (0.52 + li * 0.1)
        if sil == "mountains":
            ys = ridge(rng, 257, y0, PH * 0.16)
        elif sil == "trees":
            ys = ridge(rng, 257, y0, PH * 0.04) - np.abs(np.sin(np.arange(257) * (1.3 + li))) * PH * 0.12
        elif sil in ("city", "castle", "ruin"):
            ys = np.full(257, y0 + PH * 0.08)
            i = 0
            while i < 257:
                wdt = int(rng.integers(3, 12))
                hgt = rng.uniform(0.02, 0.18 if sil != "castle" else 0.32) * PH
                if sil == "ruin" and rng.random() < 0.4:
                    hgt *= 0.3
                ys[i:i + wdt] = y0 + PH * 0.08 - hgt
                if sil != "ruin" and rng.random() < 0.3 and i + wdt // 2 < 257:
                    ys[i + wdt // 2] -= PH * 0.05  # spire
                i += wdt
        else:
            ys = ridge(rng, 257, y0 + PH * 0.05, PH * 0.05)
        poly = [(x * PW / 256, y) for x, y in enumerate(ys)] + [(PW, PH), (0, PH)]
        d.polygon(poly, fill=shade)
        if sil in ("city", "castle") and li == layers - 1:
            for _ in range(160):
                x = rng.uniform(0, PW)
                yy = ys[int(x / PW * 256)]
                y = rng.uniform(yy + 8, PH * 0.75)
                d.rectangle((x, y, x + 3, y + 4), fill=(230, 170, 80))
    # fog
    n = rng.random((18, 32)).astype(np.float32)
    fogimg = Image.fromarray((n * 255).astype(np.uint8)).resize((PW, PH), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
    f = np.asarray(fogimg).astype(np.float32)[..., None] / 255 * fog
    f *= np.linspace(0.2, 1, PH)[:, None, None]
    a = np.asarray(img).astype(np.float32)
    a = a * (1 - f) + np.array(top, dtype=np.float32) * 1.15 * f
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    if parts == "snow":
        for _ in range(900):
            x, y, r = rng.uniform(0, PW), rng.uniform(0, PH), rng.uniform(1, 3)
            d.ellipse((x, y, x + r, y + r), fill=(235, 240, 250))
    elif parts == "rain":
        for _ in range(1400):
            x, y = rng.uniform(0, PW), rng.uniform(0, PH)
            d.line((x, y, x - 6, y + 34), fill=(150, 160, 175), width=1)
    elif parts in ("embers", "sparks"):
        col = (255, 140, 40) if parts == "embers" else (190, 120, 255)
        for _ in range(500):
            x, y, r = rng.uniform(0, PW), rng.uniform(PH * 0.2, PH), rng.uniform(1, 4)
            d.ellipse((x, y, x + r, y + r), fill=col)
    elif parts == "eyes":
        glow = Image.new("RGB", (PW, PH), 0)
        gd = ImageDraw.Draw(glow)
        cx, cy = PW * 0.5, PH * 0.4
        for dx in (-70, 70):
            gd.ellipse((cx + dx - 26, cy - 9, cx + dx + 26, cy + 9), fill=(255, 120, 20))
        glow = glow.filter(ImageFilter.GaussianBlur(14))
        img = Image.fromarray(np.clip(np.asarray(img).astype(np.int16) + np.asarray(glow) * 2, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(img)
        for dx in (-70, 70):
            d.ellipse((cx + dx - 20, cy - 5, cx + dx + 20, cy + 5), fill=(255, 210, 120))
    img = finish(img, 0.8, 7, seed)
    # storyboard card
    d = ImageDraw.Draw(img, "RGBA")
    f_lab, f_txt = font("caps", 26), font("italic", 46)
    lines = wrap(d, shot["shot"], f_txt, PW * 0.52)
    bh = 90 + len(lines) * 56
    x0, y0 = PW * 0.22, PH * 0.56 - bh / 2
    d.rectangle((x0, y0, PW - x0, y0 + bh), fill=(0, 0, 0, 120))
    d.line((x0, y0, PW - x0, y0), fill=GOLD + (200,), width=2)
    d.line((x0, y0 + bh, PW - x0, y0 + bh), fill=GOLD + (200,), width=2)
    text_center(d, PW / 2, y0 + 22, "STORYBOARD  ·  KEINE KONZEPTKUNST VORHANDEN", f_lab, GOLD + (230,), spacing=2)
    for i, ln in enumerate(lines):
        text_center(d, PW / 2, y0 + 70 + i * 56, ln, f_txt, (236, 230, 220, 255))
    return img


def logo_plate():
    img = Image.new("RGB", (PW, PH), (6, 6, 8))
    glow = Image.new("RGB", (PW, PH), 0)
    ImageDraw.Draw(glow).ellipse((PW / 2 - 520, PH / 2 - 330, PW / 2 + 520, PH / 2 + 250), fill=(90, 14, 12))
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.fromarray(np.clip(np.asarray(img).astype(np.int16) + np.asarray(glow), 0, 255).astype(np.uint8))
    # gold gradient lettering via mask
    mask = Image.new("L", (PW, PH), 0)
    md = ImageDraw.Draw(mask)
    text_center(md, PW / 2, PH / 2 - 250, "THE FALL OF", font("title", 92), 255, spacing=10)
    text_center(md, PW / 2, PH / 2 - 160, "MASTER", font("title", 250), 255, spacing=14)
    t = np.linspace(0, 1, PH)[:, None, None]
    grad = np.array([250, 226, 170]) * (1 - t) + np.array([140, 98, 48]) * t
    band = 0.25 * np.exp(-((t - 0.47) / 0.03) ** 2)
    grad = np.clip(grad + band * 255, 0, 255) * np.ones((PH, PW, 3))
    gold = Image.fromarray(grad.astype(np.uint8))
    shadow = mask.filter(ImageFilter.GaussianBlur(10))
    img.paste((0, 0, 0), (8, 10), shadow)
    img.paste(gold, (0, 0), mask)
    d = ImageDraw.Draw(img)
    y = PH / 2 + 130
    d.line((PW / 2 - 360, y, PW / 2 + 360, y), fill=CRIMSON, width=3)
    text_center(d, PW / 2, y + 40, LOGO_TAGLINE, font("caps", 46), (226, 214, 190), spacing=4)
    return finish(img, 0.6, 5, 7)


def end_plate():
    img = Image.new("RGB", (PW, PH), (5, 5, 7))
    d = ImageDraw.Draw(img)
    text_center(d, PW / 2, PH / 2 - 190, END_LINES[0], font("title", 130), GOLD, spacing=12)
    d.line((PW / 2 - 420, PH / 2 - 10, PW / 2 + 420, PH / 2 - 10), fill=CRIMSON, width=3)
    text_center(d, PW / 2, PH / 2 + 30, END_LINES[1], font("caps", 52), (220, 214, 200), spacing=3)
    text_center(d, PW / 2, PH / 2 + 150, END_LINES[2], font("caps", 38), (170, 160, 140), spacing=4)
    return finish(img, 0.5, 4, 9)


def make_plate(shot, idx):
    p = shot["plate"]
    if p == "black":
        return Image.new("RGB", (PW, PH), 0)
    if p == "logo":
        return logo_plate()
    if p == "end":
        return end_plate()
    if p.startswith("pending:"):
        return pending_plate(p.split(":", 1)[1], 100 + idx, shot)
    return art_plate(p)


# ----------------------------------------------------------------- overlays

def scene_of(t):
    for n, name, a, b in SCENES:
        if a <= t < b:
            return n, name
    return SCENES[-1][0], SCENES[-1][1]


def hud_overlay(shot):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    f = font("caps", 22)
    lab = "CONCEPT VISUALIZATION  ·  NOT IN-GAME FOOTAGE"
    tw = d.textlength(lab, font=f) + 2 * len(lab)
    d.rectangle((36, 32, 36 + tw + 32, 72), fill=(110, 18, 20, 200))
    text_center(d, 36 + (tw + 32) / 2, 40, lab, f, (245, 230, 210, 255), spacing=2)
    n, name = scene_of(shot["t0"])
    right = f"SZENE {n} · {name}   |   SHOT {shot['id']}   |   {shot['kind'].upper()}"
    rw = d.textlength(right, font=f)
    d.text((W - 40 - rw, 42), right, font=f, fill=(220, 210, 190, 210))
    return ov


def tag_overlay(tag):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    f = font("caps", 34)
    tw = d.textlength(tag, font=f) + 3 * len(tag)
    x, y = 70, 150
    d.rectangle((x, y, x + tw + 56, y + 64), fill=(0, 0, 0, 150))
    d.rectangle((x, y, x + 6, y + 64), fill=GOLD + (255,))
    text_center(d, x + 30 + tw / 2, y + 12, tag, f, (240, 226, 196, 255), spacing=3)
    return ov


def title_overlay(txt):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    size = 120 if len(txt) < 12 else 64
    f = font("title", size)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ty = H * 0.24 if size < 100 else H * 0.2
    text_center(ImageDraw.Draw(sh), W / 2, ty, txt, f, (0, 0, 0, 230), spacing=6)
    ov = Image.alpha_composite(ov, sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(ov)
    text_center(d, W / 2, ty, txt, f, (238, 222, 186, 255), spacing=6)
    return ov


def sub_overlay(cue):
    t0, t1, who, en, de = cue
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    f_en, f_de = font("italic", 34), font("serif", 52)
    en_txt = f"VO {who}: \u201c{en}\u201d"
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    text_center(sd, W / 2, H - 175, en_txt, f_en, (0, 0, 0, 255))
    text_center(sd, W / 2, H - 125, de, f_de, (0, 0, 0, 255))
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    ov = Image.alpha_composite(Image.alpha_composite(ov, sh), sh)
    d = ImageDraw.Draw(ov)
    text_center(d, W / 2, H - 175, en_txt, f_en, GOLD + (235,))
    text_center(d, W / 2, H - 125, de, f_de, (250, 248, 242, 255))
    return ov


# ----------------------------------------------------------------- render

def ease(x):
    return 0.5 - 0.5 * math.cos(math.pi * min(max(x, 0), 1))


def view_box(motion, u):
    e = ease(u)
    if motion == "still":
        vw = PW / 1.2
        return ((PW - vw) / 2, (PH - vw * H / W) / 2, vw)
    if motion == "in":
        vw = PW * (0.95 - 0.15 * e)
    elif motion == "out":
        vw = PW * (0.80 + 0.15 * e)
    else:
        vw = PW * 0.86
    vh = vw * H / W
    cx, cy = (PW - vw) / 2, (PH - vh) / 2
    if motion == "left":
        cx = (PW - vw) * (1 - e)
    elif motion == "right":
        cx = (PW - vw) * e
    elif motion == "up":
        cy = (PH - vh) * (1 - e)
    elif motion == "down":
        cy = (PH - vh) * e
    return cx, cy, vw


def alpha_mul(ov, k):
    if k >= 0.999:
        return ov
    r, g, b, a = ov.split()
    return Image.merge("RGBA", (r, g, b, a.point(lambda v: int(v * k))))


def fade_k(t, a, b, fin=0.35, fout=0.35):
    if t < a or t >= b:
        return 0.0
    return min(1.0, (t - a) / fin if fin else 1, (b - t) / fout if fout else 1)


def render_video(out, fps, t_from, t_to):
    out.parent.mkdir(parents=True, exist_ok=True)
    silent = out.with_suffix(".video.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           str(silent)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    sub_ovs = [(c, sub_overlay(c)) for c in VO]
    f_tc = font("caps", 22)
    n0, n1 = int(round(t_from * fps)), int(round(t_to * fps))
    cur = None
    for fi in range(n0, n1):
        t = fi / fps
        idx = next(i for i, s in enumerate(SHOTS) if s["t0"] <= t < s["t1"])
        shot = SHOTS[idx]
        if cur != idx:
            cur = idx
            plate = make_plate(shot, idx)
            hud = hud_overlay(shot)
            tag = tag_overlay(shot["tag"]) if shot.get("tag") else None
            title = title_overlay(shot["title"]) if shot.get("title") else None
            print(f"  shot {shot['id']:>5}  {shot['t0']:6.1f}s  {shot['plate']}", flush=True)
        u = (t - shot["t0"]) / (shot["t1"] - shot["t0"])
        x, y, vw = view_box(shot["motion"], u)
        frame = plate.resize((W, H), Image.BILINEAR, box=(x, y, x + vw, y + vw * H / W)).convert("RGBA")
        # global brightness envelope
        k = 1.0
        if shot["id"] == "1.2":
            k = min(1, (t - 3) / 1.5)
        if shot["id"] == "8.10":
            k = min(1, (t - 111) / 0.8)
        if t > 119:
            k = max(0, 120 - t)
        if shot["kind"] == "gameplay" and shot["t0"] >= 45 and (shot["t0"] < 60 or shot["t0"] >= 105) and t - shot["t0"] < 2 / fps:
            frame = Image.blend(frame, Image.new("RGBA", (W, H), (255, 245, 230, 255)), 0.55)
        if k < 1:
            frame = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), frame, max(k, 0))
        if title:
            frame = Image.alpha_composite(frame, alpha_mul(title, fade_k(t, shot["t0"] + 0.3, shot["t1"], 0.6, 0.4)))
        if tag:
            frame = Image.alpha_composite(frame, alpha_mul(tag, fade_k(t, shot["t0"], shot["t1"], 0.2, 0.15)))
        for c, ov in sub_ovs:
            kk = fade_k(t, c[0], c[1], 0.15, 0.15)
            if kk > 0:
                frame = Image.alpha_composite(frame, alpha_mul(ov, kk))
        frame = Image.alpha_composite(frame, hud)
        d = ImageDraw.Draw(frame)
        tc = f"{int(t // 60):02d}:{int(t % 60):02d}:{int((t % 1) * fps):02d}"
        tw = d.textlength(tc, font=f_tc)
        d.text((W - 40 - tw, H - 56), tc, font=f_tc, fill=(200, 190, 170, 200))
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close()
    proc.wait()
    return silent


# ----------------------------------------------------------------- temp score

SR = 48000


def env_curve(points, n):
    ts = np.arange(n) / SR
    xs, ys = zip(*points)
    return np.interp(ts, xs, ys)


def synth_audio(path, dur=120.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    out = np.zeros((n, 2), np.float32)

    def add(sig, start=0.0, pan=0.0, gain=1.0):
        i0 = int(start * SR)
        sig = sig[: max(0, n - i0)]
        out[i0:i0 + len(sig), 0] += sig * gain * (1 - pan) / 2 * 2
        out[i0:i0 + len(sig), 1] += sig * gain * (1 + pan) / 2 * 2

    # orchestral bed: additive "strings" chords, D minor progression per scene
    chords = [(0, ["D2", "A2", "D3", "F3"]), (15, ["Bb1", "F2", "D3", "F3"]), (30, ["F2", "C3", "F3", "A3"]),
              (45, ["D2", "A2", "D3", "F3"]), (52.5, ["Bb1", "F2", "Bb2", "D3"]), (60, ["G1", "D2", "G2", "Bb2"]),
              (67.5, ["A1", "E2", "A2", "C#3"]), (75, ["D1", "A1", "D2", "F2"]), (85, ["C#2", "G#2", "C#3", "E3"]),
              (95, ["Bb1", "F2", "D3", "F3"]), (100, ["G1", "D2", "Bb2", "D3"]), (102.5, ["A1", "E2", "A2", "C#3"]),
              (105, ["D2", "A2", "D3", "F3"]), (109.5, []), (111, ["D1", "A1", "D2", "F2", "A2", "D3"]), (120, [])]
    names = {"C": 0, "C#": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "Bb": 10, "B": 11}

    def hz(nm):
        p, o = nm[:-1], int(nm[-1])
        return 440 * 2 ** ((names[p] + 12 * (o + 1) - 69) / 12)

    pad = np.zeros(n, np.float32)
    for (a, notes), (b, _) in zip(chords, chords[1:]):
        i0, i1 = int(a * SR), int(b * SR)
        tt = t[i0:i1] - a
        seg = np.zeros(i1 - i0, np.float32)
        for nm in notes:
            f0 = hz(nm)
            for det in (-0.12, 0.12):
                for h in range(1, 7):
                    seg += np.sin(2 * np.pi * f0 * h * (1 + det / 100) * tt + rng.uniform(0, 6.28)) / h ** 1.3
        segd = b - a
        e = np.minimum(1, tt / 1.2) * np.minimum(1, (segd - tt) / 0.6)
        pad[i0:i1] = seg * e / max(1, len(notes))
    level = env_curve([(0, 0), (3, 0.25), (9, 0.45), (15, 0.5), (30, 0.55), (45, 0.75), (60, 0.5), (74.5, 0.6),
                       (75, 0.15), (79, 0.5), (85, 0.85), (95, 0.55), (105, 0.9), (109.4, 1.0), (109.5, 0),
                       (111, 0), (111.1, 1.0), (116, 0.8), (120, 0)], n)
    pad *= level * (1 + 0.15 * np.sin(2 * np.pi * 0.2 * t))
    add(pad, gain=0.18)

    # sub drone
    add((np.sin(2 * np.pi * 36.7 * t) * env_curve([(0, 0), (2, 0.6), (74, 0.6), (75, 1.0), (109.5, 1.0),
                                                   (109.51, 0), (111, 0), (111.1, 1), (120, 0)], n)).astype(np.float32),
        gain=0.12)

    def noise_band(sec, lo_win, hi_win=None):
        x = rng.normal(0, 1, int(sec * SR)).astype(np.float32)
        x = np.convolve(x, np.ones(lo_win) / lo_win, mode="same")
        if hi_win:
            x = x - np.convolve(x, np.ones(hi_win) / hi_win, mode="same")
        return x

    # wind (scene 1, 2) and rain (42.5 - 60)
    wind = noise_band(30, 60) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.15 * np.arange(30 * SR) / SR))
    add(wind * env_curve([(0, 0), (2, 1), (26, 1), (30, 0)], len(wind)), 0, gain=0.5)
    rain = noise_band(18, 3, 40)
    add(rain * env_curve([(0, 0), (2.5, 1), (16, 1), (18, 0)], len(rain)), 42.5, gain=0.35)

    def boom(gain=1.0, f0=70, f1=38, dec=1.6):
        L = int(dec * 2 * SR)
        tt = np.arange(L) / SR
        f = f1 + (f0 - f1) * np.exp(-tt * 6)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = np.sin(ph) * np.exp(-tt / dec * 2.5)
        s += noise_band(L / SR, 8) * np.exp(-tt * 30) * 2
        return (s * gain).astype(np.float32)

    def drum(gain=1.0):
        return boom(gain, 140, 60, 0.35)

    for at, g in [(9, 0.9), (15, 1.0), (30, 0.8), (45, 1.2), (60, 0.8), (72, 1.0), (75, 1.3), (79, 1.4),
                  (95, 0.9), (105, 1.2), (111, 1.6)]:
        add(boom(g), at, gain=0.5)
    for k in range(int((60 - 45) / 0.5)):          # combat pulse 120 bpm
        add(drum(1.0 if k % 2 == 0 else 0.6), 45 + k * 0.5, pan=0.1 * (-1) ** k, gain=0.45)
    for k in range(4):                              # heartbeat before Vharok
        add(drum(0.9), 75.6 + k * 0.85, gain=0.5)
        add(drum(0.6), 75.85 + k * 0.85, gain=0.5)
    for k in range(int((109.5 - 85) / 0.5)):        # dragon fight + montage drive
        add(drum(0.9 if k % 2 == 0 else 0.5), 85 + k * 0.5, gain=0.4)
    for k in range(int((109.5 - 105) / 0.25)):
        add(drum(0.5), 105 + k * 0.25, gain=0.35)

    def roar(sec=2.5):
        L = int(sec * SR)
        tt = np.arange(L) / SR
        x = noise_band(sec, 12, 300)
        trem = 0.7 + 0.3 * np.sin(2 * np.pi * 23 * tt)
        e = np.minimum(1, tt / 0.25) * np.exp(-np.maximum(0, tt - sec * 0.5) * 3)
        growl = np.sin(2 * np.pi * np.cumsum(70 - 25 * tt / sec) / SR) * 0.6
        return ((x * 4 + growl) * trem * e).astype(np.float32)

    for at in (13.0, 77.0, 82.0, 92.8, 103.0):
        add(roar(), at, gain=0.5 if at > 20 else 0.15)

    peak = np.max(np.abs(out)) or 1
    out = np.tanh(out / peak * 1.6) * 0.85
    pcm = (out * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ----------------------------------------------------------------- docs

def ts(sec, srt=True):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}" if srt else f"{m:02d}:{s:02d}"


def write_srts():
    sd = TRAILER / "subtitles"
    sd.mkdir(exist_ok=True)
    for lang, col in (("de", 4), ("en", 3)):
        with open(sd / f"{lang}.srt", "w", encoding="utf-8") as fh:
            for i, cue in enumerate(VO, 1):
                fh.write(f"{i}\n{ts(cue[0])} --> {ts(cue[1])}\n{cue[col]}\n\n")


def write_shotlist():
    total = 120.0
    by_kind = {}
    for s in SHOTS:
        by_kind[s["kind"]] = by_kind.get(s["kind"], 0) + s["t1"] - s["t0"]
    tags = sorted({s["tag"] for s in SHOTS if s.get("tag")})
    L = []
    L.append("# THE FALL OF MASTER – Gameplay Reveal Trailer · Shotliste\n")
    L.append("> Automatisch erzeugt aus `tools/storyboard.py` – dort ändern, dann `python3 tools/build.py --docs-only`.\n")
    L.append("## Kennzahlen\n")
    L.append("| | Sekunden | Anteil |\n|---|---:|---:|")
    for k in ("gameplay", "cinematic", "title"):
        v = by_kind.get(k, 0)
        L.append(f"| {k} | {v:g} | {v / total:.1%} |")
    L.append(f"| **gesamt** | **{total:g}** | |\n")
    L.append("Ziel aus dem Briefing: mindestens 70 % Gameplay – erfüllt, **sofern jede `gameplay`-Einstellung "
             "im finalen Schnitt echtes, spielbares In-Engine-Material ist.**\n")
    L.append("## Feature-Freigabe (vor Veröffentlichung abhaken)\n")
    L.append("Jede Gameplay-Einblendung im Trailer behauptet, dass das Feature im Spiel existiert. "
             "Was bis zum Release nicht implementiert ist, wird entfernt oder als *Konzept* gekennzeichnet.\n")
    for tg in tags:
        shots = ", ".join(s["id"] for s in SHOTS if s.get("tag") == tg)
        L.append(f"- [ ] **{tg}** – Shots {shots}")
    L.append("")
    L.append("## Globaler Stil-Prompt (für jede KI-Generierung voranstellen)\n")
    L.append(f"```\n{STYLE_PREFIX.strip()}\n```\n")
    L.append(f"**Negativ-Prompt:** `{NEGATIVE}`\n")
    L.append("## Charakter-Bibel (Konsistenz)\n")
    for k, v in CHARACTER_BIBLE.items():
        L.append(f"- **{k}:** {v}")
    L.append("")
    for n, name, a, b in SCENES:
        L.append(f"## Szene {n} – {name} ({ts(a, False)}–{ts(b, False)})\n")
        L.append("| Shot | Zeit | Typ | Kamera | Einblendung | Sound |\n|---|---|---|---|---|---|")
        shots = [s for s in SHOTS if a <= s["t0"] < b]
        for s in shots:
            ein = " / ".join(x for x in (s.get("title"), s.get("tag")) if x) or "–"
            L.append(f"| {s['id']} | {ts(s['t0'], False)}–{ts(s['t1'], False)} | {s['kind']} | {s['motion']} | "
                     f"{ein} | {s.get('sfx', '–')} |")
        L.append("")
        vos = [c for c in VO if a <= c[0] < b]
        if vos:
            L.append("**Voice-over / Untertitel**\n")
            for c in vos:
                L.append(f"- `{ts(c[0], False)}` **{c[2]}:** “{c[3]}” — *UT: {c[4]}*")
            L.append("")
        L.append("**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**\n")
        for s in shots:
            ref = ""
            if not s["plate"].startswith(("pending", "black", "logo", "end")):
                ref = f"  \n  Referenzbild: `reference/{CROPS[s['plate']][0]}` · Ausschnitt `{s['plate']}`"
            elif s["plate"].startswith("pending"):
                ref = "  \n  ⚠ Noch keine Konzeptkunst – Look vorher festlegen."
            L.append(f"- **{s['id']}** ({s['t1'] - s['t0']:g} s, {s['kind']}): {s['shot']}{ref}")
        L.append("")
    (TRAILER / "shotlist.md").write_text("\n".join(L), encoding="utf-8")


# ----------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", action="append", default=[], help="directory containing Cinzel/Cormorant fonts")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--from", dest="t_from", type=float, default=0)
    ap.add_argument("--to", dest="t_to", type=float, default=120)
    ap.add_argument("--docs-only", action="store_true")
    ap.add_argument("--out", default=str(TRAILER / "build"))
    a = ap.parse_args()
    _font_dirs.extend(a.fonts + ([os.environ["FOM_FONTS"]] if os.environ.get("FOM_FONTS") else []))
    write_srts()
    write_shotlist()
    print("docs written: shotlist.md, subtitles/de.srt, subtitles/en.srt")
    if a.docs_only:
        return
    out = Path(a.out)
    full = a.t_from == 0 and a.t_to == 120
    name = "animatic_1080p.mp4" if full else f"preview_{a.t_from:g}-{a.t_to:g}.mp4"
    print("rendering video ...")
    silent = render_video(out / name, a.fps, a.t_from, a.t_to)
    wav = out / "temp_score.wav"
    print("synthesising temp score ...")
    synth_audio(wav)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-ss", str(a.t_from), "-t",
                    str(a.t_to - a.t_from), "-i", str(wav), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", str(out / name)], check=True)
    silent.unlink()
    print("done:", out / name)


if __name__ == "__main__":
    random.seed(1)
    main()
