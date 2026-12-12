# Whole robot, assembled or exploded.
# Still:      blender -b --factory-startup --python robot.py -- <explode 0..1> <out.png> [w h samples]
# Animation:  ANIM=<frames dir> blender -b --factory-startup --python robot.py -- 1 x [w h samples]
import bpy, sys, os, math, json, numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leg, scene
a = sys.argv[sys.argv.index("--") + 1:]
F = float(a[0]); OUT = a[1]; W = int(a[2]) if len(a) > 2 else 1600; H = int(a[3]) if len(a) > 3 else 1000; SPP = int(a[4]) if len(a) > 4 else 128
AZ = float(os.environ.get("AZ", "-78")); EL = float(os.environ.get("EL", "40")); LEGX = float(os.environ.get("LEGX", "0.22"))
leg.clear(); P = {}
MY = np.diag([1.0, -1, 1, 1])
# hip joints of the four legs in the body frame, mm (yellow_spot.urdf.xacro); right legs are the left ones mirrored
for name, x, side in (("fl_", 181, 1), ("bl_", -89, 1), ("fr_", 181, -1), ("br_", -89, -1)):
    Mw = leg.T(x, 38 * side, 30) @ (MY if side < 0 else np.eye(4))
    L, _ = leg.build(name, Mw, do_clear=False)
    out = np.array([230.0 if x > 0 else -230.0, 480.0 * side, 0.0])
    for o in L.values(): o["exp"] = [float(v) for v in (np.array(o["exp"]) * LEGX + out)]
    P.update(L)
def body(fname, base):
    parts = leg.loose(leg.load(leg.SIM + fname)); res = []
    for i, o in enumerate(parts):
        if len(o.data.polygons) < 60: bpy.data.objects.remove(o); continue
        leg.bake(o, leg.RZ); v = leg.verts(o); o.name = "%s_%d" % (base, i); res.append((o, v.min(0), v.max(0)))
    return res
DRY = os.environ.get("DRY")
for fname, base in (("MAINBODY.stl", "main"), ("front_plate_v2.stl", "frontplate"), ("back_plate_v2.stl", "backplate"), ("front_cover_v2.stl", "frontcover"),
                    ("back_cover_v2.stl", "backcover"), ("platform_left_side_v2_rescaled.stl", "platl"), ("platform_right_side_v2_rescaled.stl", "platr")):
    for o, mn, mx in body(fname, base):
        if DRY: print("BODY %-14s tris %6d min %7.1f %7.1f %7.1f max %7.1f %7.1f %7.1f" % (o.name, len(o.data.polygons), *mn, *mx))
        c = (mn + mx) / 2; kind = "print"; e = (0, 0, 0)
        if base == "main":
            kind = "cover"
            if mx[2] - mn[2] < 15: kind = "print"                # electronics tray, stays in place
            elif mx[2] > 80: e = (0, 0, 360)                    # handle
            elif c[2] > 40: e = (0, 0, 210)                     # top cover
            else: e = (45 if c[0] > 0 else -45, 0, -330)        # bottom cover, front and rear halves
        elif base == "frontplate": e = (150 if c[0] < 140 else 235, 0, 0)
        elif base == "backplate": e = (-150 if c[0] > -140 else -235, 0, 0)
        elif base == "frontcover": kind = "cover" if (mx[1] - mn[1]) > 60 else "print"; e = (400, 0, 0)
        elif base == "backcover": kind = "cover"; e = (-400, 0, 0)
        o["kind"] = kind; o["exp"] = [float(x) for x in e]; P[o.name] = o
if DRY: sys.exit(0)
objs = list(P.values()); scene.finish(objs, scene.materials())
ext = scene.corners(objs, True); emn, emx = scene.bounds(ext); asm = scene.corners(objs, False); amn, amx = scene.bounds(asm)
sc, cam = scene.setup(W, H, SPP, emn.z - 8, (emn + emx) / 2, float(os.environ.get("K", "1")))
FILL = float(os.environ.get("FILL", "0.9"))
ANIM = os.environ.get("ANIM")
if not ANIM:
    for o in objs: o.location = Vector(o["exp"]) * F
    pts, ctr = (ext, (emn + emx) / 2) if F > 0.5 else (asm, (amn + amx) / 2)
    if F <= 0.5: AZ, EL = float(os.environ.get("AZ0", "-52")), float(os.environ.get("EL0", "22"))
    scene.place(cam, ctr, AZ, EL, *scene.fit(sc, cam, pts, ctr, AZ, EL, FILL)); bpy.context.view_layer.update()
    json.dump(scene.boxes(sc, cam, P, W, H), open(os.path.splitext(OUT)[0] + ".json", "w"))
    sc.render.filepath = OUT; bpy.ops.render.render(write_still=True); print("DONE", OUT)
else:
    FPS = 24; HOLD, JOIN, TURN = 1.0, 4.5, 3.5; AZ2 = float(os.environ.get("AZ2", "-52")); EL2 = float(os.environ.get("EL2", "22"))
    if os.environ.get("CHECK"): print("CHECK slow", scene.fit(sc, cam, ext, (emn + emx) / 2, AZ, EL, FILL), "fast", scene.fit_fast(sc, cam, ext, (emn + emx) / 2, AZ, EL, FILL))
    order = sorted(P, key=lambda n: Vector(P[n]["exp"]).length); rank = {n: i / (len(order) - 1) for i, n in enumerate(order)}
    total = int((HOLD + JOIN + TURN) * FPS); os.makedirs(ANIM, exist_ok=True)
    only = [int(x) for x in os.environ["ONLY"].split(",")] if os.environ.get("ONLY") else None
    for f in range(total):
        fp = os.path.join(ANIM, "f%04d.png" % f)
        if (only and f not in only) or os.path.exists(fp): continue
        t = f / FPS; j = min(max((t - HOLD) / JOIN, 0), 1); r = scene.ease(min(max((t - HOLD - JOIN) / TURN, 0), 1)); c = scene.ease(j)
        for n, o in P.items(): o.location = Vector(o["exp"]) * (1 - scene.ease((j - 0.55 * rank[n]) / 0.45))
        # frame whatever is on screen right now, so the parts still flying in are never cut off
        cur = [Vector(c) + o.location for o in objs for c in o.bound_box]; cmn, cmx = scene.bounds(cur); k = scene.ease((j + r) / 2)
        az, el = AZ + (AZ2 - AZ) * k, EL + (EL2 - EL) * k
        scene.place(cam, (cmn + cmx) / 2, az, el, *scene.fit_fast(sc, cam, cur, (cmn + cmx) / 2, az, el, FILL + (0.8 - FILL) * c))
        sc.render.filepath = fp; bpy.ops.render.render(write_still=True)
    print("DONE", total, "frames")
