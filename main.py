#!/usr/bin/env python3
"""Night Shift Operator - retro-futuristic mission patch (1024x1024 PNG)."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; final image is 1024x1024
W = 1024 * S
CX = CY = W // 2

NAVY = (10, 16, 42)
DEEP = (16, 26, 68)
INK = (8, 12, 34)
CREAM = (246, 234, 205)
ORANGE = (244, 110, 38)
AMBER = (250, 178, 62)
TEAL = (32, 196, 188)
CYAN = (140, 240, 235)
MAGENTA = (196, 52, 96)

HERE = os.path.dirname(os.path.abspath(__file__))


def font(size):
    for path in (os.path.join(HERE, "patch-font.ttf"),
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, size * S)
    return ImageFont.load_default(size=size * S)


def paste_masked(img, overlay, mask):
    alpha = overlay.split()[3].point(lambda a: a)
    from PIL import ImageChops
    overlay.putalpha(ImageChops.multiply(alpha, mask))
    img.alpha_composite(overlay)


def circle(d, cx, cy, r, **kw):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], **kw)


def star(d, cx, cy, r, fill, rot=-math.pi / 2):
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r * 0.45
        a = rot + i * math.pi / 5
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    d.polygon(pts, fill=fill)


def arc_text(img, text, radius, center_deg, size, fill, flip=False, tracking=1.0):
    """Place letters along a circular arc, each rotated tangentially."""
    f = font(size)
    widths = []
    for ch in text:
        box = f.getbbox(ch if ch != " " else "N")
        widths.append((box[2] - box[0]) * tracking)
    total = sum(widths)
    span = total / radius  # radians
    direction = -1 if flip else 1
    angle = math.radians(center_deg) - direction * span / 2
    for ch, w in zip(text, widths):
        step = w / radius
        a = angle + direction * step / 2
        if ch != " ":
            tile = Image.new("RGBA", (int(size * 2.2 * S), int(size * 2.2 * S)), (0, 0, 0, 0))
            td = ImageDraw.Draw(tile)
            td.text((tile.width / 2, tile.height / 2), ch, font=f, fill=fill,
                    anchor="mm")
            rot = -math.degrees(a) - 90
            if flip:
                rot += 180
            tile = tile.rotate(rot, resample=Image.BICUBIC, expand=False)
            x = CX + radius * math.cos(a)
            y = CY + radius * math.sin(a)
            img.alpha_composite(tile, (int(x - tile.width / 2), int(y - tile.height / 2)))
        angle += direction * step


def main():
    img = Image.new("RGBA", (W, W), NAVY + (255,))
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(2084)

    # --- backdrop: stars + halftone corners on deep navy ---
    for _ in range(260):
        x, y = rng.uniform(0, W), rng.uniform(0, W)
        r = rng.uniform(1.2, 3.4) * S
        a = rng.randint(60, 200)
        circle(d, x, y, r, fill=(220, 232, 255, a))
    for gx in range(9):
        for gy in range(9):
            for (ox, oy) in ((0, 0), (W, 0), (0, W), (W, W)):
                x = ox + (gx * 34 + 26) * S * (1 if ox == 0 else -1)
                y = oy + (gy * 34 + 26) * S * (1 if oy == 0 else -1)
                r = max(1.5, 7 - (gx + gy) * 0.55) * S
                circle(d, x, y, r, fill=(52, 84, 160, 120))

    # --- patch body: stitched edge, orange ring, teal pinstripe ---
    R = 472 * S
    circle(d, CX, CY + 10 * S, R, fill=(4, 6, 20, 160))          # drop shadow
    circle(d, CX, CY, R, fill=CREAM)
    circle(d, CX, CY, R - 14 * S, fill=ORANGE)
    circle(d, CX, CY, R - 30 * S, fill=DEEP)
    # stitch dashes just inside the cream edge
    for i in range(72):
        a = i * 2 * math.pi / 72
        r1, r2 = R - 8 * S, R - 8 * S
        x, y = CX + r1 * math.cos(a), CY + r1 * math.sin(a)
        dx, dy = -math.sin(a), math.cos(a)
        d.line([x - dx * 9 * S, y - dy * 9 * S, x + dx * 9 * S, y + dy * 9 * S],
               fill=INK, width=4 * S)

    # inner field clipped to a circle: retro horizon bands + stars
    field = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    fd = ImageDraw.Draw(field)
    fr = R - 30 * S
    bands = [(MAGENTA, 0.62), (ORANGE, 0.70), (AMBER, 0.78), (TEAL, 0.86)]
    for col, frac in bands:
        y = CY + fr * (frac * 2 - 1) - 26 * S
        fd.rectangle([CX - fr, y, CX + fr, y + 15 * S], fill=col + (255,))
    for _ in range(150):
        x = CX + rng.uniform(-fr, fr)
        y = CY + rng.uniform(-fr, fr * 0.55)
        if (x - CX) ** 2 + (y - CY) ** 2 < (fr - 8 * S) ** 2:
            r = rng.uniform(1.4, 3.6) * S
            circle(fd, x, y, r, fill=(235, 242, 255, rng.randint(120, 255)))
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).ellipse([CX - fr, CY - fr, CX + fr, CY + fr], fill=255)
    paste_masked(img, field, mask)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([CX - fr, CY - fr, CX + fr, CY + fr], outline=TEAL, width=5 * S)

    # --- crescent moon, upper left, cradling a star ---
    mx, my, mr = CX - 258 * S, CY - 132 * S, 108 * S
    circle(d, mx, my, mr, fill=AMBER)
    circle(d, mx + 58 * S, my - 34 * S, mr - 16 * S, fill=DEEP)
    star(d, mx + 96 * S, my - 66 * S, 30 * S, CREAM)
    star(d, CX + 268 * S, CY - 252 * S, 20 * S, TEAL)
    star(d, CX + 322 * S, CY - 118 * S, 13 * S, CREAM)
    star(d, CX - 330 * S, CY + 38 * S, 15 * S, TEAL)

    # --- orbit ring sweeping around the operator ---
    orbit = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    od = ImageDraw.Draw(orbit)
    od.ellipse([CX - 356 * S, CY - 150 * S, CX + 356 * S, CY + 210 * S],
               outline=TEAL + (255,), width=9 * S)
    orbit = orbit.rotate(16, resample=Image.BICUBIC, center=(CX, CY))
    img.alpha_composite(orbit)
    d = ImageDraw.Draw(img, "RGBA")

    # --- the operator: bold dome-helmet robot silhouette ---
    hx, hy = CX + 26 * S, CY - 34 * S
    # shoulders / flight suit
    d.pieslice([hx - 238 * S, hy + 96 * S, hx + 238 * S, hy + 430 * S],
               180, 360, fill=INK)
    d.pieslice([hx - 238 * S, hy + 96 * S, hx + 238 * S, hy + 430 * S],
               180, 360, outline=CREAM, width=10 * S)
    # chest console with status lights
    d.rounded_rectangle([hx - 96 * S, hy + 196 * S, hx + 96 * S, hy + 286 * S],
                        radius=22 * S, fill=DEEP, outline=TEAL, width=6 * S)
    for i, col in enumerate((ORANGE, AMBER, TEAL)):
        circle(d, hx - 52 * S + i * 52 * S, hy + 228 * S, 15 * S, fill=col)
    d.rounded_rectangle([hx - 62 * S, hy + 256 * S, hx + 62 * S, hy + 272 * S],
                        radius=8 * S, fill=CYAN)
    # collar ring
    d.rounded_rectangle([hx - 128 * S, hy + 138 * S, hx + 128 * S, hy + 196 * S],
                        radius=28 * S, fill=ORANGE, outline=INK, width=6 * S)
    # helmet dome
    d.pieslice([hx - 196 * S, hy - 252 * S, hx + 196 * S, hy + 196 * S],
               180, 360, fill=CREAM)
    d.rectangle([hx - 196 * S, hy - 28 * S, hx + 196 * S, hy + 150 * S], fill=CREAM)
    d.rounded_rectangle([hx - 196 * S, hy - 30 * S, hx + 196 * S, hy + 168 * S],
                        radius=70 * S, outline=INK, width=10 * S)
    # helmet stripe, retro racing style
    stripe = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stripe)
    sd.rectangle([hx - 34 * S, hy - 258 * S, hx + 34 * S, hy - 118 * S], fill=ORANGE)
    sd.rectangle([hx - 34 * S, hy - 258 * S, hx - 12 * S, hy - 118 * S], fill=MAGENTA)
    smask = Image.new("L", (W, W), 0)
    smd = ImageDraw.Draw(smask)
    smd.pieslice([hx - 196 * S, hy - 252 * S, hx + 196 * S, hy + 196 * S],
                 180, 360, fill=255)
    smd.rectangle([hx - 196 * S, hy - 28 * S, hx + 196 * S, hy + 150 * S], fill=255)
    paste_masked(img, stripe, smask)
    d = ImageDraw.Draw(img, "RGBA")
    # ear cups / comms headset
    for sgn in (-1, 1):
        ex = hx + sgn * 196 * S
        d.rounded_rectangle([ex - 34 * S, hy - 6 * S, ex + 34 * S, hy + 118 * S],
                            radius=30 * S, fill=ORANGE, outline=INK, width=8 * S)
        circle(d, ex, hy + 56 * S, 17 * S, fill=INK)
        circle(d, ex, hy + 56 * S, 8 * S, fill=TEAL)
    # antenna with beacon star
    d.line([hx + 132 * S, hy - 184 * S, hx + 168 * S, hy - 250 * S],
           fill=CREAM, width=11 * S)
    star(d, hx + 174 * S, hy - 264 * S, 26 * S, AMBER)
    star(d, hx + 174 * S, hy - 264 * S, 11 * S, ORANGE)
    # visor: deep glass, two glowing eyes, calm scan line
    d.rounded_rectangle([hx - 148 * S, hy - 118 * S, hx + 148 * S, hy + 84 * S],
                        radius=88 * S, fill=INK, outline=TEAL, width=7 * S)
    for sgn in (-1, 1):
        ex = hx + sgn * 66 * S
        d.rounded_rectangle([ex - 30 * S, hy - 52 * S, ex + 30 * S, hy + 6 * S],
                            radius=28 * S, fill=CYAN)
        circle(d, ex + 10 * S, hy - 36 * S, 8 * S, fill=(255, 255, 255))
    d.rounded_rectangle([hx - 44 * S, hy + 34 * S, hx + 44 * S, hy + 50 * S],
                        radius=8 * S, fill=TEAL)
    # visor sheen
    sheen = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    shd = ImageDraw.Draw(sheen)
    shd.polygon([(hx - 128 * S, hy - 96 * S), (hx - 58 * S, hy - 96 * S),
                 (hx - 118 * S, hy + 62 * S), (hx - 150 * S, hy + 62 * S)],
                fill=(255, 255, 255, 46))
    vmask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(vmask).rounded_rectangle(
        [hx - 148 * S, hy - 118 * S, hx + 148 * S, hy + 84 * S], radius=88 * S, fill=255)
    paste_masked(img, sheen, vmask)
    d = ImageDraw.Draw(img, "RGBA")

    # satellite riding the orbit, lower right
    sx, sy = CX + 332 * S, CY + 104 * S
    d.line([sx - 58 * S, sy + 26 * S, sx + 58 * S, sy - 26 * S], fill=CREAM, width=8 * S)
    for sgn in (-1, 1):
        px, py = sx + sgn * 62 * S, sy - sgn * 28 * S
        d.rounded_rectangle([px - 34 * S, py - 20 * S, px + 34 * S, py + 20 * S],
                            radius=8 * S, fill=TEAL, outline=INK, width=5 * S)
    circle(d, sx, sy, 24 * S, fill=AMBER, outline=INK, width=6 * S)
    circle(d, sx, sy, 9 * S, fill=ORANGE)

    # --- lettering: arc top and bottom, ribbon in the middle-low field ---
    arc_text(img, "NIGHT SHIFT", 392 * S, -90, 74, CREAM)
    arc_text(img, "OPERATOR", 398 * S, 90, 68, CREAM, flip=True)
    d = ImageDraw.Draw(img, "RGBA")
    for sgn in (-1, 1):
        star(d, CX + sgn * 392 * S, CY, 26 * S, AMBER)
    # ribbon banner
    by = CY + 292 * S
    for sgn in (-1, 1):
        d.polygon([(CX + sgn * 196 * S, by - 34 * S), (CX + sgn * 282 * S, by - 52 * S),
                   (CX + sgn * 258 * S, by), (CX + sgn * 282 * S, by + 52 * S),
                   (CX + sgn * 196 * S, by + 34 * S)], fill=MAGENTA, outline=INK, width=6 * S)
    d.rounded_rectangle([CX - 212 * S, by - 44 * S, CX + 212 * S, by + 44 * S],
                        radius=16 * S, fill=ORANGE, outline=INK, width=7 * S)
    d.text((CX, by - 2 * S), "AI ON WATCH", font=font(52), fill=INK, anchor="mm")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    final = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    final.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
