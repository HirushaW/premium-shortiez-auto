"""Blender side: meshes in, materials, light, render."""
import bpy, numpy as np, math, time, sys
from mathutils import Vector, Matrix, Quaternion
def reset(w=1080, h=1920, spp=32, pct=100):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; c = s.cycles
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.seed = 7; c.use_light_tree = True; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 2; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'
    s.view_settings.exposure = .75
    wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (.010, .014, .024, 1)
    return s
def obj(name, v, f, mat, col=None, smooth=True, parent=None):
    me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); f = np.asarray(f, np.int32); n = f.shape[1]
    me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, n)); me.update(calc_edges=True); me.validate()
    if col is not None: a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[col, np.ones(len(col))].astype(np.float32).ravel())
    me.polygons.foreach_set('use_smooth', [bool(smooth)] * len(f))
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); me.materials.append(mat); o.parent = parent; return o
class Mat:
    def __init__(s, name, color=None, rough=.6, sss=0, metal=0, attr=False):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.n, s.l = s.m.node_tree.nodes, s.m.node_tree.links; s.b = s.n['Principled BSDF']; s.b.inputs['Roughness'].default_value = rough; s.b.inputs['Metallic'].default_value = metal; s.h = None
        if color: s.b.inputs['Base Color'].default_value = (*color, 1)
        s.col = None
        if attr: a = s.n.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; s.col = a.outputs[0]; s.l.new(s.col, s.b.inputs['Base Color'])
        if sss: s.b.inputs['Subsurface Weight'].default_value = sss; s.b.inputs['Subsurface Radius'].default_value = (.10, .035, .018); s.b.inputs['Subsurface Scale'].default_value = 1
        s.tc = s.n.new('ShaderNodeTexCoord')
    def noise(s, scale, detail=4, rough=.55, dist=0, kind='ShaderNodeTexNoise', stretch=None):
        t = s.n.new(kind); t.inputs['Scale'].default_value = scale
        if kind == 'ShaderNodeTexNoise': t.inputs['Detail'].default_value = min(detail, 5); t.inputs['Roughness'].default_value = rough; t.inputs['Distortion'].default_value = dist
        src = s.tc.outputs['Object']
        if stretch: mp = s.n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; s.l.new(src, mp.inputs[0]); src = mp.outputs[0]
        s.l.new(src, t.inputs['Vector']); return t.outputs['Fac'] if 'Fac' in t.outputs else t.outputs[0]
    def bump(s, sock, strength, dist=.02):
        b = s.n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = strength; b.inputs['Distance'].default_value = dist; s.l.new(sock, b.inputs['Height'])
        if s.h: s.l.new(s.h, b.inputs['Normal'])
        s.h = b.outputs[0]; s.l.new(s.h, s.b.inputs['Normal']); return s
    def ramp(s, sock, stops):
        r = s.n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = (*c, 1) if len(c) == 3 else c
        s.l.new(sock, r.inputs[0]); return r.outputs[0]
    def mul(s, sock, amt=1):   # multiply the colour by a ramp
        x = s.n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = amt
        if s.col: s.l.new(s.col, x.inputs[6])
        else: x.inputs[6].default_value = s.b.inputs['Base Color'].default_value
        s.l.new(sock, x.inputs[7]); s.col = x.outputs[2]; s.l.new(s.col, s.b.inputs['Base Color']); return s
    def color(s, sock): s.col = sock; s.l.new(sock, s.b.inputs['Base Color']); return s
    def rough(s, sock): s.l.new(sock, s.b.inputs['Roughness']); return s
def skin_mat():
    m = Mat('skin', rough=.52, sss=.35, attr=True); m.b.inputs['Specular IOR Level'].default_value = .38
    m.mul(m.ramp(m.noise(5, 5), [(.3, (.80, .74, .72)), (.7, (1.12, 1.06, 1.04))])); m.rough(m.ramp(m.noise(9, 3), [(.3, (.42,) * 3), (.7, (.66,) * 3)]))
    m.bump(m.noise(3.2, 3), .30, .05); m.bump(m.noise(42, 3, .7), .30, .012); m.bump(m.noise(110, 2), .22, .006); return m.m   # thumb-pressed, then pores
def cloth_mat(name, color, weave=46, wear=.6):
    m = Mat(name, color, rough=.95); m.b.inputs['Sheen Weight'].default_value = .35; m.b.inputs['Sheen Roughness'].default_value = .5
    m.mul(m.ramp(m.noise(2.2, 6, .65), [(.30, (.45, .40, .36)), (.62, (1.1, 1.08, 1.05))]), wear); m.mul(m.ramp(m.noise(30, 4, .7), [(.35, (.72,) * 3), (.65, (1.12,) * 3)]), .7)
    m.bump(m.noise(2.6, 3), .5, .08)
    for st in ((1, .12, .12), (.12, .12, 1)): m.bump(m.noise(weave, 2, .6, stretch=st), .35, .014)
    m.bump(m.noise(130, 2), .35, .008); return m.m
def ico(r=1, sub=4):
    import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=r); v = np.array([q.co[:] for q in b.verts]); f = np.array([[l.index for l in q.verts] for q in b.faces]); b.free(); return v, f
def look(o, at): o.rotation_euler = (Vector(at) - o.location).to_track_quat('-Z', 'Y').to_euler()
def cam(p, at, lens=50, f=None, focus=None, roll=0):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); o.location = p; look(o, at); o.rotation_euler.rotate_axis('Z', roll); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; bpy.context.scene.camera = o
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = (Vector(focus or at) - o.location).length
    return o
def light(kind, p, at=None, e=100, col=(1, 1, 1), size=1, spot=None, blend=.6):
    l = bpy.data.lights.new('l', kind); o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o); o.location = p; l.energy = e; l.color = col
    if kind == 'AREA': l.size = size
    else: l.shadow_soft_size = size
    if spot: l.spot_size = math.radians(spot); l.spot_blend = blend
    if at: look(o, at)
    return o
def eye(e, r, gaze, par, iris=(.10, .16, .14), blood=.5):
    """Eyeball with a painted iris, wet cornea; gaze = (left-right, up-down) in degrees"""
    v, f = ico(1, 5); v = v / np.linalg.norm(v, axis=1)[:, None]; a = np.degrees(np.arccos(np.clip(-v[:, 1], -1, 1))); th = np.arctan2(v[:, 2], v[:, 0])
    ang = np.abs(np.sin(th * 13 + np.sin(th * 7))); c = np.tile(np.array([.70, .62, .53]), (len(v), 1)); red = np.clip((a - 35) / 45, 0, 1)[:, None] * blood; c = c * (1 - red) + np.array([.55, .20, .14]) * red
    ir = (a < 27)[:, None]; c = np.where(ir, np.array(iris) * (.55 + .8 * ang[:, None] * (a[:, None] / 27)), c); c = np.where(((a < 28.5) & (a > 24.5))[:, None], np.array(iris) * .25, c); c = np.where((a < 12)[:, None], .003, c)
    m = Mat('eye', rough=.18, attr=True); m.b.inputs['Coat Weight'].default_value = 1; m.b.inputs['Coat Roughness'].default_value = .03; m.b.inputs['Subsurface Weight'].default_value = .1; m.b.inputs['Subsurface Radius'].default_value = (.05, .02, .01)
    v = v * (1 + .035 * np.exp(-(a / 22) ** 4))[:, None]; o = obj('eye', v * r, f, m.m, c, parent=par); o.location = e; o.rotation_euler = (math.radians(gaze[1]), 0, math.radians(gaze[0])); return o
def roots(v, f, mask, n, seed=1):
    """n random points on the surface where mask(points) holds: positions and normals"""
    r = np.random.RandomState(seed); m = mask(v); g = f[m[f].all(1)]; a = np.linalg.norm(np.cross(v[g[:, 1]] - v[g[:, 0]], v[g[:, 2]] - v[g[:, 0]]), axis=1); g = g[r.choice(len(g), n, p=a / a.sum())]; u = r.rand(n, 2); u = np.where(u.sum(1)[:, None] > 1, 1 - u, u)
    N = normals(v, f); w = np.c_[1 - u.sum(1), u]; return (v[g] * w[..., None]).sum(1), (N[g] * w[..., None]).sum(1)
def bristles(pn, L, R, mat, par, bend=.4, seed=1, grav=(0, 0, -.6), var=.25):
    """Short hairs as thin bent cones, one mesh"""
    p, d = pn; r = np.random.RandomState(seed); n = len(p); g = np.array(grav); g = np.broadcast_to(g, (n, 3)); d = d + r.normal(0, var, (n, 3)) + g * bend; d /= np.linalg.norm(d, axis=1)[:, None]; l = L * r.uniform(.6, 1.3, n)[:, None]; p = p - d * .01
    t = np.cross(d, r.normal(0, 1, (n, 3))); t /= np.linalg.norm(t, axis=1)[:, None]; b = np.cross(d, t); mid = p + d * l * .55; tip = p + d * l + g * l * .35; V = []
    for c, w in ((p, 1), (mid, .8)):
        for x in (0, 2.094, 4.189): V.append(c + R * w * (t * math.cos(x) + b * math.sin(x)))
    V.append(tip); V = np.stack(V, 1).reshape(-1, 3); T = np.array([(a, (a + 1) % 3, 3 + (a + 1) % 3) for a in range(3)] + [(a, 3 + (a + 1) % 3, 3 + a) for a in range(3)] + [(3 + a, 3 + (a + 1) % 3, 6) for a in range(3)])
    return obj('hair', V, (T[None] + np.arange(n)[:, None, None] * 7).reshape(-1, 3), mat, parent=par)
def normals(v, f):
    a = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); n = np.zeros_like(v)
    for i in range(3): np.add.at(n, f[:, i], a)
    return n / (np.linalg.norm(n, axis=1)[:, None] + 1e-9)
def render(path, q=92):
    s = bpy.context.scene; s.render.image_settings.file_format = 'JPEG' if path.endswith('jpg') else 'PNG'; s.render.image_settings.quality = q; s.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True); print('%s %.0fs' % (path, time.time() - t), flush=True)
