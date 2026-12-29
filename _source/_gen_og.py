# -*- coding: utf-8 -*-
"""One 1200x630 share image per trek, drawn from that trek's own artwork."""
import glob, os, re
from PIL import Image, ImageDraw, ImageFont
from _gen_data import TREKS
from _gen_extra import EXTRA
from _gen_pages import ART, inr

DEODAR=(17,57,44); SUN=(217,123,41); SNOW=(244,241,233); DARK=(12,42,32)
OUTDIR="assets/og"

def pick(*names):
    for n in names:
        g = glob.glob('/usr/share/fonts/**/'+n, recursive=True)
        if g: return g[0]
    raise SystemExit("no font")
F_BOLD = pick('Archivo-Bold.ttf','DejaVuSans-Bold.ttf')
F_REG  = pick('Inter-Regular.ttf','DejaVuSans.ttf')

TOK = re.compile(r'([MLCZ])|(-?\d+(?:\.\d+)?)')
def parse(d):
    """SVG path with absolute M/L/C/Z -> list of points (flattened)."""
    items = [(c, n) for c, n in TOK.findall(d)]
    pts, nums, cmd, cur = [], [], None, (0.0, 0.0)
    def flush():
        nonlocal nums, cur
        if cmd == 'M' and len(nums) >= 2:
            cur = (nums[0], nums[1]); pts.append(cur)
        elif cmd == 'L':
            for k in range(0, len(nums) - 1, 2):
                cur = (nums[k], nums[k+1]); pts.append(cur)
        elif cmd == 'C':
            for k in range(0, len(nums) - 5, 6):
                p0 = cur; p1 = (nums[k], nums[k+1]); p2 = (nums[k+2], nums[k+3]); p3 = (nums[k+4], nums[k+5])
                for s in range(1, 17):
                    tt = s / 16.0; m = 1 - tt
                    pts.append((m**3*p0[0]+3*m*m*tt*p1[0]+3*m*tt*tt*p2[0]+tt**3*p3[0],
                                m**3*p0[1]+3*m*m*tt*p1[1]+3*m*tt*tt*p2[1]+tt**3*p3[1]))
                cur = p3
        nums = []
    for c, n in items:
        if c:
            if nums: flush()
            cmd = c
        else:
            nums.append(float(n))
    if nums: flush()
    return pts

RIDGE = "M 14,152 L 56,82 L 78,104 L 100,34 L 122,104 L 144,82 L 186,152 Z"
TRAIL = "M 79,146 C 74,128 82,104 95,74 L 104,74 C 106,104 102,128 117,146 Z"
R_PTS, T_PTS = parse(RIDGE), parse(TRAIL)

os.makedirs(OUTDIR, exist_ok=True)
S = 3  # supersample
for i, t in enumerate(TREKS):
    a = ART[i]
    W, H = 1200, 630
    photo = os.path.join("assets/img", t["slug"] + ".jpg")
    if os.path.exists(photo):                      # the real photograph, cropped to fill
        im = Image.open(photo).convert("RGB")
        sc = max(W / im.width, H / im.height)
        im = im.resize((max(W, int(im.width * sc)), max(H, int(im.height * sc))), Image.LANCZOS)
        left = (im.width - W) // 2
        top = int((im.height - H) * 0.42)
        im = im.crop((left, top, left + W, top + H))
    else:                                          # fall back to the illustration
        a = ART[i]
        S = 3
        im = Image.new('RGB', (W * S, H * S), DEODAR)
        d = ImageDraw.Draw(im)
        sc = max(W / 400.0, H / 300.0) * S
        ox = (W * S - 400 * sc) / 2; oy = (H * S - 300 * sc) / 2
        f = lambda p: (ox + p[0] * sc, oy + p[1] * sc)
        sx, sy, sr = a["sun"]
        c = f((sx, sy)); r = sr * sc
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=SUN)
        mid = tuple(int(a["mid"][k:k + 2], 16) for k in (1, 3, 5))
        d.polygon([f(p) for p in parse(a["back"])], fill=mid)
        d.polygon([f(p) for p in parse(a["front"])], fill=DARK)
        im = im.resize((W, H), Image.LANCZOS)
    # scrim for text contrast
    scrim = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for y in range(H):
        k = y / H
        alpha = int(248 * max(0.0, min(1.0, (k - 0.10) / 0.78)) ** 1.15)
        sd.line([(0, y), (W, y)], fill=(9, 32, 24, alpha))
    im = Image.alpha_composite(im.convert('RGBA'), scrim).convert('RGB')
    top_scrim = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ts = ImageDraw.Draw(top_scrim)
    for y in range(150):
        ts.line([(0, y), (W, y)], fill=(9, 32, 24, int(120 * (1 - y / 150) ** 1.3)))
    im = Image.alpha_composite(im.convert('RGBA'), top_scrim).convert('RGB')
    d = ImageDraw.Draw(im)
    # the TGTC mark, small, top left
    mx = 74   # photo cards: mark sits top-left over the scrim
    mf = lambda p, cx=None, cy=62, s=0.40: (mx + (p[0]-100)*s, cy + (p[1]-93)*s)
    s_ = mf((156, 58)); rr = 18*0.40
    d.ellipse([s_[0]-rr, s_[1]-rr, s_[0]+rr, s_[1]+rr], fill=SUN)
    d.polygon([mf(p) for p in R_PTS], fill=SNOW)
    d.polygon([mf(p) for p in T_PTS], fill=DEODAR)
    d.text((mx + 42, 50), "TGTC", font=ImageFont.truetype(F_BOLD, 26), fill=SNOW)
    # title (wrap to 2 lines)
    title = t["name"].upper()
    ft = ImageFont.truetype(F_BOLD, 72)
    words, lines, cur_l = title.split(), [], ""
    for w in words:
        trial = (cur_l + " " + w).strip()
        if d.textlength(trial, font=ft) > W - 120 and cur_l:
            lines.append(cur_l); cur_l = w
        else:
            cur_l = trial
    lines.append(cur_l)
    y = H - 140 - len(lines) * 78
    for ln in lines:
        d.text((60, y), ln, font=ft, fill=SNOW); y += 78
    # facts strip
    facts = "  ·  ".join([t["alt_ft"], t["days"], t["grade"], "from " + inr(EXTRA[t["slug"]]["price"])])
    d.text((60, H - 104), facts, font=ImageFont.truetype(F_REG, 27), fill=(200, 214, 204))
    d.line([(60, H - 124), (W - 60, H - 124)], fill=(70, 110, 90), width=1)
    d.text((60, H - 56), "tgtc.in  ·  Joshimath, Uttarakhand",
           font=ImageFont.truetype(F_REG, 22), fill=(150, 172, 157))
    im.save(os.path.join(OUTDIR, t["slug"] + ".jpg"), quality=84, optimize=True)
    print("og:", t["slug"], os.path.getsize(os.path.join(OUTDIR, t["slug"] + ".jpg")), "bytes")
