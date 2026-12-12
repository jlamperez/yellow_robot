# One leg (front left), assembled or exploded.
# Still:      blender -b --factory-startup --python render.py -- <explode 0..1> <out.png> [w h samples]
# Animation:  ANIM=<frames dir> blender -b --factory-startup --python render.py -- 1 x [w h samples]
# Environment: AZ, EL camera angles; FILL share of the frame used; FRAME=assembled frames the assembled leg.
import bpy, sys, os, json
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leg, scene
a = sys.argv[sys.argv.index("--") + 1:]
F = float(a[0]); OUT = a[1]; W = int(a[2]) if len(a) > 2 else 1600; H = int(a[3]) if len(a) > 3 else 800; SPP = int(a[4]) if len(a) > 4 else 128
AZ = float(os.environ.get("AZ", "38")); EL = float(os.environ.get("EL", "20")); FILL = float(os.environ.get("FILL", "0.90"))
P, _ = leg.build(); objs = list(P.values()); scene.finish(objs, scene.materials())
ext = scene.corners(objs, True); emn, emx = scene.bounds(ext); ectr = (emn + emx) / 2
asm = scene.corners(objs, False); amn, amx = scene.bounds(asm); actr = (amn + amx) / 2
sc, cam = scene.setup(W, H, SPP, emn.z - 6, ectr, float(os.environ.get("K", "1")))
ANIM = os.environ.get("ANIM")
if not ANIM:
    for o in objs: o.location = Vector(o["exp"]) * F
    pts, ctr = (asm, actr) if os.environ.get("FRAME") == "assembled" else (ext, ectr)
    scene.place(cam, ctr, AZ, EL, *scene.fit(sc, cam, pts, ctr, AZ, EL, FILL)); bpy.context.view_layer.update()
    json.dump(scene.boxes(sc, cam, P, W, H), open(os.path.splitext(OUT)[0] + ".json", "w"))
    sc.render.filepath = OUT; bpy.ops.render.render(write_still=True); print("DONE", OUT)
else:
    # exploded hold, parts come together one after another, then a slow turn around the assembled leg
    FPS = 24; HOLD, JOIN, TURN = 1.0, 4.0, 3.0; AZ2 = float(os.environ.get("AZ2", "80"))
    e = scene.fit(sc, cam, ext, ectr, AZ, EL, FILL); a2 = scene.fit(sc, cam, asm, actr, AZ, EL, 0.80)
    order = sorted(P, key=lambda n: Vector(P[n]["exp"]).length); rank = {n: i / (len(order) - 1) for i, n in enumerate(order)}
    total = int((HOLD + JOIN + TURN) * FPS); os.makedirs(ANIM, exist_ok=True)
    for f in range(total):
        fp = os.path.join(ANIM, "f%04d.png" % f)
        if os.path.exists(fp): continue
        t = f / FPS; j = min(max((t - HOLD) / JOIN, 0), 1); r = scene.ease(min(max((t - HOLD - JOIN) / TURN, 0), 1)); c = scene.ease(j)
        for n, o in P.items(): o.location = Vector(o["exp"]) * (1 - scene.ease((j - 0.55 * rank[n]) / 0.45))
        scene.place(cam, ectr.lerp(actr, c), AZ + (AZ2 - AZ) * r, EL, e[0] + (a2[0] - e[0]) * c, e[1] + (a2[1] - e[1]) * c, e[2] + (a2[2] - e[2]) * c)
        sc.render.filepath = fp; bpy.ops.render.render(write_still=True)
    print("DONE", total, "frames")
