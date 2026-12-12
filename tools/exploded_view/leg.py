# Builds the front-left v4 leg from the repo STLs, every part in its mounted position.
import bpy, os, math, numpy as np
from mathutils import Vector, Matrix
R = os.environ.get("YR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")) + "/OpenQuad_V2/"
V4 = R + "robot_parts/R_legs_v4/"; UNI = R + "robot_parts/universel/"; SIM = R + "yellow_ros/src/mini_ros/yellow_stl/"

def clear():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)

def load(path):
    bpy.ops.wm.stl_import(filepath=path); return bpy.context.selected_objects[0]

def verts(o):
    a = np.empty(len(o.data.vertices) * 3, dtype=np.float32); o.data.vertices.foreach_get("co", a); return a.reshape(-1, 3)

def bake(o, M):
    """Apply a 4x4 numpy matrix to the mesh data itself."""
    v = verts(o); v = v @ M[:3, :3].T + M[:3, 3]
    o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
    if np.linalg.det(M[:3, :3]) < 0: o.data.flip_normals()
    o.data.update(); return o

def loose(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=0.001)
    bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
    return sorted(bpy.context.selected_objects, key=lambda q: -len(q.data.polygons))

def T(x, y, z):
    M = np.eye(4); M[:3, 3] = (x, y, z); return M
RZ = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], float)   # mesh frame -> link frame (yaw -90 deg)
MX = np.diag([-1.0, 1, 1, 1])
# link origins in the hip frame, mm, from yellow_spot.urdf.xacro (joints at zero)
O_UP = T(-57, 30, -12); O_LOW = T(-57, 58.5, -131); O_FOOT = T(-60, 58.5, -258)

def shin_fit():
    """Angle that takes the v4 shin (stored bent) to the straight pose of the simulation mesh."""
    a = load(V4 + "R_leg_1-2.stl"); v = verts(a) - np.array([18.0, 2.9, 118.05]); bpy.data.objects.remove(a)
    best = None
    for d in np.arange(-180, 180, 0.25):
        t = math.radians(d); y = v[:, 1] * math.cos(t) - v[:, 2] * math.sin(t); z = v[:, 1] * math.sin(t) + v[:, 2] * math.cos(t)
        e = abs(y.min() + 19.5) + abs(y.max() - 15.2) + abs(z.min() + 139.9) + abs(z.max() - 15.2)
        if best is None or e < best[0]: best = (e, d)
    return best

# explosion of each part in the leg frame, mm: x forward, y outward from the body, z up
EXP = {
 "servo_abduction_body": (80, 0, 0), "servo_abduction_spline": (80, 0, 0), "servo_abduction_horn": (105, 0, 0),
 "hip_shell": (0, 0, 0), "servo_thigh_body": (0, 60, 0), "servo_thigh_spline": (0, 60, 0), "hip_ring": (0, 100, 0), "servo_thigh_horn": (0, 125, 0),
 "thigh_inner": (0, 165, 0), "shin_a": (0, 205, 0), "pulley_knee": (0, 232, 0), "pulley_top": (0, 232, 0), "belt": (0, 258, 0), "shin_b": (0, 285, 0),
 "foot": (0, 245, -55), "servo_knee_horn": (0, 312, 0), "thigh_outer": (0, 345, 0), "servo_knee_body": (0, 430, 0), "servo_knee_spline": (0, 430, 0), "thigh_cover": (0, 500, 0),
}

def belt_mesh():
    """Timing belt around the two pulleys. It is not a part in the repo; it is drawn from the pulley positions."""
    c1 = (-57.0, -12.0); c2 = (-57.0, -131.0); r = 12.5; th = 1.5; y0, y1 = 55.5, 61.5
    def loop(rad):
        pts = []
        for i in range(0, 49): t = math.pi * i / 48; pts.append((c1[0] + rad * math.cos(t), c1[1] + rad * math.sin(t)))
        for i in range(0, 49): t = math.pi + math.pi * i / 48; pts.append((c2[0] + rad * math.cos(t), c2[1] + rad * math.sin(t)))
        return pts
    o, i = loop(r + th), loop(r); n = len(o); vs = []; fs = []
    for k in range(n): vs += [(o[k][0], y0, o[k][1]), (o[k][0], y1, o[k][1]), (i[k][0], y1, i[k][1]), (i[k][0], y0, i[k][1])]
    for k in range(n):
        b = 4 * k; c = 4 * ((k + 1) % n)
        for j in range(4): fs.append((b + j, c + j, c + (j + 1) % 4, b + (j + 1) % 4))
    m = bpy.data.meshes.new("belt"); m.from_pydata(vs, [], fs); m.update()
    ob = bpy.data.objects.new("belt", m); bpy.context.scene.collection.objects.link(ob); return ob

def build(prefix="", Mw=None, do_clear=True):
    """Builds one leg. Mw places the leg frame (hip joint) in the world; a mirrored Mw gives a right leg."""
    if do_clear: clear()
    if Mw is None: Mw = np.eye(4)
    P = {}
    def put(name, o, M, group, kind):
        bake(o, Mw @ M); o.name = prefix + name; o["group"] = group; o["kind"] = kind
        o["exp"] = [float(x) for x in Mw[:3, :3] @ np.array(EXP[name], float)]; P[prefix + name] = o
    # hip link: shell, ring, two servos
    L = loose(load(SIM + "LEFT_HIP.stl"))
    names = {23648: "hip_shell", 3600: "hip_ring"}
    servo_parts = [o for o in L if len(o.data.polygons) in (1572, 322, 248)]
    for o in L:
        n = len(o.data.polygons)
        if n in names: put(names[n], o, RZ, "hip", "print")
    # the hip holds two servos: tell them apart by how they lie
    bodies = [o for o in servo_parts if len(o.data.polygons) == 1572]
    small = [o for o in servo_parts if len(o.data.polygons) != 1572]
    for b in bodies:
        ext = verts(b).max(0) - verts(b).min(0)
        tag = "abduction" if ext[0] < 30 else "thigh"          # abduction servo is the one lying along the body
        put("servo_%s_body" % tag, b, RZ, "hip", "servo")
    for s in small:
        c = verts(s).mean(0); k = "spline" if len(s.data.polygons) == 322 else "horn"
        tag = "abduction" if abs(c[0]) < 12 else "thigh"
        put("servo_%s_%s" % (tag, k), s, RZ, "hip", k)
    # upper leg link: everything but the merged shell comes from the simulation mesh
    L = loose(load(SIM + "LEFT_UPPER_LEG.stl")); M = O_UP @ RZ
    for o in L:
        n = len(o.data.polygons)
        nm = {28042: ("pulley_top", "print"), 11394: ("thigh_cover", "print"), 1572: ("servo_knee_body", "servo"), 322: ("servo_knee_spline", "spline"), 248: ("servo_knee_horn", "horn")}.get(n)
        if nm: put(nm[0], o, M, "thigh", nm[1])
        else: bpy.data.objects.remove(o)
    V2U = T(-10.5, -3.0, -237.1) @ MX                         # v4 file frame -> left upper-leg mesh frame
    put("thigh_outer", load(V4 + "R_shoulder_1-2.stl"), M @ V2U, "thigh", "print")
    put("thigh_inner", load(V4 + "R_shoulder_2-2.stl"), M @ V2U, "thigh", "print")
    # lower leg link
    e, d = shin_fit(); t = math.radians(d)
    RX = np.array([[1, 0, 0, 0], [0, math.cos(t), -math.sin(t), 0], [0, math.sin(t), math.cos(t), 0], [0, 0, 0, 1]])
    V2L = RX @ MX @ T(-18.0, -2.9, -118.05); M = O_LOW @ RZ
    put("shin_a", load(V4 + "R_leg_1-2.stl"), M @ V2L, "shin", "print")
    put("shin_b", load(V4 + "R_leg_2-2.stl"), M @ V2L, "shin", "print")
    L = loose(load(SIM + "LEFT_LOWER_LEG.stl"))
    for o in L:
        if len(o.data.polygons) == 27412: put("pulley_knee", o, M, "shin", "print")
        else: bpy.data.objects.remove(o)
    put("foot", load(SIM + "FOOT.stl"), O_FOOT @ RZ, "shin", "foot")
    put("belt", belt_mesh(), np.eye(4), "thigh", "belt")
    return P, (e, d)

if __name__ == "__main__":
    P, fit = build()
    print("FIT err %.2f mm angle %.2f" % fit)
    for n, o in sorted(P.items()):
        v = verts(o); print("PART %-22s %-6s min %7.1f %7.1f %7.1f max %7.1f %7.1f %7.1f" % (n, o["group"], *v.min(0), *v.max(0)))
