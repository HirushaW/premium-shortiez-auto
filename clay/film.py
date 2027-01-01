"""What every clay film shares: small movement helpers and the picture loop. A shot has d = (from, to) in plan seconds, set(root) once, act(root, u, t) for each picture."""
import os, sys
from pit import *
ss = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, (x - a) / (b - a)))); lerp = lambda a, b, t: a + (b - a) * t; V3 = lambda a, b, t: tuple(lerp(np.array(a, float), np.array(b, float), t))
F = P.face; M = lambda a, b, t: P.mix(F(a) if isinstance(a, str) else a, F(b) if isinstance(b, str) else b, t)
def blink(p, u, at): k = max([1 - abs(u - a) / .13 for a in at] + [0]); q = dict(p); q['lid_up'] = p['lid_up'] * (1 - k); q['lid_lo'] = p['lid_lo'] * (1 - .5 * k); return q
FIST = dict(curl=(.62, .66, .70, .74), thumb=.75); GRIP = dict(curl=(.70, .72, .74, .78), thumb=.95); OPEN = dict(curl=(.10, .06, .10, .16), thumb=.1, spread=.16); REST = dict(curl=(.25, .3, .36, .42), thumb=.35)
def turn(a, b, t): return a.to_quaternion().slerp(b.to_quaternion(), min(1, max(0, t))).to_matrix()
def grip(a, b, t):
    d = dict(curl=(.3, .3, .35, .4), thumb=.3, spread=.12, dirt=.8); a, b = {**d, **a}, {**d, **b}; return {k: tuple(lerp(p, q, t) for p, q in zip(a[k], b[k])) if k == 'curl' else lerp(a[k], b[k], t) for k in d}
def plant(p, a, dy=0, dz=0):
    """Where a foot is, seen from a body that leans a degrees forward: the foot stays on the ground"""
    a = math.radians(a); y, z = p[1] - dy, p[2] - dz; return (p[0], y * math.cos(a) + z * math.sin(a), -y * math.sin(a) + z * math.cos(a))
def flick(t): return 1 + .10 * math.sin(t * 11) + .07 * math.sin(t * 23 + 1)
def oil(p, seed):   # the picture painted over in oil; the same strokes all through a shot, so that only what moves is painted anew
    import cv2; from oil import paint; im = cv2.imread(p)[..., ::-1]; cv2.imwrite(p, paint(im, seed=seed + 1, sc=im.shape[1] / 864)[..., ::-1], [1, 95])
def neonshot(p):   # the picture as glowing lines (neon.py) or as a woodblock print (wood.py): needs the shapes behind the picture, not only its colours
    mn = sys.modules['__main__']; W_ = getattr(mn, 'WOOD', 0); import neon, wood; s = bpy.context.scene; vl = s.view_layers[0]; vl.use_pass_normal = vl.use_pass_diffuse_color = vl.use_pass_z = vl.use_pass_emit = True; vl.use_pass_material_index = bool(W_); [setattr(m, 'pass_index', 1 if m.name.startswith('skin') else 2 if m.name.startswith(('hair', 'lock', 'reed', 'tail')) else 3 if m.name.startswith('leafy') else 4 if m.name.startswith(('fltuft', 'flbits', 'tuft', 'bits', 'grain')) else 5 if m.name.startswith(('froth', 'berg', 'snow', 'ice')) else 0) for m in bpy.data.materials]; i = s.render.image_settings; i.media_type = 'MULTI_LAYER_IMAGE'; i.file_format = 'OPEN_EXR_MULTILAYER'; i.color_depth = '16'; i.exr_codec = 'ZIPS'; s.render.filepath = q = p + '.exr'; bpy.ops.render.render(write_still=True); (wood if W_ else neon).file(q, p, **(dict(getattr(mn, 'WOODKW', {}), **getattr(mn, 'KW', {})) if W_ else getattr(mn, 'NEONKW', {}))); os.remove(q); print(p, '0s', flush=True)
def folkshot(p):   # the picture as embroidery (folk.py): threads lie in the shapes' own coordinates, or along the mesh attribute 'thr' (across, along, -500)
    import folk, zlib; mn = sys.modules['__main__']; s = bpy.context.scene; vl = s.view_layers[0]; vl.use_pass_normal = vl.use_pass_diffuse_color = vl.use_pass_z = vl.use_pass_emit = vl.use_pass_material_index = vl.use_pass_object_index = True
    if 'thr' not in vl.aovs: a = vl.aovs.add(); a.name = 'thr'; a.type = 'COLOR'
    for o in s.objects:
        if o.type == 'MESH': o.pass_index = 1 + zlib.crc32(o.name.split('.')[0].encode()) % 997
        if o.type == 'MESH' and 'thr' not in o.data.attributes and len(o.data.vertices):   # rows of stitches across the height; across the short side of flat things
            v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); D = v.max(0) - v.min(0); i = int(np.argmin(D)); w = .35 * math.sin(o.pass_index * 2.399); x, y, z = v.T
            if D[i] < .25 * np.sort(D)[1] and D.max() < 30: j, k = [q for q in range(3) if q != i]; j, k = (j, k) if D[j] < D[k] else (k, j); u, l = v[:, j] + .12 * v[:, k], v[:, k]
            else: u, l = z * math.cos(w) + (x + .35 * y) * math.sin(w), x * math.cos(w) + .8 * y - z * math.sin(w)
            q = o.data.attributes.new('thr', 'FLOAT_COLOR', 'POINT'); q.data.foreach_set('color', np.stack([u, l, 0 * u - 500, 0 * u + 1], 1).ravel())
    for m in bpy.data.materials:
        if not m.node_tree or 'aov_thr' in m.node_tree.nodes: continue
        n = m.node_tree.nodes; a = n.new('ShaderNodeOutputAOV'); a.name = 'aov_thr'; a.aov_name = 'thr'
        q = n.new('ShaderNodeAttribute'); q.attribute_name = 'thr'; m.node_tree.links.new(q.outputs['Color'], a.inputs['Color'])
        m.pass_index = 1 if m.name.startswith('skin') else 2 if m.name.startswith(('hair', 'lock', 'tail')) else 0
    i = s.render.image_settings; i.media_type = 'MULTI_LAYER_IMAGE'; i.file_format = 'OPEN_EXR_MULTILAYER'; i.color_depth = '32'; i.exr_codec = 'ZIPS'; s.render.filepath = q = p + '.exr'; bpy.ops.render.render(write_still=True); c = s.camera.data; folk.file(q, p, focal=c.lens / c.sensor_height * s.render.resolution_y / s.render.resolution_x, **dict(getattr(mn, 'KW', {}))); os.remove(q); print(p, '0s', flush=True)
def run(SHOTS, times, name, pct=100, spp=16):
    """times: list of (number for the file name, second in the shot plan)"""
    cur = None
    for n, t in times:
        if os.path.exists(name % n) and sys.argv[1] == 'film': continue
        i = max(j for j, s in enumerate(SHOTS) if t >= s.d[0] - 1e-6)
        if i != cur: MATS.clear(); reset(spp=spp, pct=pct); st = empty(); sh = SHOTS[i](); sh.set(st); cur = i; dyn = []
        for o in dyn: bpy.data.objects.remove(o)
        for b in (bpy.data.meshes, bpy.data.lights, bpy.data.cameras):
            for q in [q for q in b if q.users == 0]: b.remove(q)
        old = set(bpy.data.objects); r = empty(); sh.act(r, t - sh.d[0], t); dyn = [o for o in bpy.data.objects if o not in old]; (folkshot if getattr(sys.modules['__main__'], 'FOLK', 0) else neonshot if getattr(sys.modules['__main__'], 'NEON', 0) or getattr(sys.modules['__main__'], 'WOOD', 0) else render)(name % n)
        if getattr(sys.modules['__main__'], 'PAINT', 0) and sys.argv[1] == 'film': oil(name % n, i)
from warp import warp
def retime(here):
    """The shots are planned on plan.json; the voice may be another one (other times), and may leave words out. cuts.json = the shots that go with those words, [[from, to], ...] in plan times: they are skipped"""
    import json; a, b = (json.load(open(f'{here}/{f}.json')) for f in ('plan', 'timeline')); X, Y = warp(a, b, json.load(open(f'{here}/cuts.json')) if os.path.exists(f'{here}/cuts.json') else []); return b, lambda t: float(np.interp(t, X, Y))
def main(SHOTS, here):   # shots.py stills 1.0,2.5 out%06d.jpg pct spp   |   shots.py film <part> <parts> <folder> pct spp fps [seconds to film again, 5.4-9.5,31-33]
    if sys.argv[1] == 'stills': run(SHOTS, [(round(float(x) * 1000), float(x)) for x in sys.argv[2].split(',')], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        k, n, out, pct, spp, fps = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], *map(int, sys.argv[5:8]); tl, f = retime(here); N = round(tl['duration'] * fps); R = [tuple(map(float, q.split('-'))) for q in sys.argv[8].split(',')] if len(sys.argv) > 8 and sys.argv[8] else [(0, 1e9)]; I = [i for i in range(N) if any(a <= i / fps < b for a, b in R)]; run(SHOTS, [(i, f(i / fps)) for i in I[k::n]], out + '/f_%05d.jpg', pct, spp)
