"""Post-process renders: white-background copy, title block, labels/legend for arrow and CG/CB views."""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
def font(sz, bold=False):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(f):
            return ImageFont.truetype(f, sz)
    return ImageFont.load_default()

def finish(src, dst, title, sub, legend=None):
    im = Image.open(src).convert("RGBA")
    W, H = im.size
    # fit the model below the title band and above the footer (uniform scale, so still orthographic)
    bx0, by0, bx1, by1 = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    top, bot, mx = 118, H - 52, 40
    s = min(1.0, (W - 2 * mx) / (bx1 - bx0), (bot - top) / (by1 - by0))
    crop = im.crop((bx0, by0, bx1, by1))
    if s < 1.0:
        crop = crop.resize((round((bx1 - bx0) * s), round((by1 - by0) * s)), Image.LANCZOS)
    ox = (W - crop.width) // 2
    oy = top + (bot - top - crop.height) // 2 if s < 1.0 else min(max(by0, top), bot - crop.height)
    if s == 1.0:
        ox = bx0
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    bg.alpha_composite(crop, (ox, oy))
    tf = lambda x, y: (ox + (x - bx0) * s, oy + (y - by0) * s)
    d = ImageDraw.Draw(bg)
    d.text((40, 30), title, fill=(25, 30, 38), font=font(34, True))
    d.text((40, 76), sub, fill=(90, 96, 104), font=font(20))
    d.text((W - 40, H - 34), "NEER-1 · AUV-IITB CAD Challenge 2026 · orthographic · units mm", fill=(120, 126, 134), font=font(16), anchor="rs")
    lp = src + ".labels.json"
    if os.path.exists(lp):
        placed = []
        for k, (x, y) in json.load(open(lp)).items():
            x, y = tf(x, y)
            while any(abs(x - px) < 46 and abs(y - py) < 24 for px, py in placed):
                y += 26
            placed.append((x, y))
            col = (20, 20, 20) if k in ("CG",) else (29, 158, 117) if k == "CB" else (25, 30, 38)
            d.text((x, y), k, fill=col, font=font(22, True), anchor="mm", stroke_width=4, stroke_fill=(255, 255, 255))
    if legend:
        y = H - 34 - 30 * len(legend)
        for col, txt in legend:
            d.rectangle((40, y + 4, 64, y + 20), fill=col)
            d.text((74, y + 12), txt, fill=(40, 44, 50), font=font(18), anchor="lm")
            y += 30
    bg.convert("RGB").save(dst, quality=95)

if __name__ == "__main__":
    a = sys.argv
    leg = None
    if "--arrows" in a:
        leg = [((29, 158, 117), "Force on vehicle for +1 (forward-prop) command"), ((216, 90, 48), "Reverse command"),
               ((47, 127, 209), "CW propeller (FL, RR, VFL, VRR)"), ((240, 180, 41), "CCW propeller (FR, RL, VFR, VRL)")]
    if "--cgcb" in a:
        leg = [((20, 20, 20), "CG (black/white)"), ((29, 158, 117), "CB (green)")]
    finish(a[1], a[2], a[3], a[4], leg)
