# Draws part names over the exploded render of the leg.
# Usage: python label.py render.png render.json out.jpg
# Text positions are given for a 2400 px wide render made with FILL=0.70 and scale with the image.
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
png, js, out = sys.argv[1:4]
B = json.load(open(js)); im = Image.open(png).convert("RGBA"); W, H = im.size
bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg; d = ImageDraw.Draw(im)
k = W / 2400.0
def font(name, size):
    for p in (os.path.expanduser("~/.fonts/%s.ttf" % name), "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try: return ImageFont.truetype(p, int(size * k))
        except OSError: pass
fb = font("Roboto-Medium", 30); fs = font("Roboto-Regular", 23); ft = font("Roboto-Medium", 40)
INK = (25, 25, 28); SUB = (105, 108, 115); LINE = (150, 153, 160); ACC = (214, 150, 0)
def box(names):
    bs = [B[n] for n in names]; return [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)]
# parts, title, subtitle, anchor inside the part box (fx, fy), text position (x, y of the top), alignment
L = [
 (["servo_abduction_body", "servo_abduction_spline"], "M01 · hip servo", "FL_Shoulder · swings the leg sideways", (0.55, 0.08), (470, 128), "c"),
 (["hip_shell"], "Hip housing", "holds servos M01 and M02", (0.40, 0.04), (722, 38), "c"),
 (["hip_ring"], "Hip ring", "", (0.50, 0.04), (950, 150), "c"),
 (["thigh_inner"], "Thigh, inner half", "takes the M02 horn", (0.45, 0.02), (1083, 38), "c"),
 (["pulley_top"], "Drive pulley", "on the M03 shaft", (0.45, 0.04), (1215, 128), "c"),
 (["belt"], "Timing belt", "M03 turns the knee through it", (0.75, 0.02), (1500, 128), "c"),
 (["thigh_outer"], "Thigh, outer half", "M03 sits inside", (0.60, 0.03), (1800, 128), "c"),
 (["thigh_cover"], "Thigh cover", "", (0.50, 0.04), (2000, 330), "c"),
 (["servo_thigh_body", "servo_thigh_spline"], "M02 · thigh servo", "FL_Elbow · swings the thigh", (0.50, 0.97), (760, 470), "c"),
 (["servo_thigh_horn"], "Servo horn", "bolts M02 to the thigh", (0.50, 0.90), (960, 552), "r"),
 (["pulley_knee"], "Knee pulley", "fixed to the shin", (0.20, 0.70), (900, 648), "r"),
 (["shin_a", "shin_b"], "Shin, two halves", "", (0.10, 0.93), (900, 958), "r"),
 (["foot"], "Foot", "cast silicone", (1.0, 0.50), (1380, 1018), "l"),
 (["servo_knee_body", "servo_knee_spline"], "M03 · knee servo", "FL_Wrist · bends the knee", (0.50, 0.97), (1730, 700), "c"),
]
lw = max(1, round(2 * k))
for parts, title, sub, (fx, fy), (x, y), al in L:
    b = box(parts); ax = b[0] + (b[2] - b[0]) * fx; ay = b[1] + (b[3] - b[1]) * fy
    x *= k; y *= k
    tw = max(d.textlength(title, font=fb), d.textlength(sub, font=fs) if sub else 0); th = (36 + (30 if sub else 0)) * k
    x0 = x - tw / 2 if al == "c" else (x - tw if al == "r" else x); x1 = x0 + tw; y1 = y + th
    g = 10 * k
    if ay < y: end = (min(max(ax, x0), x1), y - g)                 # text below the part
    elif ay > y1: end = (min(max(ax, x0), x1), y1 + g)             # text above the part
    elif ax > x1: end = (x1 + g, min(max(ay, y), y1))              # text to the left
    else: end = (x0 - g, min(max(ay, y), y1))
    d.line([(ax, ay), end], fill=LINE, width=lw)
    r = 5 * k; d.ellipse([ax - r, ay - r, ax + r, ay + r], fill=ACC)
    for txt, f, col, dy in ((title, fb, INK, 0), (sub, fs, SUB, 36 * k)):
        if not txt: continue
        w = d.textlength(txt, font=f); tx = x - w / 2 if al == "c" else (x - w if al == "r" else x)
        d.text((tx, y + dy), txt, font=f, fill=col)
d.text((90 * k, H - 150 * k), "Front-left leg", font=ft, fill=INK)
d.text((90 * k, H - 98 * k), "OpenQuad v4 leg · three DS3218MG servos · knee driven by a belt", font=fs, fill=SUB)
im.convert("RGB").save(out, quality=92)
