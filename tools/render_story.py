#!/usr/bin/env python3
"""Render an FPT Instagram Story as a 1080x1920 MP4.

Usage: python3 render_story.py story.json out.mp4

story.json:
{
  "slot": "WHY" | "FIX" | "HOW" | "GOAL",
  "hook": "optional, not shown",
  "lines": ["one short line per frame", ...],
  "end": null | "consult" | "dm"
}

Style: monochrome (black, greys, white), Poppins Bold, kinetic type.
Each line gets its own frame of about 2.6 seconds, words rising in one by one.
A "consult" end card adds START YOUR CONSULTATION / Link in my bio.
A "dm" end card adds a REPLY BY DM pill under the last line.
"""
import json, math, os, random, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FRAME_SEC = 2.6
END_SEC = 3.2
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT_DIRS = ["/usr/share/fonts/truetype/google-fonts", os.path.join(HERE, "fonts")]


def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise SystemExit(f"Font {name} not found. Put Poppins TTFs in tools/fonts.")


BOLD = lambda s: font("Poppins-Bold.ttf", s)
MED = lambda s: font("Poppins-Medium.ttf", s)

SLOT_LABEL = {"WHY": "THE WHY", "FIX": "THE FIX", "HOW": "THE HOW", "GOAL": "THE GOAL LINE"}

BG = (10, 10, 10)
WHITE = (245, 245, 245)
GREY = (140, 140, 140)
DARK = (38, 38, 38)


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=fnt) <= maxw or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, maxw, maxlines=4):
    for size in (124, 112, 100, 90, 80, 72, 64):
        f = BOLD(size)
        ls = wrap(draw, text, f, maxw)
        if len(ls) <= maxlines:
            return f, ls, size
    return f, ls, size


def load_logo(px):
    p = os.path.join(ROOT, "brand", "fpt-logo-badge.png")
    if not os.path.exists(p):
        return None
    im = Image.open(p).convert("RGBA").resize((px, px), Image.LANCZOS)
    # round mask
    m = Image.new("L", (px, px), 0)
    ImageDraw.Draw(m).ellipse((0, 0, px - 1, px - 1), fill=255)
    im.putalpha(m)
    return im


def background(t, seed=7):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # slow drifting diagonal lines
    off = (t * 40) % 160
    for x in range(-H, W + H, 160):
        xx = x + off
        d.line([(xx, 0), (xx + H * 0.35, H)], fill=(18, 18, 18), width=2)
    # soft vignette glow
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    r = 700 + 40 * math.sin(t * 0.8)
    gd.ellipse((W / 2 - r, H * 0.46 - r, W / 2 + r, H * 0.46 + r), fill=26)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.composite(Image.new("RGB", (W, H), (60, 60, 60)), img, glow)
    return img


def draw_line(img, text, local_t, dur, big=True):
    d = ImageDraw.Draw(img)
    maxw = W - 180
    f, lines, size = fit_font(d, text, maxw)
    lh = int(size * 1.18)
    total_h = lh * len(lines)
    y0 = H * 0.46 - total_h / 2
    # words animate in one by one, whole block fades out at the end
    words_flat = []
    for li, ln in enumerate(lines):
        x = (W - d.textlength(ln, font=f)) / 2
        for w in ln.split(" "):
            words_flat.append((li, x, w))
            x += d.textlength(w + " ", font=f)
    n = len(words_flat)
    out_start = dur - 0.35
    out_a = 1 - ease_out((local_t - out_start) / 0.35) if local_t > out_start else 1
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for i, (li, x, w) in enumerate(words_flat):
        st = 0.08 + i * min(0.12, 0.9 / max(n, 1))
        p = ease_out((local_t - st) / 0.38)
        if p <= 0:
            continue
        a = int(255 * p * out_a)
        dy = (1 - p) * 60
        ld.text((x, y0 + li * lh + dy), w, font=f, fill=WHITE + (a,))
    # underline sweep under the last line
    if n:
        lp = ease_out((local_t - 0.5) / 0.6) * out_a
        last = lines[-1]
        lw = d.textlength(last, font=f)
        x0 = (W - lw) / 2
        yb = y0 + total_h + 18
        ld.rectangle((x0, yb, x0 + lw * lp, yb + 8), fill=GREY + (int(255 * out_a),))
    img.paste(layer, (0, 0), layer)
    return y0 + total_h


def chrome(img, slot, idx, count, t, logo):
    d = ImageDraw.Draw(img)
    label = SLOT_LABEL.get(slot, slot)
    f = MED(34)
    # tracked label
    x = 90
    for ch in label:
        d.text((x, 230), ch, font=f, fill=GREY)
        x += d.textlength(ch, font=f) + 6
    d.rectangle((90, 285, 90 + 70, 289), fill=WHITE)
    # frame counter
    cnt = f"{idx + 1:02d} / {count:02d}"
    d.text((W - 90 - d.textlength(cnt, font=f), 230), cnt, font=f, fill=GREY)
    if logo is not None:
        img.paste(logo, (W // 2 - logo.width // 2, 1560), logo)
    hf = MED(30)
    handle = "@fredd_pt"
    d.text(((W - d.textlength(handle, font=hf)) / 2, 1690), handle, font=hf, fill=GREY)


def end_consult(img, local_t):
    d = ImageDraw.Draw(img)
    p = ease_out(local_t / 0.5)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    a = int(255 * p)
    f1 = BOLD(96)
    for i, ln in enumerate(["START YOUR", "CONSULTATION"]):
        tw = ld.textlength(ln, font=f1)
        ld.text(((W - tw) / 2, 720 + i * 115 + (1 - p) * 50), ln, font=f1, fill=WHITE + (a,))
    # pill
    pw, ph = 560, 120
    px, py = (W - pw) / 2, 1010 + (1 - p) * 40
    ld.rounded_rectangle((px, py, px + pw, py + ph), radius=60, fill=WHITE + (a,))
    f2 = BOLD(48)
    tx = "Link in my bio"
    ld.text(((W - ld.textlength(tx, font=f2)) / 2, py + 30), tx, font=f2, fill=BG + (a,))
    f3 = MED(40)
    sub = "or DM me COACH"
    ld.text(((W - ld.textlength(sub, font=f3)) / 2, py + 170), sub, font=f3, fill=GREY + (a,))
    # pulse arrow up toward link sticker area
    pulse = 0.5 + 0.5 * math.sin(local_t * 6)
    ax, ay = W / 2, 640 - pulse * 20
    ld.polygon([(ax - 28, ay), (ax + 28, ay), (ax, ay - 34)], fill=GREY + (a,))
    img.paste(layer, (0, 0), layer)


def dm_pill(img, y, local_t):
    p = ease_out((local_t - 0.9) / 0.4)
    if p <= 0:
        return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    a = int(255 * p)
    pw, ph = 480, 110
    px, py = (W - pw) / 2, y + 90
    ld.rounded_rectangle((px, py, px + pw, py + ph), radius=55, outline=WHITE + (a,), width=5)
    f = BOLD(44)
    tx = "REPLY BY DM"
    ld.text(((W - ld.textlength(tx, font=f)) / 2, py + 28), tx, font=f, fill=WHITE + (a,))
    img.paste(layer, (0, 0), layer)


def render(spec, out):
    slot = spec.get("slot", "WHY").upper()
    lines = [l.strip() for l in spec["lines"] if l.strip()]
    end = spec.get("end")
    for l in lines:
        if "—" in l or "–" in l or " - " in l:
            raise SystemExit(f"Dash found in line: {l!r}. Fred's rule: no dashes.")
    segs = [(l, FRAME_SEC) for l in lines]
    if end == "consult":
        segs.append(("__consult__", END_SEC))
    elif end == "dm" and segs:
        segs[-1] = (segs[-1][0], END_SEC)
    logo = load_logo(110)
    count = len(lines)
    tmp = tempfile.mkdtemp()
    fi, t = 0, 0.0
    for si, (txt, dur) in enumerate(segs):
        nfr = int(round(dur * FPS))
        for k in range(nfr):
            lt = k / FPS
            img = background(t)
            if txt == "__consult__":
                end_consult(img, lt)
                chrome(img, slot, count - 1, count, t, logo)
            else:
                yb = draw_line(img, txt, lt, dur if not (end == "dm" and si == len(segs) - 1) else dur + 1)
                if end == "dm" and si == len(segs) - 1:
                    dm_pill(img, yb, lt)
                chrome(img, slot, si, count, t, logo)
            img.save(os.path.join(tmp, f"f{fi:05d}.png"))
            fi += 1
            t += 1 / FPS
    total = t
    # quiet low drone so the Story isn't silent: generated sine pad
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%05d.png"),
        "-f", "lavfi", "-i", f"sine=frequency=55:duration={total:.2f},volume=0.05",
        "-f", "lavfi", "-i", f"sine=frequency=110:duration={total:.2f},volume=0.03",
        "-filter_complex", "[1:a][2:a]amix=inputs=2,afade=t=in:d=0.6,afade=t=out:st=%.2f:d=0.8[a]" % max(0, total - 0.8),
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", "-shortest", out,
    ]
    subprocess.run(cmd, check=True)
    subprocess.run(["rm", "-rf", tmp])
    return total


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    secs = render(spec, sys.argv[2])
    print(f"{sys.argv[2]} {secs:.1f}s {os.path.getsize(sys.argv[2]) / 1e6:.1f} MB")
