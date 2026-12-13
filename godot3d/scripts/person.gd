class_name Person
extends Node3D
## 程序化寫實比例角色（約 7～7.5 頭身）：曲面旋轉體身體、膠囊四肢、手套形手掌＋拇指、頭髮殼、
## 臉部用角色照片投影在曲面頭上。動作全部是程式算出來的（呼吸、重心轉移、轉頭看人、手勢 IK、走路擺手）。

const CAST := {
	"nurse_f": {"name": "林曉晴", "role": "護理師", "sex": "f", "h": 1.60, "outfit": "scrubs", "hair": "ponytail",
		"top": [0.30, 0.33, 0.46, 0.42], "pants": [0.30, 0.66, 0.46, 0.78], "inner": null, "extra": "steth",
		"fb_top": Color(0.55, 0.68, 0.85), "fb_pants": Color(0.55, 0.68, 0.85), "shoes": Color(0.93, 0.93, 0.92)},
	"nurse_m": {"name": "陳宇翔", "role": "護理師", "sex": "m", "h": 1.75, "outfit": "scrubs", "hair": "short",
		"top": [0.30, 0.33, 0.46, 0.42], "pants": [0.30, 0.66, 0.46, 0.78], "inner": null, "extra": "lanyard",
		"fb_top": Color(0.52, 0.66, 0.86), "fb_pants": Color(0.52, 0.66, 0.86), "shoes": Color(0.93, 0.93, 0.92)},
	"cg_m": {"name": "王建民", "role": "照顧服務員", "sex": "m", "h": 1.72, "outfit": "vest", "hair": "short",
		"top": [0.20, 0.28, 0.36, 0.40], "pants": [0.25, 0.62, 0.42, 0.75], "inner": [0.04, 0.19, 0.12, 0.26], "extra": "lanyard",
		"fb_top": Color(0.90, 0.52, 0.22), "fb_pants": Color(0.20, 0.21, 0.24), "fb_inner": Color(0.13, 0.17, 0.30), "shoes": Color(0.35, 0.36, 0.38)},
	"cg_f": {"name": "黃美玲", "role": "照顧服務員", "sex": "f", "h": 1.58, "outfit": "vest", "hair": "bob", "apron": [0.30, 0.47, 0.70, 0.56],
		"top": [0.22, 0.27, 0.40, 0.36], "pants": [0.30, 0.68, 0.45, 0.80], "inner": [0.04, 0.20, 0.12, 0.27], "extra": "lanyard",
		"fb_top": Color(0.90, 0.52, 0.22), "fb_pants": Color(0.14, 0.17, 0.30), "fb_inner": Color(0.12, 0.50, 0.52), "shoes": Color(0.62, 0.63, 0.64)},
	"patient_f": {"name": "張秀英", "role": "病人（張阿嬤）", "sex": "f", "h": 1.54, "outfit": "gown", "hair": "bun", "old": true,
		"top": [0.05, 0.30, 0.15, 0.40], "pants": [0.42, 0.60, 0.60, 0.70], "inner": [0.42, 0.60, 0.60, 0.70], "extra": "",
		"fb_top": Color(0.72, 0.64, 0.70), "fb_pants": Color(0.90, 0.92, 0.92), "fb_inner": Color(0.90, 0.92, 0.92), "shoes": Color(0.80, 0.74, 0.66)},
	"patient_m": {"name": "李明德", "role": "病人（李阿公）", "sex": "m", "h": 1.68, "outfit": "pajama", "hair": "grey", "old": true,
		"top": [0.25, 0.25, 0.40, 0.40], "pants": [0.25, 0.62, 0.42, 0.75], "inner": null, "extra": "",
		"fb_top": Color(0.78, 0.82, 0.88), "fb_pants": Color(0.78, 0.82, 0.88), "shoes": Color(0.30, 0.28, 0.26)},
	"family_f": {"name": "張雅婷", "role": "家屬（孫女）", "sex": "f", "h": 1.62, "outfit": "cardigan", "hair": "ponytail",
		"top": [0.05, 0.30, 0.15, 0.40], "pants": [0.28, 0.62, 0.42, 0.75], "inner": [0.44, 0.22, 0.56, 0.30], "extra": "",
		"fb_top": Color(0.80, 0.72, 0.60), "fb_pants": Color(0.35, 0.45, 0.60), "fb_inner": Color(0.93, 0.89, 0.82), "shoes": Color(0.90, 0.88, 0.84)},
	"family_m": {"name": "李俊傑", "role": "家屬（孫子）", "sex": "m", "h": 1.75, "outfit": "jacket", "hair": "fringe",
		"top": [0.05, 0.25, 0.15, 0.35], "pants": [0.25, 0.65, 0.40, 0.78], "inner": [0.42, 0.25, 0.55, 0.35], "extra": "",
		"fb_top": Color(0.20, 0.36, 0.28), "fb_pants": Color(0.30, 0.40, 0.55), "fb_inner": Color(0.42, 0.42, 0.32), "shoes": Color(0.55, 0.55, 0.55)},
}

# 骨架尺寸（男性基準，公尺；整體再依身高縮放）
const HIP_Y := 0.92
const L1 := 0.29
const L2 := 0.255
const THIGH := 0.43
const SHIN := 0.42

var code := ""
var info: Dictionary = {}
var display_name := ""
var tag_color := Color.GRAY
var female := false
var old := false
var sw := 1.0

var body: Node3D
var hips: Node3D
var spine: Node3D
var torso_mi: MeshInstance3D
var neck: Node3D
var head: Node3D
var head_mat: ShaderMaterial
var sh := {}       # side -> shoulder pivot
var el := {}       # side -> elbow pivot
var hand := {}     # side -> hand node
var grip := {}     # side -> attach point
var hip_p := {}
var knee := {}
var cur_wrist := {}
var torso_rings: Array = []

# 狀態
var t := 0.0
var lying := false
var speaking := false
var talk_env := 0.0
var gesture := ""
var gesture_t := 0.0
var gesture_target := Vector3.ZERO
var look_target := Vector3.ZERO
var has_look := false
var face_yaw := 0.0
var walking := false
var walk_to_pos := Vector3.ZERO
var walk_speed := 1.05
var walk_phase := 0.0
var walk_amt := 0.0
var lean := 0.0
var head_yaw := 0.0
var head_pitch := 0.0
var held := {}     # side -> Node3D
var seed_off := 0.0
var listen_pose := "hang"
var fever := 0.0
var nodding := false
var apron_c := Color.NAVY_BLUE

func setup(c: String, face_img: Image, front_img: Image) -> void:
	code = c
	info = CAST.get(c, CAST["cg_m"])
	display_name = info.name
	female = info.sex == "f"
	old = info.get("old", false)
	sw = 0.90 if female else 1.0
	seed_off = float(c.hash() % 1000) * 0.01
	listen_pose = "clasp" if c.begins_with("cg") or c.begins_with("nurse") else "hang"
	var top: Color = _sample(front_img, info.top, info.fb_top)
	var pants: Color = _sample(front_img, info.pants, info.fb_pants)
	var inner: Color = _sample(front_img, info.inner, info.get("fb_inner", top)) if info.inner != null else top
	top = Pal.harmonize(top)
	pants = Pal.harmonize(pants)
	inner = Pal.harmonize(inner)
	apron_c = Pal.harmonize(_sample(front_img, info.get("apron"), info.fb_pants))
	tag_color = Pal.tag_color(top if info.outfit != "pajama" else Color(0.35, 0.40, 0.62))
	var skin_c := Color(0.86, 0.70, 0.60)
	var hair_c := Color(0.12, 0.10, 0.09)
	var face_tex: Texture2D = null
	if face_img:
		skin_c = (_sample(face_img, [0.30, 0.44, 0.38, 0.52], skin_c) + _sample(face_img, [0.62, 0.44, 0.70, 0.52], skin_c)) * 0.5
		hair_c = _sample(face_img, [0.40, 0.03, 0.60, 0.08], hair_c)
		if old:
			hair_c = hair_c.lerp(Color(0.72, 0.72, 0.72), 0.25)
		else:
			hair_c = hair_c.darkened(0.15)
		var fi := face_img.duplicate() as Image
		fi.generate_mipmaps()
		face_tex = ImageTexture.create_from_image(fi)
	_build(top, pants, inner, skin_c, hair_c, face_tex)

static func _sample(img: Image, rect, fb: Color) -> Color:
	if img == null or rect == null:
		return fb
	var w := img.get_width()
	var h := img.get_height()
	var r: Array = rect
	var acc := Vector3.ZERO
	var n := 0
	var x0 := int(r[0] * w)
	var x1 := int(r[2] * w)
	var y0 := int(r[1] * h)
	var y1 := int(r[3] * h)
	var stepx := maxi(1, (x1 - x0) / 10)
	var stepy := maxi(1, (y1 - y0) / 10)
	for y in range(y0, y1, stepy):
		for x in range(x0, x1, stepx):
			var c := img.get_pixel(clampi(x, 0, w - 1), clampi(y, 0, h - 1))
			if c.a > 0.5:
				acc += Vector3(c.r, c.g, c.b)
				n += 1
	if n == 0:
		return fb
	acc /= n
	return Color(acc.x, acc.y, acc.z)

# ------------------------------------------------------------------ 建模
func _torso_profile() -> Array:
	if female:
		return [
			Vector4(-0.10, 0.10, 0.08, 0.0),
			Vector4(-0.05, 0.160, 0.110, 0.0),
			Vector4(0.03, 0.180, 0.118, -0.005),
			Vector4(0.12, 0.158, 0.105, 0.0),
			Vector4(0.21, 0.132, 0.092, 0.005),
			Vector4(0.29, 0.142, 0.100, 0.012),
			Vector4(0.36, 0.160, 0.122, 0.024),
			Vector4(0.42, 0.162, 0.115, 0.018),
			Vector4(0.47, 0.168, 0.098, 0.0),
			Vector4(0.505, 0.150, 0.085, -0.005),
			Vector4(0.53, 0.10, 0.068, -0.008),
			Vector4(0.55, 0.055, 0.050, -0.005),
		]
	return [
		Vector4(-0.10, 0.10, 0.08, 0.0),
		Vector4(-0.05, 0.150, 0.105, 0.0),
		Vector4(0.03, 0.168, 0.112, 0.0),
		Vector4(0.12, 0.160, 0.108, 0.0),
		Vector4(0.22, 0.152, 0.104, 0.006),
		Vector4(0.32, 0.165, 0.110, 0.012),
		Vector4(0.40, 0.182, 0.114, 0.012),
		Vector4(0.46, 0.192, 0.108, 0.002),
		Vector4(0.50, 0.186, 0.094, -0.006),
		Vector4(0.535, 0.120, 0.074, -0.010),
		Vector4(0.555, 0.060, 0.055, -0.006),
	]

func torso_front_z(y: float) -> float:
	var rs := torso_rings
	for i in range(rs.size() - 1):
		var a: Vector4 = rs[i]
		var b: Vector4 = rs[i + 1]
		if y >= a.x and y <= b.x:
			var k := (y - a.x) / maxf(b.x - a.x, 0.001)
			return lerpf(a.z + a.w, b.z + b.w, k)
	return 0.1

func _build(top: Color, pants: Color, inner: Color, skin_c: Color, hair_c: Color, face_tex: Texture2D) -> void:
	var outfit: String = info.outfit
	body = Node3D.new()
	add_child(body)
	var s: float = info.h / (1.60 if female else 1.72)
	body.scale = Vector3.ONE * s
	hips = Node3D.new()
	hips.position = Vector3(0, HIP_Y if not female else 0.90, 0)
	body.add_child(hips)
	spine = Node3D.new()
	hips.add_child(spine)

	var skin_m := Mats.skin(skin_c)
	var pants_m := Mats.fabric(pants, 8, pants, 22.0)
	if outfit == "pajama":
		pants_m = Mats.fabric(top, 4, top.darkened(0.22), 14.0)
		pants_m.set_shader_parameter("color3", top.lightened(0.3))
	elif outfit == "gown":
		pants_m = skin_m
	elif outfit == "cardigan" or outfit == "jacket":
		pants_m = Mats.fabric(pants, 7, pants.darkened(0.12), 40.0)   # 牛仔布

	# 軀幹（含骨盆）：衣服分區 shader
	torso_rings = _torso_profile()
	var torso_mesh := MeshGen.lathe(torso_rings, 32, 2.3, 4, 0.92)
	var tm := Mats.fabric(top, 8, top, 20.0)
	tm.set_shader_parameter("region_on", true)
	tm.set_shader_parameter("lower_color", pants)
	tm.set_shader_parameter("lower_y", 0.02)
	tm.set_shader_parameter("hem_y", 0.02)
	match outfit:
		"scrubs":
			tm.set_shader_parameter("vneck_top", 0.56)
			tm.set_shader_parameter("vneck_depth", 0.11)
			tm.set_shader_parameter("vneck_halfw", 0.065)
			tm.set_shader_parameter("region_color", skin_c)
			tm.set_shader_parameter("piping_w", 0.008)
			tm.set_shader_parameter("piping_color", top.darkened(0.25))
			tm.set_shader_parameter("lower_y", -0.02)
			tm.set_shader_parameter("hem_y", -0.02)
		"vest":
			tm.set_shader_parameter("vneck_top", 0.57)
			tm.set_shader_parameter("vneck_depth", 0.20)
			tm.set_shader_parameter("vneck_halfw", 0.085)
			tm.set_shader_parameter("region_color", inner)
			tm.set_shader_parameter("piping_w", 0.014)
			tm.set_shader_parameter("piping_color", Pal.hsv(0.62, 0.45, 0.32))
			tm.set_shader_parameter("lower_y", 0.0)
			tm.set_shader_parameter("hem_y", 0.0)
		"pajama":
			tm = Mats.fabric(top, 4, top.darkened(0.22), 14.0)
			tm.set_shader_parameter("color3", top.lightened(0.3))
			tm.set_shader_parameter("region_on", true)
			tm.set_shader_parameter("vneck_top", 0.56)
			tm.set_shader_parameter("vneck_depth", 0.09)
			tm.set_shader_parameter("vneck_halfw", 0.06)
			tm.set_shader_parameter("region_color", skin_c)
			tm.set_shader_parameter("piping_w", 0.012)
			tm.set_shader_parameter("piping_color", top.darkened(0.12))
			tm.set_shader_parameter("front_line", 0.005)
			tm.set_shader_parameter("line_color", top.darkened(0.18))
			tm.set_shader_parameter("lower_y", -0.04)
			tm.set_shader_parameter("lower_color", top)
			tm.set_shader_parameter("lower_pattern", 4)
			tm.set_shader_parameter("hem_y", 0.0)
		"jacket", "cardigan":
			if outfit == "cardigan":
				tm = Mats.fabric(top, 6, top.darkened(0.1), 30.0)
				tm.set_shader_parameter("region_on", true)
				tm.set_shader_parameter("lower_color", pants)
			tm.set_shader_parameter("vneck_top", 0.57)
			tm.set_shader_parameter("vneck_depth", 2.2)
			tm.set_shader_parameter("vneck_halfw", 0.065)
			tm.set_shader_parameter("region_color", inner)
			tm.set_shader_parameter("front_line", 0.0)
			tm.set_shader_parameter("piping_w", 0.006)
			tm.set_shader_parameter("piping_color", top.darkened(0.25))
			tm.set_shader_parameter("lower_y", -0.03)
			tm.set_shader_parameter("hem_y", -0.03)
		"gown":
			tm = Mats.fabric(top, 6, top.darkened(0.1), 30.0)
			tm.set_shader_parameter("region_on", true)
			tm.set_shader_parameter("vneck_top", 0.57)
			tm.set_shader_parameter("vneck_depth", 2.2)
			tm.set_shader_parameter("vneck_halfw", 0.07)
			tm.set_shader_parameter("region_color", inner)
			tm.set_shader_parameter("lower_y", -10.0)
	tm.set_shader_parameter("normal_amt", 0.28)
	torso_mi = MeshGen.mesh_node(torso_mesh, tm, spine)

	# 脖子、頭
	neck = Node3D.new()
	neck.position = Vector3(0, 0.525, -0.012)
	spine.add_child(neck)
	var neck_mesh := MeshGen.lathe([Vector4(-0.02, 0.050, 0.046, 0.0), Vector4(0.04, 0.046, 0.043, 0.004), Vector4(0.10, 0.044, 0.042, 0.012), Vector4(0.12, 0.03, 0.03, 0.012)], 16, 2.0, 2)
	MeshGen.mesh_node(neck_mesh, skin_m, neck)
	head = Node3D.new()
	head.position = Vector3(0, 0.085, 0.012)
	neck.add_child(head)
	var hs := 0.94 if female else 1.0
	var head_scale := Vector3(0.080, 0.108, 0.098) * hs
	var hn := Node3D.new()
	hn.position = Vector3(0, 0.098 * hs, 0.012)
	hn.scale = head_scale
	head.add_child(hn)
	head_mat = Mats.head(face_tex, skin_c)
	head_mat.set_shader_parameter("crop", Vector4(0.5, 0.365, 0.28, 0.276))
	head_mat.set_shader_parameter("mask_c", Vector2(0.0, -0.12))
	head_mat.set_shader_parameter("mask_r", Vector2(0.80, 0.88))
	head_mat.set_shader_parameter("mouth_y", -0.49)
	MeshGen.mesh_node(MeshGen.head_mesh(), head_mat, hn)
	# 耳朵
	for sx: float in [-1.0, 1.0]:
		var ear := MeshGen.mesh_node(MeshGen.ellipsoid(0.10, 0.21, 0.13, 12, 8), skin_m, hn, Vector3(0.93 * sx, -0.02, -0.06))
		ear.rotation.y = 0.35 * sx
	# 頭髮
	var hm := Mats.hair(hair_c)
	var style: String = info.hair
	var thick := 0.10
	var hl: Callable
	match style:
		"short":
			hl = func(d: Vector3) -> float:
				var y := lerpf(-0.55, 0.50, smoothstep(-0.7, 0.9, d.z))
				if absf(d.x) > 0.72 and absf(d.z) < 0.45:
					y = maxf(y, 0.16)
				return y
		"fringe":
			thick = 0.12
			hl = func(d: Vector3) -> float:
				var y := lerpf(-0.55, 0.30, smoothstep(-0.7, 0.9, d.z))
				if absf(d.x) > 0.72 and absf(d.z) < 0.45:
					y = maxf(y, 0.12)
				return y
		"grey":
			thick = 0.07
			hl = func(d: Vector3) -> float:
				var y := lerpf(-0.50, 0.58, smoothstep(-0.7, 0.9, d.z))
				if absf(d.x) > 0.72 and absf(d.z) < 0.45:
					y = maxf(y, 0.20)
				return y
		"bob":
			thick = 0.12
			hl = func(d: Vector3) -> float:
				var y := lerpf(-0.88, 0.42, smoothstep(0.30, 0.97, d.z))
				if d.z > 0.5 and absf(d.x) < 0.55:
					y = maxf(y, 0.38 - 0.10 * d.x)
				return y
		"ponytail", "bun":
			thick = 0.08
			hl = func(d: Vector3) -> float:
				var y := lerpf(-0.62, 0.46, smoothstep(0.0, 0.95, d.z))
				if absf(d.x) > 0.75 and absf(d.z) < 0.4:
					y = maxf(y, -0.05)
				return y
	var hair_mi := MeshGen.mesh_node(MeshGen.hair_mesh(hl, thick), hm, hn)
	hair_mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	if style == "ponytail":
		MeshGen.mesh_node(MeshGen.ellipsoid(0.26, 0.28, 0.24, 14, 10), hm, hn, Vector3(0, -0.08, -1.05))
		var tail := MeshGen.mesh_node(MeshGen.limb(0.75, 0.17, 0.07, 0.8, 12), hm, hn, Vector3(0, -0.12, -1.12))
		tail.rotation.x = 0.28
	elif style == "bun":
		MeshGen.mesh_node(MeshGen.ellipsoid(0.34, 0.30, 0.30, 16, 10), hm, hn, Vector3(0, 0.30, -0.98))

	# 手臂
	for side: int in [1, -1]:
		var p := Node3D.new()
		p.position = Vector3(0.188 * sw * side, 0.468, -0.012)
		spine.add_child(p)
		sh[side] = p
		var long := outfit in ["pajama", "jacket", "cardigan", "gown"]
		var sleeve_c := inner if outfit == "vest" else top
		var arm_m: Material = skin_m
		if long:
			arm_m = tm if outfit != "pajama" else Mats.fabric(top, 4, top.darkened(0.22), 14.0)
			if outfit in ["jacket", "cardigan", "gown"]:
				arm_m = Mats.fabric(top, 6 if outfit != "jacket" else 8, top.darkened(0.1), 30.0 if outfit != "jacket" else 20.0)
		var r_up := 0.050 * sw
		MeshGen.mesh_node(MeshGen.limb(L1, r_up, 0.037 * sw, 0.92, 16, 0.08, 0.25), arm_m, p)
		if not long:
			var sl_m := Mats.fabric(sleeve_c, 8, sleeve_c, 20.0)
			var sleeve := MeshGen.mesh_node(MeshGen.limb(L1 * 0.42, r_up * 1.22, r_up * 1.16, 0.95, 16, 0.0), sl_m, p)
			sleeve.position = Vector3(0, 0.004, 0)
		var e := Node3D.new()
		e.position = Vector3(0, -L1, 0)
		p.add_child(e)
		el[side] = e
		MeshGen.mesh_node(MeshGen.limb(L2, 0.037 * sw, 0.027 * sw, 0.85, 14, 0.10, 0.2), arm_m, e)
		if long:
			var cuff := MeshGen.mesh_node(MeshGen.limb(0.04, 0.031 * sw, 0.031 * sw, 0.9, 14, 0.0), arm_m, e)
			cuff.position = Vector3(0, -L2 + 0.045, 0)
		var hnd := Node3D.new()
		hnd.position = Vector3(0, -L2 + 0.005, 0)
		e.add_child(hnd)
		hand[side] = hnd
		var mitten := MeshGen.lathe([
			Vector4(0.012, 0.012, 0.02, 0), Vector4(0.0, 0.019, 0.030, 0),
			Vector4(-0.05, 0.020, 0.043, 0), Vector4(-0.10, 0.017, 0.041, 0.0),
			Vector4(-0.145, 0.013, 0.034, -0.004), Vector4(-0.172, 0.006, 0.018, -0.008), Vector4(-0.18, 0.001, 0.002, -0.009)], 16, 2.2, 3)
		var mm := MeshGen.mesh_node(mitten, skin_m, hnd)
		mm.scale = Vector3.ONE * (0.92 if female else 1.0)
		var thumb := MeshGen.mesh_node(MeshGen.limb(0.055, 0.012, 0.010, 1.0, 10, 0.0), skin_m, hnd, Vector3(0, -0.03, -0.028))
		thumb.rotation = Vector3(-0.55, 0, 0.15 * side)
		var g := Node3D.new()
		g.position = Vector3(0, -0.085, -0.02)
		hnd.add_child(g)
		grip[side] = g
		cur_wrist[side] = Vector3(0.23 * sw * side, -0.03, 0.04)

	# 腿
	for side: int in [1, -1]:
		var hp := Node3D.new()
		hp.position = Vector3(0.090 * side, -0.02, 0)
		hips.add_child(hp)
		hip_p[side] = hp
		var r_th := 0.088 if female else 0.085
		MeshGen.mesh_node(MeshGen.limb(THIGH, r_th, 0.054, 0.95, 18, 0.06, 0.15), pants_m, hp)
		var k := Node3D.new()
		k.position = Vector3(0, -THIGH, 0)
		hp.add_child(k)
		knee[side] = k
		MeshGen.mesh_node(MeshGen.limb(SHIN, 0.054, 0.036, 0.95, 16, 0.12, 0.25), pants_m, k)
		var shoe_m := Mats.fabric(info.shoes, 8, info.shoes, 30.0)
		shoe_m.set_shader_parameter("roughness_v", 0.6)
		var shoe := MeshGen.mesh_node(MeshGen.rounded_box(0.092, 0.25, 0.075, 3.2, 20), shoe_m, k, Vector3(0, -SHIN - 0.02, 0.045))
		shoe.rotation.x = PI * 0.5
		shoe.scale = Vector3.ONE * (0.92 if female else 1.0)

	# 裙／長袍／圍裙
	if outfit == "gown":
		var skirt := MeshGen.lathe([Vector4(0.02, 0.17, 0.12, 0), Vector4(-0.15, 0.20, 0.14, 0), Vector4(-0.40, 0.22, 0.16, 0.01), Vector4(-0.62, 0.23, 0.17, 0.01), Vector4(-0.63, 0.20, 0.14, 0.01)], 28, 2.0, 3)
		MeshGen.mesh_node(skirt, Mats.fabric(inner, 5, inner.darkened(0.25), 22.0, true), hips)
	if info.has("apron"):
		var ac := apron_c
		var apron := MeshGen.lathe([Vector4(0.13, 0.172, 0.112, 0.0), Vector4(0.0, 0.190, 0.124, 0.0), Vector4(-0.18, 0.205, 0.135, 0.01), Vector4(-0.34, 0.205, 0.13, 0.02)], 24, 2.3, 3, 1.0, 3.3, -1.65)
		MeshGen.mesh_node(apron, Mats.fabric(ac, 8, ac, 20.0, true), hips)
		var pocket_c := ac.lightened(0.05)
		var pk := MeshGen.box(Vector3(0.26, 0.012, 0.01), Mats.fabric(pocket_c.darkened(0.3), 8, pocket_c, 20.0), hips, Vector3(0, -0.10, 0.205))
		pk.rotation.x = 0.0

	# 小配件：名牌、掛繩、聽診器、Polo 領子
	var ex: String = info.extra
	if ex == "lanyard" or ex == "steth":
		var zf := torso_front_z(0.34)
		var badge := MeshGen.box(Vector3(0.055, 0.075, 0.004), Mats.plastic(Pal.cream, 0.3), spine, Vector3(0.0 if ex == "lanyard" else 0.06, 0.32, zf + 0.012))
		badge.rotation.x = -0.12
		var strap_m := Mats.fabric(Pal.hsv(0.60, 0.55, 0.45), 8, Color.WHITE, 40.0)
		for sx: float in [-1.0, 1.0]:
			MeshGen.tube_between(Vector3(0.045 * sx, 0.545, 0.03), Vector3((0.0 if ex == "lanyard" else 0.06) + 0.012 * sx, 0.355, zf + 0.012), 0.0035, strap_m, spine)
	if ex == "steth":
		var tor := TorusMesh.new()
		tor.inner_radius = 0.060
		tor.outer_radius = 0.068
		tor.rings = 24
		tor.ring_segments = 8
		var st_m := Mats.plastic(Pal.hsv(0.62, 0.15, 0.22), 0.35)
		var ring := MeshGen.mesh_node(tor, st_m, spine, Vector3(0, 0.525, 0.01))
		ring.rotation.x = 0.55
		ring.scale = Vector3(1.15, 1, 1.0)
		var zf2 := torso_front_z(0.40)
		for sx: float in [-1.0, 1.0]:
			MeshGen.tube_between(Vector3(0.068 * sx, 0.52, 0.06), Vector3(0.05 * sx, 0.38, zf2 + 0.01), 0.005, st_m, spine)
		var bell := MeshGen.mesh_node(MeshGen.ellipsoid(0.016, 0.006, 0.016, 12, 6), Mats.metal(Pal.metal), spine, Vector3(0.05, 0.37, zf2 + 0.016))
		bell.rotation.x = PI * 0.5
	if outfit == "vest":
		var tor2 := TorusMesh.new()
		tor2.inner_radius = 0.050
		tor2.outer_radius = 0.066
		tor2.rings = 24
		tor2.ring_segments = 8
		var col_mi := MeshGen.mesh_node(tor2, Mats.fabric(inner, 8, inner, 20.0), spine, Vector3(0, 0.545, -0.004))
		col_mi.rotation.x = 0.18
		col_mi.scale = Vector3(1.05, 1.4, 1.0)

	if old:
		spine.rotation.x = 0.10
		neck.rotation.x = 0.16

# ------------------------------------------------------------------ 介面給主程式
func head_global() -> Vector3:
	return head.global_transform * Vector3(0, 0.10, 0.03)

func chest_global() -> Vector3:
	return spine.global_transform * Vector3(0, 0.36, 0.05)

func armpit_global(side := 1) -> Vector3:
	return spine.global_transform * Vector3(0.17 * side, 0.40, 0.06)

func wrist_global(side := 1) -> Vector3:
	return hand[side].global_position

func set_speaking(on: bool) -> void:
	speaking = on

func set_gesture(g: String, target := Vector3.ZERO) -> void:
	if g != gesture:
		gesture_t = 0.0
	gesture = g
	gesture_target = target

func look_at_point(p: Vector3) -> void:
	look_target = p
	has_look = true

func face_point(p: Vector3, amount := 1.0) -> void:
	var d := p - global_position
	d.y = 0
	if d.length() < 0.05:
		return
	var yaw := atan2(d.x, d.z)
	face_yaw = lerp_angle(rotation.y, yaw, amount) if amount < 1.0 else yaw

func walk_to(p: Vector3) -> void:
	walk_to_pos = Vector3(p.x, 0, p.z)
	walking = true

func place_at(p: Vector3, yaw: float) -> void:
	position = Vector3(p.x, p.y, p.z)
	rotation.y = yaw
	face_yaw = yaw
	walking = false

func grab(node: Node3D, side := -1) -> void:
	if node == null:
		return
	release(side)
	held[side] = {"node": node, "parent": node.get_parent(), "xf": node.transform}
	var gt := node.global_transform
	node.get_parent().remove_child(node)
	grip[side].add_child(node)
	node.transform = Transform3D(Basis().rotated(Vector3.RIGHT, -PI * 0.5), Vector3.ZERO)
	node.set_meta("held", true)

func release(side := -1, to_parent: Node3D = null, to_xf = null) -> void:
	if not held.has(side):
		return
	var h: Dictionary = held[side]
	var node: Node3D = h.node
	if is_instance_valid(node):
		var gx := node.global_transform
		node.get_parent().remove_child(node)
		var par: Node3D = to_parent if to_parent else h.parent
		par.add_child(node)
		if to_xf != null:
			node.global_transform = to_xf
		else:
			node.transform = h.xf
		node.set_meta("held", false)
	held.erase(side)

func release_all() -> void:
	for s in held.keys():
		release(s)

func set_lying(on: bool) -> void:
	lying = on
	if on:
		spine.rotation.x = -0.98
		neck.rotation.x = 0.42
		for s: int in [1, -1]:
			hip_p[s].rotation.x = -PI * 0.5 + 0.04
			knee[s].rotation.x = 0.06
	else:
		spine.rotation.x = 0.10 if old else 0.0
		neck.rotation.x = 0.16 if old else 0.0

# ------------------------------------------------------------------ 動畫
func _process(delta: float) -> void:
	t += delta
	gesture_t += delta
	var k_fast := 1.0 - exp(-delta * 8.0)
	var k_slow := 1.0 - exp(-delta * 3.0)
	talk_env = lerpf(talk_env, 1.0 if speaking else 0.0, 1.0 - exp(-delta * 10.0))

	# 走路
	if walking:
		var d := walk_to_pos - Vector3(position.x, 0, position.z)
		if d.length() < 0.04:
			walking = false
		else:
			var stepv := minf(d.length(), walk_speed * delta)
			position += d.normalized() * stepv
			face_yaw = atan2(d.x, d.z)
	walk_amt = lerpf(walk_amt, 1.0 if walking else 0.0, 1.0 - exp(-delta * 6.0))
	if walking:
		walk_phase += delta * walk_speed / 1.35 * TAU
	if not lying:
		rotation.y = lerp_angle(rotation.y, face_yaw, 1.0 - exp(-delta * (6.0 if walking else 3.2)))

	# 呼吸、重心
	var br := sin(t * 1.7 + seed_off)
	torso_mi.scale = Vector3(1.0 + 0.010 * br, 1.0, 1.0 + 0.018 * br)
	if not lying:
		var sway := sin(t * 0.55 + seed_off) * (1.0 - walk_amt)
		hips.position.x = 0.012 * sway
		hips.position.y = (0.90 if female else HIP_Y) - 0.006 * (1.0 - walk_amt) * (0.5 + 0.5 * sin(t * 1.1 + seed_off)) + 0.018 * walk_amt * absf(sin(walk_phase))
		hips.rotation.z = -0.03 * sway
		var want_lean := (0.10 if old else 0.0)
		if gesture in ["wash", "place", "wipe", "rinse", "support"]:
			want_lean += 0.16
		elif gesture == "wrong":
			want_lean -= 0.04
		lean = lerpf(lean, want_lean, k_slow)
		spine.rotation.x = lean + 0.05 * walk_amt
		spine.rotation.z = 0.03 * sway
		spine.rotation.y = 0.08 * walk_amt * sin(walk_phase)
		# 腿
		for s: int in [1, -1]:
			var ph := walk_phase + (0.0 if s == 1 else PI)
			var sw_th := -0.42 * sin(ph) * walk_amt
			var kn := (0.08 + 0.55 * maxf(0.0, sin(ph - 0.9)) ) * walk_amt
			var stand_th := 0.015 * s * sway
			hip_p[s].rotation = Vector3(sw_th, 0, 0.02 * s + stand_th)
			knee[s].rotation = Vector3(kn + 0.02, 0, 0)
	else:
		var b2 := sin(t * 1.5 + seed_off)
		torso_mi.scale = Vector3(1.0 + 0.012 * b2, 1.0, 1.0 + 0.03 * b2)

	# 頭：看人
	var want_yaw := 0.0
	var want_pitch := 0.0
	if has_look:
		var lp := spine.to_local(look_target)
		var hp := Vector3(0, 0.68, 0.02)
		var dir := lp - hp
		want_yaw = clampf(atan2(dir.x, dir.z), -1.1, 1.1)
		want_pitch = clampf(atan2(dir.y, Vector2(dir.x, dir.z).length()), -0.5, 0.45)
		if lying:
			want_yaw = clampf(want_yaw, -0.8, 0.8)
			want_pitch = clampf(want_pitch, -0.3, 0.2)
	head_yaw = lerp_angle(head_yaw, want_yaw, 1.0 - exp(-delta * 4.0))
	head_pitch = lerpf(head_pitch, want_pitch, 1.0 - exp(-delta * 4.0))
	var nod := 0.0
	var tilt := 0.0
	if speaking:
		nod += 0.035 * sin(t * 5.3 + seed_off) * talk_env + 0.02 * sin(t * 2.1)
	if nodding and gesture != "nod":
		nod += 0.12 * maxf(0.0, sin(gesture_t * 6.0)) * clampf(2.5 - gesture_t * 0.5, 0.0, 1.0)
	if gesture in ["nod", "ok"]:
		nod += 0.16 * maxf(0.0, sin(gesture_t * 6.5)) * clampf(2.5 - gesture_t * 0.5, 0.0, 1.0)
	if gesture == "wrong":
		tilt = 0.12
	if gesture in ["wash", "wipe", "rinse", "write", "place"]:
		nod += 0.35
	var base_neck := (0.16 if old else 0.0) + (0.42 if lying else 0.0)
	neck.rotation = Vector3(base_neck - head_pitch * 0.35 + nod * 0.3, head_yaw * 0.35, 0)
	head.rotation = Vector3(-head_pitch * 0.65 + nod * 0.7 - (0.12 if old and not lying else 0.0), head_yaw * 0.65, tilt + 0.02 * sin(t * 0.7 + seed_off))

	# 嘴
	var mouth := 0.0
	if speaking:
		mouth = absf(sin(t * 9.0 + seed_off)) * (0.55 + 0.45 * sin(t * 3.3)) * talk_env
	head_mat.set_shader_parameter("talk", clampf(mouth, 0.0, 1.0))
	head_mat.set_shader_parameter("tint_amt", fever)

	# 手
	_arms(delta, k_fast)

func _rest(side: int) -> Vector3:
	var b := Vector3(0.225 * sw * side, -0.03, 0.045)
	b += Vector3(0.0, 0.006 * sin(t * 1.7 + side), 0.008 * sin(t * 0.9 + side + seed_off))
	return b

func _clasp(side: int) -> Vector3:
	return Vector3(0.045 * side, 0.03 + 0.005 * sin(t * 1.7), 0.20 + 0.012 * torso_front_z(0.1) * 0.0)

func _arms(delta: float, k: float) -> void:
	var tg := {1: _rest(1), -1: _rest(-1)}
	var pole := {1: Vector3(0.5, -0.2, -0.8), -1: Vector3(-0.5, -0.2, -0.8)}
	var palm := {1: 0.0, -1: 0.0}
	var gt := gesture_t
	var dom := -1   # 右手為主
	if lying:
		tg[1] = Vector3(0.17, 0.10, 0.17)
		tg[-1] = Vector3(-0.17, 0.10, 0.17)
		if speaking:
			tg[dom] = Vector3(-0.14, 0.22 + 0.03 * sin(t * 2.4), 0.24)
			palm[dom] = 1.2
		_apply_arms(tg, pole, palm, k)
		return
	var g := gesture
	if not speaking and g in ["talk", "plead", "nod", ""]:
		g = listen_pose if not walking else ""
	match g:
		"clasp":
			tg[1] = _clasp(1)
			tg[-1] = _clasp(-1)
		"talk":
			var beat := 0.5 * sin(gt * 2.6) + 0.5 * sin(gt * 4.1 + 1.0)
			var swap := fmod(gt + seed_off, 7.0) > 4.5
			var a := -1 if not swap else 1
			tg[a] = Vector3(0.17 * a, 0.10 + 0.05 * beat, 0.25 + 0.03 * sin(gt * 2.2)) + Vector3(0.03 * a * sin(gt * 1.7), 0, 0)
			palm[a] = 1.3 * -a
			if fmod(gt + seed_off, 3.0) > 2.0:
				tg[-a] = Vector3(0.15 * -a, 0.06 + 0.03 * beat, 0.22)
				palm[-a] = 1.3 * a
		"plead":
			for s: int in [1, -1]:
				tg[s] = Vector3(0.15 * s, 0.13 + 0.03 * sin(gt * 3.0), 0.30)
				palm[s] = 1.4 * -s
		"present":
			for s: int in [1, -1]:
				tg[s] = Vector3((0.20 + 0.04 * sin(gt * 1.3)) * s, 0.12, 0.28)
				palm[s] = 1.4 * -s
		"nod":
			tg[1] = _clasp(1)
			tg[-1] = _clasp(-1)
		"ok":
			var up := minf(1.0, gt * 3.0)
			tg[dom] = Vector3(-0.16, lerpf(0.05, 0.33, up) + 0.02 * sin(gt * 6.0), 0.26)
			palm[dom] = 1.5
		"point":
			var side := dom
			var lp := spine.to_local(gesture_target)
			if lp.x > 0.15:
				side = 1
			var shp: Vector3 = sh[side].position
			var d := (lp - shp).normalized()
			tg[side] = shp + d * 0.50 + Vector3(0, 0.015 * sin(gt * 4.0), 0)
			pole[side] = Vector3(0.3 * side, -1.0, -0.3)
		"wash", "rinse":
			var c := Vector3(0, 0.08, 0.34)
			var w := gt * 9.0
			tg[1] = c + Vector3(0.035 + 0.025 * cos(w), 0.012 * sin(w), 0.012 * sin(w))
			tg[-1] = c + Vector3(-0.035 - 0.025 * cos(w + PI), 0.012 * sin(w + PI), 0.012 * sin(w + PI))
			palm[1] = -1.2
			palm[-1] = 1.2
		"wrap":
			var w2 := gt * 4.0
			tg[1] = Vector3(0.09 + 0.02 * cos(w2), 0.12 + 0.02 * sin(w2), 0.30)
			tg[-1] = Vector3(-0.09 + 0.02 * cos(w2 + PI), 0.12 + 0.02 * sin(w2 + PI), 0.30)
			palm[1] = -1.0
			palm[-1] = 1.0
		"hold":
			tg[dom] = Vector3(-0.10, 0.15 + 0.01 * sin(gt * 2.0), 0.30)
			tg[-dom] = Vector3(0.10, 0.11, 0.27)
			palm[dom] = 1.4
			palm[-dom] = -1.4
		"offer", "wrong":
			if held.has(dom):
				tg[dom] = Vector3(-0.12, 0.25 + 0.02 * sin(gt * 5.0), 0.40)
				palm[dom] = 1.5
			else:
				tg[dom] = Vector3(-0.09, 0.66, -0.03)
				pole[dom] = Vector3(-1.0, 0.4, 0.0)
				tg[dom] += Vector3(0.01 * sin(gt * 9.0), 0.01 * sin(gt * 11.0), 0)
		"place", "support":
			var lp2 := spine.to_local(gesture_target)
			var e := smoothstep(0.0, 1.2, gt)
			var from := Vector3(-0.10, 0.15, 0.30)
			tg[dom] = from.lerp(lp2, e)
			tg[-dom] = Vector3(0.10, 0.12, 0.28).lerp(lp2 + Vector3(0.10, 0.04, -0.02), e * 0.8)
			pole[dom] = Vector3(-0.6, -0.3, -0.6)
		"write":
			tg[1] = Vector3(0.07, 0.15, 0.28)
			palm[1] = -1.4
			tg[-1] = Vector3(-0.01 + 0.025 * sin(gt * 6.0), 0.18 + 0.01 * sin(gt * 13.0), 0.31)
			palm[-1] = 1.4
		"wipe":
			tg[1] = Vector3(0.05, 0.13, 0.30)
			palm[1] = -1.4
			tg[-1] = tg[1] + Vector3(-0.07 + 0.035 * cos(gt * 7.0), 0.02 + 0.025 * sin(gt * 7.0), 0.03)
			palm[-1] = 1.4
		_:
			pass
	# 走路擺手
	if walk_amt > 0.01:
		for s: int in [1, -1]:
			var ph := walk_phase + (0.0 if s == -1 else PI)
			tg[s] = (tg[s] as Vector3).lerp(_rest(s) + Vector3(0, 0.02, 0.16 * sin(ph)), walk_amt * (0.0 if held.has(s) else 1.0))
	_apply_arms(tg, pole, palm, k)

func _apply_arms(tg: Dictionary, pole: Dictionary, palm: Dictionary, k: float) -> void:
	for s: int in [1, -1]:
		cur_wrist[s] = (cur_wrist[s] as Vector3).lerp(tg[s], k)
		_ik(s, cur_wrist[s], pole[s])
		var hnd: Node3D = hand[s]
		hnd.rotation.y = lerpf(hnd.rotation.y, palm[s], k)

func _ik(side: int, target: Vector3, pole: Vector3) -> void:
	var p: Node3D = sh[side]
	var S := p.position
	var d := target - S
	var dist := clampf(d.length(), 0.10, L1 + L2 - 0.004)
	var dir := d.normalized()
	if d.length() < 0.001:
		dir = Vector3.DOWN
	var cos_a := (L1 * L1 + dist * dist - L2 * L2) / (2.0 * L1 * dist)
	var A := acos(clampf(cos_a, -1.0, 1.0))
	var perp := pole - dir * pole.dot(dir)
	if perp.length() < 0.001:
		perp = Vector3(0, 0, -1) - dir * dir.z * -1.0
	perp = perp.normalized()
	var u := dir * cos(A) + perp * sin(A)
	var E := S + u * L1
	var T := S + dir * dist
	var f := (T - E).normalized()
	var bend := u.cross(f)
	if bend.length() < 0.0005:
		bend = u.cross(perp)
	bend = bend.normalized()
	var y := -u
	var x := bend
	var z := x.cross(y).normalized()
	x = y.cross(z).normalized()
	p.basis = Basis(x, y, z)
	var fl := p.basis.inverse() * f
	el[side].basis = Basis(Quaternion(Vector3.DOWN, fl.normalized()))
