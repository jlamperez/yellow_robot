# Shared scene set-up for the exploded-view renders: materials, smoothing, camera framing, lights, render settings.
import bpy, os, math, bmesh
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

def mat(name, col, rough, metal=0.0, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if coat: b.inputs["Coat Weight"].default_value = coat
    return m

def materials():
    return {"print": mat("pla_black", (0.028, 0.028, 0.032), 0.42), "cover": mat("pla_yellow", (0.94, 0.66, 0.02), 0.38, 0.0, 0.15),
            "servo": mat("servo_case", (0.012, 0.012, 0.014), 0.3, 0.0, 0.3), "spline": mat("brass", (0.83, 0.62, 0.28), 0.3, 1.0),
            "horn": mat("aluminium", (0.80, 0.81, 0.83), 0.28, 1.0), "foot": mat("silicone_yellow", (0.93, 0.66, 0.03), 0.55),
            "belt": mat("rubber", (0.015, 0.015, 0.015), 0.75)}

def finish(objs, M):
    """Material, merged vertices and smooth shading for every part."""
    for o in objs:
        o.data.materials.clear(); o.data.materials.append(M[o["kind"]])
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.002); bm.to_mesh(o.data); bm.free()
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        try: bpy.ops.object.shade_auto_smooth(angle=math.radians(32))
        except Exception as e: print("SMOOTH", e)

def corners(objs, exploded):
    return [Vector(c) + (Vector(o["exp"]) if exploded else Vector()) for o in objs for c in o.bound_box]

def bounds(pts):
    return Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)])

def setup(W, H, spp, floor_z, centre, K=1.0):
    sc = bpy.context.scene
    bpy.ops.mesh.primitive_plane_add(size=12000, location=(centre.x, centre.y, floor_z)); bpy.context.object.is_shadow_catcher = True
    sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.render.film_transparent = True; sc.render.use_persistent_data = True
    try:
        pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
        for d in pr.devices: d.use = d.type == 'OPTIX'
        sc.cycles.device = 'GPU'
    except Exception as e: print("GPUERR", e)
    sc.render.resolution_x = W; sc.render.resolution_y = H; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.30
    def light(name, loc, size, power, col=(1, 1, 1)):
        L = bpy.data.lights.new(name, 'AREA'); L.size = size; L.energy = power; L.color = col
        o = bpy.data.objects.new(name, L); sc.collection.objects.link(o); o.location = centre + Vector(loc); o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    light("key", (900, 300, 900), 700, 7e6 * K); light("fill", (500, -900, 300), 900, 2.5e6 * K, (0.92, 0.95, 1)); light("rim", (-700, 700, 600), 600, 6e6 * K); light("top", (0, 0, 1200), 1200, 3e6 * K)
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.lens = 90; cam.data.sensor_width = 36; cam.data.clip_start = 10; cam.data.clip_end = 40000
    return sc, cam

def direction(az, el):
    return Vector((math.cos(math.radians(az)) * math.cos(math.radians(el)), math.sin(math.radians(az)) * math.cos(math.radians(el)), math.sin(math.radians(el))))

def fit(sc, cam, points, centre, az, el, fill=0.9):
    """Camera distance and lens shift that frame the given points."""
    d = direction(az, el); cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); cam.data.shift_x = cam.data.shift_y = 0; dist = 1500.0
    for it in range(40):
        cam.location = centre + d * dist; bpy.context.view_layer.update()
        uv = [world_to_camera_view(sc, cam, p) for p in points]
        u0, u1 = min(p.x for p in uv), max(p.x for p in uv); v0, v1 = min(p.y for p in uv), max(p.y for p in uv)
        cam.data.shift_x += ((u0 + u1) / 2 - 0.5) * 0.5; cam.data.shift_y += ((v0 + v1) / 2 - 0.5) * 0.5
        dist *= 1 + (max(u1 - u0, v1 - v0) / fill - 1) * 0.6
    return dist, cam.data.shift_x, cam.data.shift_y

def fit_fast(sc, cam, points, centre, az, el, fill=0.9):
    """Same result as fit(), computed directly from the camera geometry: no scene updates, so it is cheap enough to run every frame."""
    import numpy as np
    d = np.array(direction(az, el)); f = -d; right = np.cross(f, (0, 0, 1)); right /= np.linalg.norm(right); up = np.cross(right, f)
    P = np.array([tuple(p) for p in points]); c = np.array(centre); a = cam.data.lens / cam.data.sensor_width
    asp = sc.render.resolution_x / sc.render.resolution_y; dist = 1500.0
    for it in range(60):
        v = P - (c + d * dist); z = v @ f; u = 0.5 + a * (v @ right) / z; w = 0.5 + a * asp * (v @ up) / z
        size = max(u.max() - u.min(), w.max() - w.min()); dist *= 1 + (size / fill - 1) * 0.6
    return dist, (u.max() + u.min()) / 2 - 0.5, ((w.max() + w.min()) / 2 - 0.5) / asp

def place(cam, centre, az, el, dist, sx, sy):
    d = direction(az, el); cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); cam.location = centre + d * dist; cam.data.shift_x = sx; cam.data.shift_y = sy

def boxes(sc, cam, P, W, H):
    out = {}
    for n, o in P.items():
        uv = [world_to_camera_view(sc, cam, o.matrix_world @ Vector(c)) for c in o.bound_box]
        out[n] = [min(p.x for p in uv) * W, (1 - max(p.y for p in uv)) * H, max(p.x for p in uv) * W, (1 - min(p.y for p in uv)) * H]
    return out

ease = lambda t: 0 if t <= 0 else 1 if t >= 1 else t * t * (3 - 2 * t)
