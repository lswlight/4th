"""블렌더 장면 도우미. 장면 파일에서 `from kit import *` 로 쓴다. 보기: assets/bars.py"""
import bpy, math, os, sys, shutil, subprocess, tempfile, time
from mathutils import Vector
def start(frames=60, fps=30, floor=(.02, .035, .09), sky=(.05, .08, .2)):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.frame_end = frames; s.render.fps = fps
    s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True; s.world.node_tree.nodes['Background'].inputs[0].default_value = (*sky, 1)
    if floor: bpy.ops.mesh.primitive_plane_add(size=3000); bpy.context.object.data.materials.append(mat(floor, .6))
    return s
def mat(rgb, rough=.4, metal=0, glow=0):
    """rgb 는 0~1. glow 를 주면 스스로 빛난다(글자에 0.6쯤)."""
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF'].inputs
    b['Base Color'].default_value = (*rgb, 1); b['Roughness'].default_value = rough; b['Metallic'].default_value = metal
    if glow: b['Emission Color'].default_value = (*rgb, 1); b['Emission Strength'].default_value = glow
    return m
def round_edges(o, w=.05): b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = 4; return o
def box(loc, size, m): bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = size; o.data.materials.append(m); return round_edges(o)
def cyl(loc, r, h, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=96, rotation=[math.radians(x) for x in rot]); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth_by_angle(); return o
def text(t, loc, size=.6, m=None, face_cam=True):
    """한글 글자. 두께를 얇게 해야 읽힌다. face_cam 이면 늘 카메라를 본다(camera() 를 먼저 부른다)."""
    bpy.ops.object.text_add(location=loc, rotation=(math.radians(90), 0, 0)); o = bpy.context.object; d = o.data; d.body = t; d.font = bpy.data.fonts.load(os.environ['KFONT'], check_existing=True)
    d.size = size; d.align_x = 'CENTER'; d.extrude = size * .02; d.materials.append(m or mat((1, 1, 1), glow=.8))
    if face_cam: o.rotation_euler = (0, 0, 0); c = o.constraints.new('COPY_ROTATION'); c.target = bpy.context.scene.camera
    return o
def light(loc, power=700, size=4, at=(0, 0, 1)):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = power; l.size = size; o = bpy.data.objects.new('l', l); o.location = loc; bpy.context.collection.objects.link(o); o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def camera(path, at=(0, 0, 1.5), lens=40):
    """path = {프레임: (x, y, z)}. 늘 at 을 바라본다."""
    s = bpy.context.scene; c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); t = bpy.data.objects.new('t', None); t.location = at
    s.collection.objects.link(c); s.collection.objects.link(t); s.camera = c; c.data.lens = lens; k = c.constraints.new('TRACK_TO'); k.target = t
    for f, p in path.items(): c.location = p; c.keyframe_insert('location', frame=f)
    return c
def key(o, frame, **kw):
    for a, v in kw.items(): setattr(o, a, v); o.keyframe_insert(a, frame=frame)
def finish():
    s = bpy.context.scene; r = s.render; q = os.environ.get('Q', 'mid'); w, h, n = {'low': (640, 360, 4), 'mid': (1280, 720, 8), 'high': (1920, 1080, 16)}[q]
    if os.environ.get('TALL'): w, h = h, w
    r.resolution_x, r.resolution_y = w, h; r.engine = 'CYCLES'; s.cycles.samples = n; s.cycles.use_denoising = True; r.use_persistent_data = True; r.image_settings.file_format = 'PNG'; a = time.time()
    if sys.argv[1] == 'still': s.frame_set(int(sys.argv[2])); r.filepath = out = os.path.abspath(sys.argv[3]); bpy.ops.render.render(write_still=True)
    else:
        out = os.path.abspath(sys.argv[2]); d = tempfile.mkdtemp(); r.filepath = d + '/'; bpy.ops.render.render(animation=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(r.fps), '-start_number', str(s.frame_start), '-i', d + '/%04d.png', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True); shutil.rmtree(d)
    print(f'{out}  {w}x{h}  {time.time() - a:.0f}초 걸림')
def physics(o, moving=True, mass=1, bounce=.3, friction=.6, shape='CONVEX_HULL'):
    """물체가 떨어지고 부딪치게 한다. 바닥·벽은 moving=False. 크기는 먼저 정하고 부른다."""
    s = bpy.context.scene
    if not s.rigidbody_world: bpy.ops.rigidbody.world_add(); s.rigidbody_world.point_cache.frame_end = s.frame_end; s.rigidbody_world.substeps_per_frame = 20
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.rigidbody.object_add(type='ACTIVE' if moving else 'PASSIVE'); r = o.rigid_body; r.mass = mass; r.restitution = bounce; r.friction = friction; r.collision_shape = shape if moving else 'BOX'; r.use_margin = True; r.collision_margin = .005; return o
def bake():
    """물리 계산을 미리 하고 결과를 프레임마다 움직임으로 굳힌다. finish() 바로 앞에 부른다.
    굳히지 않으면 mp4 로 뽑을 때 물체가 공중에서 멈춘다."""
    s = bpy.context.scene; F = range(s.frame_start, s.frame_end + 1); O = [o for o in s.objects if o.rigid_body and o.rigid_body.type == 'ACTIVE']; M = []
    for f in F: s.frame_set(f); g = bpy.context.evaluated_depsgraph_get(); M.append([o.evaluated_get(g).matrix_world.copy() for o in O])
    bpy.ops.rigidbody.world_remove()
    for i, o in enumerate(O):
        o.rotation_mode = 'QUATERNION'; q = None
        for f, m in zip(F, M):
            r = m[i].to_quaternion(); q and r.make_compatible(q); q = r; o.location = m[i].to_translation(); o.rotation_quaternion = r
            o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
