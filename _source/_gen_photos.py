# -*- coding: utf-8 -*-
"""Illustrated scene per trek, written as a real JPG so nothing 404s offline."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter
from _gen_data import TREKS

W, H, SS = 1600, 1000, 2          # output size, supersample factor
OUT = "assets/img"

def lerp(a, b, t): return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))
def mix(c, d, t):  return lerp(c, d, t)

SCENES = {
 # sky top/bottom, sun(x%,y%,r%,colour), ridge colours far->near,
 # peaks = summits cut into ridge layers 1 and 2 as (x%, y%, slope)
 "kuari-pass": dict(
   sky=((138,170,186),(232,220,198)), sun=(.74,.20,.062,(246,201,138)),
   ridges=[(176,194,196),(126,152,150),(74,110,104),(40,74,68),(22,48,42)],
   peaks=[[(.30,.20,2.9),(.62,.26,3.3)],[(.46,.33,3.1)]],
   snow=True, seed=11, fg="pines"),
 "pangarchulla-peak": dict(
   sky=((54,92,132),(186,204,214)), sun=(.22,.16,.05,(255,236,196)),
   ridges=[(188,204,214),(140,164,180),(92,120,138),(52,78,92),(26,44,54)],
   peaks=[[(.55,.13,2.4),(.24,.25,3.4)],[(.72,.30,2.8)]],
   snow=True, seed=23, fg="rocks"),
 "valley-of-flowers": dict(
   sky=((158,178,170),(226,228,206)), sun=(.70,.17,.055,(250,240,206)),
   ridges=[(170,186,170),(126,150,124),(86,118,84),(56,90,58),(38,68,42)],
   peaks=[[(.68,.22,3.2),(.33,.29,3.6)],[(.52,.36,3.4)]],
   snow=True, seed=37, fg="meadow"),
 "satopanth-tal": dict(
   sky=((96,134,150),(214,218,206)), sun=(.20,.18,.05,(252,230,190)),
   ridges=[(186,198,200),(140,158,162),(96,118,122),(58,80,84),(34,52,56)],
   peaks=[[(.42,.15,2.5),(.70,.24,3.0)],[(.26,.32,3.2)]],
   snow=True, seed=53, fg="lake"),
 "dronagiri": dict(
   sky=((112,128,152),(246,214,168)), sun=(.78,.22,.07,(250,186,112)),
   ridges=[(178,174,176),(136,128,130),(96,88,88),(60,56,56),(34,36,34)],
   peaks=[[(.38,.12,2.2),(.66,.23,2.9)],[(.80,.31,3.0)]],
   snow=True, seed=71, fg="pines"),
 "niti-valley": dict(
   sky=((104,142,172),(228,214,186)), sun=(.72,.19,.058,(250,226,176)),
   ridges=[(188,178,160),(154,138,116),(120,102,80),(88,72,54),(62,50,38)],
   peaks=[[(.25,.26,3.6),(.60,.30,3.8)],[(.78,.37,3.6)]],
   snow=False, seed=89, fg="scrub"),
}

def ridgeline(width, base, amp, rough, rnd, n=8, peaks=()):
    """Midpoint displacement, then sharp summits cut in over the top."""
    pts = [base + rnd.uniform(-amp, amp) for _ in range(2)]
    for _ in range(n):
        new, a = [], amp
        for i in range(len(pts) - 1):
            new.append(pts[i])
            new.append((pts[i] + pts[i + 1]) / 2 + rnd.uniform(-a, a))
        new.append(pts[-1])
        pts, amp = new, amp * rough
    xs = [i * (width - 1) / (len(pts) - 1) for i in range(len(pts))]
    ys = list(pts)
    for ax, py, slope in peaks:          # pointwise min with a triangle = a real summit
        for i, x in enumerate(xs):
            ys[i] = min(ys[i], py + abs(x - ax) * slope)
    return list(zip(xs, ys))

def draw_scene(slug, cfg):
    rnd = random.Random(cfg["seed"])
    w, h = W * SS, H * SS
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    top, bot = cfg["sky"]
    for y in range(h):                                  # sky gradient
        d.line([(0, y), (w, y)], fill=lerp(top, bot, (y / h) ** 0.85))
    sx, sy, sr, sc = cfg["sun"]                         # sun with a soft halo
    cx, cy, r = sx * w, sy * h, sr * w
    halo = Image.new("RGB", (w, h), (0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([cx - r * 3.4, cy - r * 3.4, cx + r * 3.4, cy + r * 3.4], fill=tuple(c // 3 for c in sc))
    halo = halo.filter(ImageFilter.GaussianBlur(r * 1.1))
    im = Image.blend(im, Image.blend(im, Image.new("RGB", (w, h), sc), 0.5), 0.0)
    im = Image.composite(Image.new("RGB", (w, h), sc), im,
                         halo.convert("L").point(lambda v: min(255, int(v * 1.5))))
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=sc)

    layers = cfg["ridges"]
    n = len(layers)
    for i, col in enumerate(layers):
        t = i / (n - 1)
        base = h * (0.40 + 0.125 * i)
        amp = h * (0.17 - 0.024 * i)
        peaks = []
        if i in (1, 2):                   # two dominant summits in the mid distance
            for px, dy, sl in cfg["peaks"][i - 1]:
                peaks.append((px * w, h * dy, sl))
        pts = ridgeline(w, base, amp, 0.46, rnd, peaks=peaks)
        poly = [(x, y) for x, y in pts] + [(w, h), (0, h)]
        d.polygon(poly, fill=col)
        if cfg["snow"] and peaks:                        # a real cap on each summit
            sn = mix(col, (252, 252, 250), 0.80)
            for ax, ay, sl in peaks:
                ax = ax if ax > 1 else ax                # already in px from the loop above
                depth = h * 0.075
                half = depth / sl
                jag = [(ax + half, ay + depth)]
                steps = 7
                for k in range(steps, -1, -1):
                    jx = ax - half + (2 * half) * k / steps
                    jy = ay + depth - (depth * 0.30 if k % 2 else 0)
                    jag.append((jx, jy))
                d.polygon([(ax, ay)] + jag, fill=sn)
        if i < n - 1:                                    # atmospheric haze, softened
            band = int(h * 0.17)
            yb = int(min(p[1] for p in pts))
            mask = Image.new("L", (w, h), 0)
            mk = ImageDraw.Draw(mask)
            for k in range(band):
                mk.line([(0, yb + k), (w, yb + k)], fill=int(96 * (1 - k / band) ** 1.6 * (1 - t * .45)))
            mask = mask.filter(ImageFilter.GaussianBlur(h * 0.022))
            im = Image.composite(Image.new("RGB", (w, h), mix(bot, (255, 255, 255), .45)), im, mask)
            d = ImageDraw.Draw(im)

    near = layers[-1]
    fg = cfg["fg"]
    if fg == "lake":
        ly = int(h * 0.82)
        d.polygon([(0, ly), (w, ly - h * 0.02), (w, h), (0, h)], fill=mix(near, (120, 170, 168), .55))
        for k in range(26):                              # a few still-water bands
            yy = ly + int((h - ly) * (k / 26) ** 1.4)
            d.line([(w * rnd.uniform(0, .5), yy), (w * rnd.uniform(.5, 1), yy)],
                   fill=mix(near, (190, 220, 214), .35), width=int(2 * SS))
    elif fg == "meadow":
        my = int(h * 0.80)
        d.polygon([(0, my), (w, my - h * 0.015), (w, h), (0, h)], fill=mix(near, (96, 140, 70), .6))
        for _ in range(900):                             # flower specks
            fx, fy = rnd.uniform(0, w), rnd.uniform(my, h)
            rr = int(SS * rnd.uniform(1.6, 4.2) * (0.4 + (fy - my) / (h - my)))
            col = rnd.choice([(236, 226, 180), (226, 158, 190), (200, 180, 230), (244, 206, 120)])
            d.ellipse([fx - rr, fy - rr, fx + rr, fy + rr], fill=col)
    elif fg == "pines":
        for _ in range(42):
            px = rnd.uniform(-0.02, 1.02) * w
            ph = h * rnd.uniform(0.09, 0.19)
            pw = ph * 0.34
            py = h * rnd.uniform(0.93, 1.03)
            d.polygon([(px, py - ph), (px + pw, py), (px - pw, py)], fill=mix(near, (0, 0, 0), .45))
    elif fg == "rocks":
        for _ in range(30):
            px, py = rnd.uniform(0, w), h * rnd.uniform(0.9, 1.02)
            rr = h * rnd.uniform(0.02, 0.06)
            d.polygon([(px - rr, py), (px - rr * .4, py - rr * .9),
                       (px + rr * .5, py - rr * .7), (px + rr, py)], fill=mix(near, (0, 0, 0), .4))
    elif fg == "scrub":
        for _ in range(240):
            px, py = rnd.uniform(0, w), h * rnd.uniform(0.86, 1.0)
            rr = h * rnd.uniform(0.004, 0.013)
            d.ellipse([px - rr * 1.6, py - rr, px + rr * 1.6, py + rr], fill=mix(near, (0, 0, 0), .3))

    im = im.resize((W, H), Image.LANCZOS)
    im.save(os.path.join(OUT, slug + ".jpg"), quality=78, optimize=True, progressive=True)
    return os.path.getsize(os.path.join(OUT, slug + ".jpg"))

os.makedirs(OUT, exist_ok=True)
total = 0
for t in TREKS:
    n = draw_scene(t["slug"], SCENES[t["slug"]])
    total += n
    print("%-20s %6d bytes" % (t["slug"] + ".jpg", n))
print("total", round(total / 1024), "KB")
