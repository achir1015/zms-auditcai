class_name SetBuilder
## 程序化醫院場景：病房（日／夜）、護理站、洗手台、準備室、走廊、浴室、交誼廳
## 回傳 {node, marks{L,C,R}, bed{...}, surfaces[], points{}, focus, bounds, night}

const ROOM_X := 3.2
const ROOM_Z0 := -2.3
const ROOM_Z1 := 3.3
const ROOM_H := 2.8

static func build(bg: String, need_bed: bool) -> Dictionary:
	var root := Node3D.new()
	root.name = "Set_" + bg
	var night := bg == "ward_night"
	var info := {"node": root, "night": night, "surfaces": [], "points": {}, "bed": {}, "bg": bg,
		"marks": {"L": Vector3(-1.2, 0, 0.0), "C": Vector3(0, 0, 0.25), "R": Vector3(1.2, 0, 0.0)},
		"door": Vector3(-2.7, 0, 1.4), "focus": Vector3(0, 1.1, -0.6), "bounds": Rect2(-2.9, -2.0, 5.8, 5.0)}
	var wall_c := Pal.wall
	var accent := Pal.wall_accent
	if bg == "station":
		accent = Pal.hsv(Pal.BASE_HUE + 0.02, 0.28, 0.66)
	elif bg in ["sink", "bathroom"]:
		accent = Pal.hsv(Pal.BASE_HUE, 0.12, 0.86)
	elif bg == "utility":
		accent = Pal.hsv(Pal.BASE_HUE + 0.03, 0.18, 0.70)
	_room(root, wall_c, accent, bg, night)
	match bg:
		"ward", "ward_night":
			_ward(root, info, night)
		"station":
			_station(root, info)
		"sink":
			_sink(root, info)
		"utility":
			_utility(root, info)
		"bathroom":
			_bathroom(root, info)
		"corridor":
			_corridor(root, info)
		"lounge":
			_lounge(root, info)
		_:
			_ward(root, info, false)
	if need_bed and info.bed.is_empty():
		_bed(root, info, Vector3(0.3, 0, -1.0))
	_lights(root, info, bg, night)
	return info

# ------------------------------------------------------------------ 房間
static func _room(root: Node3D, wall_c: Color, accent: Color, bg: String, night: bool) -> void:
	var fl := Mats.vinyl(Pal.floor_c, Pal.floor_speck)
	if bg in ["bathroom"]:
		fl = Mats.tiles(Pal.hsv(Pal.BASE_HUE, 0.06, 0.84), Pal.hsv(Pal.BASE_HUE, 0.06, 0.66), 0.3)
	var w := ROOM_X * 2.0
	var d := ROOM_Z1 - ROOM_Z0
	var cz := (ROOM_Z0 + ROOM_Z1) * 0.5
	var f := MeshGen.box(Vector3(w, 0.04, d), fl, root, Vector3(0, -0.02, cz))
	f.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var wm := Mats.paint(wall_c)
	var am := Mats.paint(accent)
	var ceil := MeshGen.box(Vector3(w, 0.04, d), Mats.paint(Pal.hsv(Pal.BASE_HUE, 0.03, 0.95), 0.0), root, Vector3(0, ROOM_H + 0.02, cz), 0.0, false)
	ceil.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	# 牆（後牆的窗洞在 _ward 自己處理）
	var walls := [
		[Vector3(w, ROOM_H, 0.08), Vector3(0, ROOM_H * 0.5, ROOM_Z0 - 0.04), "back"],
		[Vector3(w, ROOM_H, 0.08), Vector3(0, ROOM_H * 0.5, ROOM_Z1 + 0.04), "front"],
		[Vector3(0.08, ROOM_H, d), Vector3(-ROOM_X - 0.04, ROOM_H * 0.5, cz), "left"],
		[Vector3(0.08, ROOM_H, d), Vector3(ROOM_X + 0.04, ROOM_H * 0.5, cz), "right"],
	]
	for wl in walls:
		if wl[2] == "back" and bg in ["ward", "ward_night", "lounge"]:
			continue
		var mi := MeshGen.box(wl[0], wm, root, wl[1], 0.0, false)
		mi.name = "wall_" + wl[2]
	# 腰牆、踢腳板
	var skirting := Mats.wood(Pal.wood_dark, Pal.wood_dark.darkened(0.2))
	for side in [["back", Vector3(w, 0.9, 0.02), Vector3(0, 0.45, ROOM_Z0 + 0.012)], ["left", Vector3(0.02, 0.9, d), Vector3(-ROOM_X + 0.012, 0.45, cz)], ["right", Vector3(0.02, 0.9, d), Vector3(ROOM_X - 0.012, 0.45, cz)], ["front", Vector3(w, 0.9, 0.02), Vector3(0, 0.45, ROOM_Z1 - 0.012)]]:
		MeshGen.box(side[1], am, root, side[2], 0.0, false)
		var rail_size: Vector3 = side[1]
		rail_size.y = 0.04
		if rail_size.x > 0.1:
			rail_size.z = 0.035
		else:
			rail_size.x = 0.035
		MeshGen.box(rail_size, Mats.wood(Pal.wood, Pal.wood_dark), root, side[2] + Vector3(0, 0.46, 0), 0.0, false)
		var sk: Vector3 = side[1]
		sk.y = 0.10
		MeshGen.box(sk * Vector3(1, 1, 1) + (Vector3(0, 0, 0.01) if sk.x > 0.1 else Vector3(0.01, 0, 0)), skirting, root, Vector3(side[2].x, 0.05, side[2].z), 0.0, false)
	# 天花板燈
	var lamp_c := Pal.hsv(Pal.WARM_HUE, 0.06, 1.0)
	for x: float in [-1.2, 1.2]:
		var lm := MeshGen.box(Vector3(0.6, 0.03, 1.2), Mats.emissive(lamp_c, 0.6 if night else 2.2), root, Vector3(x, ROOM_H - 0.015, 0.2), 0.0, false)
		lm.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	# 門（左牆）
	var door_m := Mats.wood(Pal.wood, Pal.wood_dark)
	MeshGen.box(Vector3(0.06, 2.1, 1.0), door_m, root, Vector3(-ROOM_X + 0.03, 1.05, 1.4), 0.0, false)
	MeshGen.box(Vector3(0.07, 2.18, 0.06), Mats.paint(Pal.cream), root, Vector3(-ROOM_X + 0.035, 1.09, 0.87), 0.0, false)
	MeshGen.box(Vector3(0.07, 2.18, 0.06), Mats.paint(Pal.cream), root, Vector3(-ROOM_X + 0.035, 1.09, 1.93), 0.0, false)
	MeshGen.tube_between(Vector3(-ROOM_X + 0.09, 1.0, 1.05), Vector3(-ROOM_X + 0.09, 1.0, 1.2), 0.012, Mats.metal(Pal.metal), root)

static func _back_wall_with_window(root: Node3D, x0: float, x1: float, y0: float, y1: float, night: bool, accent_m: Material) -> void:
	var wm := Mats.paint(Pal.wall)
	var z := ROOM_Z0 - 0.04
	var w := ROOM_X * 2.0
	# 左段、右段、上段、下段
	MeshGen.box(Vector3(x0 + ROOM_X, ROOM_H, 0.08), wm, root, Vector3((-ROOM_X + x0) * 0.5, ROOM_H * 0.5, z), 0.0, false)
	MeshGen.box(Vector3(ROOM_X - x1, ROOM_H, 0.08), wm, root, Vector3((x1 + ROOM_X) * 0.5, ROOM_H * 0.5, z), 0.0, false)
	MeshGen.box(Vector3(x1 - x0, ROOM_H - y1, 0.08), wm, root, Vector3((x0 + x1) * 0.5, (y1 + ROOM_H) * 0.5, z), 0.0, false)
	MeshGen.box(Vector3(x1 - x0, y0, 0.08), wm, root, Vector3((x0 + x1) * 0.5, y0 * 0.5, z), 0.0, false)
	# 窗框
	var fm := Mats.plastic(Pal.cream, 0.4)
	var cx := (x0 + x1) * 0.5
	var cyy := (y0 + y1) * 0.5
	MeshGen.box(Vector3(x1 - x0 + 0.1, 0.06, 0.14), fm, root, Vector3(cx, y0, z + 0.02))
	MeshGen.box(Vector3(x1 - x0 + 0.1, 0.06, 0.14), fm, root, Vector3(cx, y1, z + 0.02))
	MeshGen.box(Vector3(0.06, y1 - y0, 0.14), fm, root, Vector3(x0, cyy, z + 0.02))
	MeshGen.box(Vector3(0.06, y1 - y0, 0.14), fm, root, Vector3(x1, cyy, z + 0.02))
	MeshGen.box(Vector3(0.04, y1 - y0, 0.10), fm, root, Vector3(cx, cyy, z + 0.02))
	MeshGen.box(Vector3(x1 - x0 + 0.2, 0.04, 0.22), Mats.wood(Pal.wood, Pal.wood_dark), root, Vector3(cx, y0 - 0.01, z + 0.09))
	# 窗外：漸層天空＋遠方建築燈光
	var g := Gradient.new()
	if night:
		g.set_color(0, Pal.hsv(0.62, 0.55, 0.30))
		g.set_color(1, Pal.hsv(0.58, 0.45, 0.10))
	else:
		g.set_color(0, Pal.hsv(0.55, 0.20, 1.0))
		g.set_color(1, Pal.hsv(0.56, 0.35, 0.92))
	var gt := GradientTexture2D.new()
	gt.gradient = g
	gt.fill_from = Vector2(0, 1)
	gt.fill_to = Vector2(0, 0)
	gt.width = 8
	gt.height = 64
	var sky := StandardMaterial3D.new()
	sky.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	sky.albedo_texture = gt
	var sky_q := MeshInstance3D.new()
	var qm := QuadMesh.new()
	qm.size = Vector2(x1 - x0 + 3.0, y1 - y0 + 2.0)
	sky_q.mesh = qm
	sky_q.material_override = sky
	sky_q.position = Vector3(cx, cyy, z - 2.5)
	sky_q.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(sky_q)
	var rng := RandomNumberGenerator.new()
	rng.seed = 11
	var bm := Mats.unshaded(Pal.hsv(0.60, 0.40, 0.16) if night else Pal.hsv(Pal.BASE_HUE, 0.10, 0.80))
	for i in range(7):
		var bw := rng.randf_range(0.35, 0.8)
		var bh := rng.randf_range(0.4, 1.4)
		var bx := lerpf(x0 - 0.8, x1 + 0.8, float(i) / 6.0)
		var b := MeshGen.box(Vector3(bw, bh, 0.1), bm, root, Vector3(bx, y0 - 0.2 + bh * 0.5, z - 2.0), 0.0, false)
		if night:
			for k in range(6):
				var lit := Mats.unshaded(Pal.hsv(Pal.WARM_HUE + 0.02, 0.45, 0.95))
				MeshGen.box(Vector3(0.05, 0.05, 0.02), lit, root, Vector3(bx + rng.randf_range(-bw * 0.4, bw * 0.4), y0 - 0.2 + rng.randf_range(0.1, bh - 0.1), z - 1.94), 0.0, false)
	if night:
		var moon := MeshInstance3D.new()
		var sm := SphereMesh.new()
		sm.radius = 0.12
		sm.height = 0.24
		moon.mesh = sm
		moon.material_override = Mats.unshaded(Pal.hsv(0.13, 0.12, 1.0))
		moon.position = Vector3(x1 - 0.35, y1 - 0.25, z - 2.4)
		root.add_child(moon)
	var glass := Mats.glass(Pal.hsv(0.55, 0.2, 0.9), 0.10)
	MeshGen.box(Vector3(x1 - x0, y1 - y0, 0.01), glass, root, Vector3(cx, cyy, z), 0.0, false)
	# 窗簾（兩側）
	var cm := Mats.fabric(Pal.curtain, 7, Pal.curtain2, 5.0, true)
	cm.set_shader_parameter("sss", 0.22 if not night else 0.08)
	cm.set_shader_parameter("vcol_ao", 0.8)
	for s: float in [-1.0, 1.0]:
		var c := MeshGen.mesh_node(MeshGen.curtain(0.55, y1 - y0 + 0.7, 4.5, 0.05), cm, root, Vector3(x0 - 0.35 if s < 0 else x1 - 0.2, y1 + 0.35, z + 0.16))
		c.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	MeshGen.tube_between(Vector3(x0 - 0.45, y1 + 0.37, z + 0.16), Vector3(x1 + 0.45, y1 + 0.37, z + 0.16), 0.012, Mats.metal(Pal.metal), root)

# ------------------------------------------------------------------ 病房
static func _ward(root: Node3D, info: Dictionary, night: bool) -> void:
	_back_wall_with_window(root, 1.0, 2.5, 0.95, 2.25, night, null)
	var bed_o := Vector3(0.15, 0, -1.15)
	_bed(root, info, bed_o)
	info.marks = {"L": Vector3(-0.95, 0, -1.25), "C": Vector3(-0.4, 0, 0.55), "R": Vector3(1.35, 0, -0.75)}
	info.focus = Vector3(0.2, 1.0, -1.2)
	# 床頭醫療氣體面板
	var pan := MeshGen.box(Vector3(1.8, 0.2, 0.06), Mats.plastic(Pal.cream, 0.35), root, Vector3(0.15, 1.45, ROOM_Z0 + 0.03))
	pan.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var outlet_cols := [Pal.hsv(0.36, 0.45, 0.6), Pal.hsv(0.0, 0.0, 0.95), Pal.hsv(0.6, 0.45, 0.6), Pal.hsv(Pal.WARM_HUE, 0.5, 0.85)]
	for i in range(4):
		var o := MeshInstance3D.new()
		var cyl := CylinderMesh.new()
		cyl.top_radius = 0.025
		cyl.bottom_radius = 0.025
		cyl.height = 0.03
		o.mesh = cyl
		o.material_override = Mats.plastic(outlet_cols[i], 0.3)
		o.rotation.x = PI * 0.5
		o.position = Vector3(-0.45 + i * 0.3 + 0.15, 1.45, ROOM_Z0 + 0.07)
		root.add_child(o)
	# 床頭小燈（夜間暖光）
	var lamp := MeshGen.box(Vector3(0.5, 0.05, 0.06), Mats.emissive(Pal.hsv(Pal.WARM_HUE + 0.02, 0.35, 1.0), 1.6 if night else 0.4), root, Vector3(0.15, 1.66, ROOM_Z0 + 0.05))
	lamp.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	# 床邊櫃
	var cab_m := Mats.wood(Pal.wood, Pal.wood_dark)
	var cab := Vector3(1.0, 0, -1.75)
	MeshGen.box(Vector3(0.46, 0.74, 0.44), cab_m, root, cab + Vector3(0, 0.37, 0))
	MeshGen.box(Vector3(0.40, 0.02, 0.01), Mats.wood(Pal.wood_dark, Pal.wood_dark.darkened(0.2)), root, cab + Vector3(0, 0.55, 0.222))
	MeshGen.box(Vector3(0.40, 0.02, 0.01), Mats.wood(Pal.wood_dark, Pal.wood_dark.darkened(0.2)), root, cab + Vector3(0, 0.32, 0.222))
	MeshGen.box(Vector3(0.12, 0.018, 0.02), Mats.metal(Pal.metal), root, cab + Vector3(0, 0.64, 0.232))
	MeshGen.box(Vector3(0.48, 0.03, 0.46), Mats.plastic(Pal.cream, 0.35), root, cab + Vector3(0, 0.755, 0))
	info.surfaces = [cab + Vector3(-0.10, 0.77, 0.08), cab + Vector3(0.12, 0.77, -0.05), cab + Vector3(0.10, 0.77, 0.12), Vector3(0.95, 0.77, -0.9)]
	# 水杯、面紙盒（裝飾）
	var cup := MeshGen.mesh_node(MeshGen.lathe([Vector4(0, 0.03, 0.03, 0), Vector4(0.09, 0.036, 0.036, 0), Vector4(0.095, 0.001, 0.001, 0)], 16, 2.0, 1), Mats.plastic(Pal.hsv(Pal.BASE_HUE, 0.25, 0.85), 0.2), root, cab + Vector3(0.16, 0.77, 0.14))
	cup.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	# 床旁桌（跨床桌）
	var tbl := Vector3(0.95, 0, -0.75)
	MeshGen.box(Vector3(0.40, 0.025, 0.75), Mats.wood(Pal.wood, Pal.wood_dark), root, tbl + Vector3(0.05, 0.82, 0))
	MeshGen.tube_between(tbl + Vector3(0.2, 0.05, 0), tbl + Vector3(0.2, 0.81, 0), 0.02, Mats.metal(Pal.metal), root)
	MeshGen.box(Vector3(0.08, 0.03, 0.6), Mats.metal(Pal.metal), root, tbl + Vector3(0.2, 0.03, 0))
	info.surfaces.append(tbl + Vector3(0.0, 0.835, 0.12))
	info.surfaces.append(tbl + Vector3(0.05, 0.835, -0.15))
	# 點滴架
	var iv := Vector3(-0.55, 0, -1.95)
	var mm := Mats.metal(Pal.metal, 0.25)
	MeshGen.tube_between(iv + Vector3(0, 0.05, 0), iv + Vector3(0, 1.95, 0), 0.012, mm, root)
	MeshGen.tube_between(iv + Vector3(-0.12, 1.9, 0), iv + Vector3(0.12, 1.9, 0), 0.008, mm, root)
	for a in range(5):
		var ang := TAU * a / 5.0
		MeshGen.tube_between(iv + Vector3(0, 0.05, 0), iv + Vector3(cos(ang) * 0.25, 0.03, sin(ang) * 0.25), 0.01, mm, root)
	var bag := MeshGen.mesh_node(MeshGen.rounded_box(0.11, 0.18, 0.03, 2.6, 16), Mats.glass(Pal.hsv(Pal.BASE_HUE, 0.08, 0.98), 0.55), root, iv + Vector3(0.1, 1.74, 0))
	bag.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	# 隔簾（收在床左後方）
	var cm := Mats.fabric(Pal.curtain, 7, Pal.curtain2, 5.0, true)
	cm.set_shader_parameter("sss", 0.12)
	cm.set_shader_parameter("vcol_ao", 0.9)
	var cur := MeshGen.mesh_node(MeshGen.curtain(1.1, 2.05, 7.0, 0.06), cm, root, Vector3(-1.75, 2.62, -2.2))
	cur.rotation.y = -PI * 0.5
	cur.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	MeshGen.tube_between(Vector3(-1.75, 2.66, -2.25), Vector3(-1.75, 2.66, 0.9), 0.015, Mats.metal(Pal.metal), root)
	MeshGen.tube_between(Vector3(-1.75, 2.66, 0.9), Vector3(1.9, 2.66, 0.9), 0.015, Mats.metal(Pal.metal), root)
	# 牆上時鐘、呼叫鈴面板
	info.points["wall_clock"] = Transform3D(Basis(), Vector3(-0.85, 2.05, ROOM_Z0 + 0.03))
	var bell := MeshGen.box(Vector3(0.10, 0.14, 0.03), Mats.plastic(Pal.cream, 0.3), root, Vector3(-0.42, 1.05, ROOM_Z0 + 0.02))
	bell.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	MeshGen.box(Vector3(0.05, 0.05, 0.02), Mats.emissive(Pal.hsv(0.0, 0.6, 0.85), 0.8), root, Vector3(-0.42, 1.07, ROOM_Z0 + 0.04))
	# 衣櫃（右前方）
	MeshGen.box(Vector3(0.6, 1.9, 0.55), Mats.wood(Pal.wood, Pal.wood_dark), root, Vector3(2.85, 0.95, 1.6))
	info.door = Vector3(-2.7, 0, 1.4)

static func _bed(root: Node3D, info: Dictionary, o: Vector3) -> void:
	var bed := Node3D.new()
	bed.name = "Bed"
	bed.position = o
	root.add_child(bed)
	var mm := Mats.metal(Pal.metal, 0.3)
	var sheet := Mats.fabric(Pal.sheet, 8, Pal.sheet, 24.0)
	var zh := -0.20         # 床頭抬高的鉸鏈位置（床座標）
	var top := 0.60
	# 床架、輪子
	MeshGen.box(Vector3(0.90, 0.10, 2.0), mm, bed, Vector3(0, 0.42, 0))
	for x: float in [-0.40, 0.40]:
		for z: float in [-0.92, 0.92]:
			MeshGen.tube_between(Vector3(x, 0.08, z), Vector3(x, 0.42, z), 0.022, mm, bed)
			var wheel := MeshInstance3D.new()
			var cy := CylinderMesh.new()
			cy.top_radius = 0.05
			cy.bottom_radius = 0.05
			cy.height = 0.04
			wheel.mesh = cy
			wheel.material_override = Mats.plastic(Pal.hsv(0.6, 0.1, 0.2), 0.5)
			wheel.rotation.z = PI * 0.5
			wheel.position = Vector3(x, 0.05, z)
			bed.add_child(wheel)
	# 床墊（下段平、上段抬高約 35 度）
	var low := MeshGen.mesh_node(MeshGen.rounded_box(0.92, 1.24 - zh * 0.0, 0.16, 6.0, 28), sheet, bed, Vector3(0, top - 0.08, (zh + 1.0) * 0.5 + 0.02))
	low.rotation.x = PI * 0.5
	low.scale = Vector3(1, (1.0 - zh) / 1.24, 1)
	var hinge := Node3D.new()
	hinge.position = Vector3(0, top - 0.08, zh)
	hinge.rotation.x = 0.61
	bed.add_child(hinge)
	var up := MeshGen.mesh_node(MeshGen.rounded_box(0.92, 0.82, 0.16, 6.0, 28), sheet, hinge, Vector3(0, 0, -0.41))
	up.rotation.x = PI * 0.5
	var pillow := MeshGen.mesh_node(MeshGen.rounded_box(0.62, 0.40, 0.14, 2.6, 24), Mats.fabric(Pal.sheet.darkened(0.02), 8, Pal.sheet, 24.0), hinge, Vector3(0, 0.12, -0.62))
	pillow.rotation.x = PI * 0.5 - 0.15
	# 床頭板、床尾板
	var lam := Mats.wood(Pal.wood, Pal.wood_dark)
	var hb := MeshGen.mesh_node(MeshGen.rounded_box(0.96, 0.62, 0.05, 4.0, 24), lam, bed, Vector3(0, 0.80, -1.06))
	var fb := MeshGen.mesh_node(MeshGen.rounded_box(0.96, 0.42, 0.05, 4.0, 24), lam, bed, Vector3(0, 0.70, 1.06))
	# 床欄：右側拉起、左側放下（照服員在左側照護）
	for side: float in [1.0, -1.0]:
		var hy := 0.88 if side > 0 else 0.62
		var xr := 0.49 * side
		for yy in [hy, hy - 0.14]:
			MeshGen.tube_between(Vector3(xr, yy, -0.85), Vector3(xr, yy, 0.05), 0.016, mm, bed)
		for zz: float in [-0.80, -0.35, 0.0]:
			MeshGen.tube_between(Vector3(xr, hy - 0.2, zz), Vector3(xr, hy, zz), 0.013, mm, bed)
	info.bed = {"node": bed, "origin": o, "zh": zh, "top": top, "hinge": hinge,
		"hip": o + Vector3(0, top + 0.11, zh + 0.04), "head": o + Vector3(0, top + 0.55, zh - 0.62)}

## 有病人躺著時才鋪被子（被子貼合身體曲線）
static func add_blanket(info: Dictionary, with_patient: bool) -> void:
	if info.bed.is_empty():
		return
	var bed: Node3D = info.bed.node
	var zh: float = info.bed.zh
	var top: float = info.bed.top + 0.0
	var tan35 := tan(0.61)
	var hip_y := top + 0.11
	var mat_h := func(z: float) -> float:
		return top + (maxf(0.0, zh - z) * tan35)
	var body_h := func(x: float, z: float) -> float:
		if not with_patient:
			return 0.0
		if z >= zh:
			var tz := clampf((z - zh) / 0.9, 0.0, 1.0)
			var hh := lerpf(0.17, 0.10, tz)
			var feet := 0.09 * exp(-pow((z - 0.86) / 0.06, 2.0))
			var legs := exp(-pow(x / 0.19, 2.0))
			return (hh + feet) * legs
		var s := (zh - z)
		var hh2 := 0.20 + 0.03 * smoothstep(0.0, 0.25, s)
		return hh2 * exp(-pow(absf(x) / 0.23, 4.0))
	var ztop := zh - 0.30 if with_patient else 0.35
	var h := func(x: float, z: float) -> float:
		var m: float = mat_h.call(z)
		var b: float = body_h.call(x, z)
		var y := m + 0.015 + b
		var ax := absf(x)
		if ax > 0.44:
			var k := smoothstep(0.44, 0.58, ax)
			y = lerpf(y, m - 0.32, k) + 0.012 * sin(z * 22.0 + x * 3.0) * k
		y += 0.006 * sin(z * 9.0 + x * 13.0)
		return y
	var ao := func(x: float, z: float) -> float:
		return 1.0 - 0.35 * smoothstep(0.42, 0.6, absf(x))
	var bm := Mats.fabric(Pal.blanket, 6, Pal.blanket2, 26.0, true)
	bm.set_shader_parameter("vcol_ao", 1.0)
	bm.set_shader_parameter("normal_amt", 0.35)
	var mi := MeshGen.mesh_node(MeshGen.heightfield(1.18, ztop, 1.04, 44, 60, h, ao), bm, bed)
	mi.name = "Blanket"
	# 被子上緣反折的白床單
	var cuff := func(x: float, z: float) -> float:
		return float(h.call(x, z)) + 0.012
	var sm := Mats.fabric(Pal.sheet, 8, Pal.sheet, 24.0, true)
	var c2 := MeshGen.mesh_node(MeshGen.heightfield(1.18, ztop - 0.005, ztop + 0.13, 44, 6, cuff), sm, bed)
	c2.name = "Cuff"

# ------------------------------------------------------------------ 護理站
static func _station(root: Node3D, info: Dictionary) -> void:
	var lam := Mats.wood(Pal.wood, Pal.wood_dark)
	var panel := Mats.paint(Pal.hsv(Pal.BASE_HUE + 0.02, 0.30, 0.62), 0.0)
	# 高櫃台
	var cz := -1.15
	MeshGen.box(Vector3(3.4, 1.05, 0.12), panel, root, Vector3(0, 0.525, cz))
	MeshGen.box(Vector3(3.5, 0.04, 0.38), lam, root, Vector3(0, 1.07, cz + 0.05))
	MeshGen.box(Vector3(3.4, 0.08, 0.02), Mats.emissive(Pal.hsv(Pal.WARM_HUE, 0.25, 1.0), 0.8), root, Vector3(0, 0.95, cz + 0.07), 0.0, false)
	# 內側桌面、螢幕
	MeshGen.box(Vector3(3.4, 0.04, 0.7), lam, root, Vector3(0, 0.76, cz - 0.5))
	for x: float in [-1.0, 0.1, 1.1]:
		var scr := MeshGen.box(Vector3(0.52, 0.32, 0.03), Mats.plastic(Pal.hsv(0.6, 0.15, 0.15), 0.3), root, Vector3(x, 1.28, cz - 0.45))
		var face := MeshGen.box(Vector3(0.48, 0.28, 0.005), Mats.emissive(Pal.hsv(Pal.BASE_HUE + 0.05, 0.35, 0.85), 0.9), root, Vector3(x, 1.28, cz - 0.432), 0.0, false)
		MeshGen.tube_between(Vector3(x, 0.78, cz - 0.47), Vector3(x, 1.12, cz - 0.47), 0.02, Mats.metal(Pal.metal), root)
	# 後牆：招牌、白板、病歷架
	var sign_bg := MeshGen.box(Vector3(1.6, 0.42, 0.04), Mats.plastic(Pal.hsv(Pal.BASE_HUE + 0.03, 0.45, 0.40), 0.4), root, Vector3(-0.2, 2.25, ROOM_Z0 + 0.03), 0.0, false)
	_label(root, "護理站", Vector3(-0.2, 2.25, ROOM_Z0 + 0.06), 0.0022, Color.WHITE, 72)
	var wb := MeshGen.box(Vector3(1.5, 0.9, 0.03), Mats.plastic(Color(0.97, 0.97, 0.96), 0.15), root, Vector3(1.6, 1.55, ROOM_Z0 + 0.025), 0.0, false)
	_label(root, "今日照護分配", Vector3(1.6, 1.88, ROOM_Z0 + 0.05), 0.0011, Pal.ui_ink, 64)
	var lines := ["701 床　李明德　黃美玲", "702 床　張秀英　王建民", "冰枕　每次十五到二十分鐘", "接觸病人前後都要洗手"]
	for i in range(lines.size()):
		_label(root, lines[i], Vector3(1.6, 1.72 - i * 0.13, ROOM_Z0 + 0.05), 0.0008, Pal.hsv(0.6, 0.5, 0.35), 56)
	var rack_m := Mats.metal(Pal.metal, 0.4)
	MeshGen.box(Vector3(0.8, 1.2, 0.3), rack_m, root, Vector3(-2.2, 0.6, ROOM_Z0 + 0.16))
	var cols := [Pal.hsv(Pal.BASE_HUE, 0.4, 0.6), Pal.hsv(Pal.WARM_HUE, 0.5, 0.8), Pal.hsv(0.6, 0.35, 0.6), Pal.hsv(0.95, 0.3, 0.7)]
	for r in range(3):
		for c in range(6):
			MeshGen.box(Vector3(0.1, 0.3, 0.24), Mats.plastic(cols[(r + c) % 4], 0.5), root, Vector3(-2.5 + c * 0.12, 0.2 + r * 0.38, ROOM_Z0 + 0.16))
	# 盆栽
	var pot := MeshGen.mesh_node(MeshGen.lathe([Vector4(0, 0.14, 0.14, 0), Vector4(0.38, 0.19, 0.19, 0), Vector4(0.40, 0.17, 0.17, 0), Vector4(0.36, 0.001, 0.001, 0)], 20, 2.0, 2), Mats.plastic(Pal.cream, 0.6), root, Vector3(2.6, 0, 0.6))
	var leaf_m := Mats.fabric(Pal.hsv(0.32, 0.45, 0.45), 0, Pal.hsv(0.3, 0.5, 0.35), 8.0)
	leaf_m.set_shader_parameter("roughness_v", 0.6)
	for i in range(5):
		MeshGen.mesh_node(MeshGen.ellipsoid(0.22, 0.28, 0.22, 12, 8), leaf_m, root, Vector3(2.6 + sin(i * 1.3) * 0.15, 0.7 + i * 0.16, 0.6 + cos(i * 1.3) * 0.15))
	info.marks = {"L": Vector3(-1.15, 0, -0.35), "C": Vector3(0.0, 0, -0.15), "R": Vector3(1.15, 0, -0.35)}
	info.surfaces = [Vector3(-0.5, 1.09, cz + 0.08), Vector3(0.35, 1.09, cz + 0.08), Vector3(0.9, 1.09, cz + 0.1)]
	info.focus = Vector3(0, 1.2, -0.6)

static func _label(root: Node3D, text: String, pos: Vector3, px: float, col: Color, size := 64) -> Label3D:
	var l := Label3D.new()
	l.text = text
	l.font = UiKit.font_bold
	l.font_size = size
	l.pixel_size = px
	l.modulate = col
	l.outline_size = 0
	l.position = pos
	l.shaded = false
	l.double_sided = false
	l.alpha_cut = Label3D.ALPHA_CUT_DISABLED
	root.add_child(l)
	return l

# ------------------------------------------------------------------ 洗手台
static func _sink(root: Node3D, info: Dictionary) -> void:
	var tile := Mats.tiles(Pal.hsv(Pal.BASE_HUE, 0.08, 0.92), Pal.hsv(Pal.BASE_HUE, 0.10, 0.72), 0.15)
	MeshGen.box(Vector3(2.4, 1.4, 0.02), tile, root, Vector3(-0.4, 0.75, ROOM_Z0 + 0.03), 0.0, false)
	var sx := -0.6
	var bowl := MeshGen.mesh_node(MeshGen.lathe([Vector4(-0.16, 0.001, 0.001, 0), Vector4(-0.15, 0.12, 0.09, 0), Vector4(-0.05, 0.25, 0.19, 0), Vector4(0.0, 0.28, 0.21, 0), Vector4(0.01, 0.27, 0.20, 0)], 28, 2.4, 2), Mats.plastic(Color(0.96, 0.96, 0.95), 0.12), root, Vector3(sx, 0.86, ROOM_Z0 + 0.25))
	var mm := Mats.metal(Pal.metal, 0.12)
	MeshGen.tube_between(Vector3(sx, 0.86, ROOM_Z0 + 0.05), Vector3(sx, 1.05, ROOM_Z0 + 0.05), 0.02, mm, root)
	MeshGen.tube_between(Vector3(sx, 1.05, ROOM_Z0 + 0.05), Vector3(sx, 1.05, ROOM_Z0 + 0.22), 0.016, mm, root)
	MeshGen.tube_between(Vector3(sx, 1.05, ROOM_Z0 + 0.22), Vector3(sx, 0.98, ROOM_Z0 + 0.24), 0.014, mm, root)
	MeshGen.tube_between(Vector3(sx + 0.05, 1.0, ROOM_Z0 + 0.07), Vector3(sx + 0.16, 1.02, ROOM_Z0 + 0.10), 0.01, mm, root)
	# 鏡子
	var mir := StandardMaterial3D.new()
	mir.albedo_color = Pal.hsv(Pal.BASE_HUE, 0.06, 0.75)
	mir.metallic = 1.0
	mir.roughness = 0.04
	MeshGen.box(Vector3(0.62, 0.72, 0.02), mir, root, Vector3(sx, 1.62, ROOM_Z0 + 0.04), 0.0, false)
	MeshGen.box(Vector3(0.66, 0.76, 0.015), Mats.metal(Pal.metal), root, Vector3(sx, 1.62, ROOM_Z0 + 0.03), 0.0, false)
	# 給皂機、擦手紙
	MeshGen.box(Vector3(0.14, 0.24, 0.10), Mats.plastic(Color(0.95, 0.95, 0.94), 0.3), root, Vector3(sx + 0.52, 1.30, ROOM_Z0 + 0.08))
	MeshGen.box(Vector3(0.10, 0.06, 0.02), Mats.plastic(Pal.hsv(Pal.BASE_HUE, 0.45, 0.55), 0.3), root, Vector3(sx + 0.52, 1.26, ROOM_Z0 + 0.135))
	MeshGen.box(Vector3(0.30, 0.36, 0.12), Mats.plastic(Color(0.95, 0.95, 0.94), 0.3), root, Vector3(sx - 0.62, 1.35, ROOM_Z0 + 0.09))
	# 洗手步驟海報
	MeshGen.box(Vector3(0.70, 0.95, 0.01), Mats.plastic(Pal.ui_paper, 0.5), root, Vector3(0.75, 1.65, ROOM_Z0 + 0.03), 0.0, false)
	_label(root, "正確洗手", Vector3(0.75, 2.0, ROOM_Z0 + 0.045), 0.0012, Pal.hsv(Pal.BASE_HUE + 0.03, 0.6, 0.35), 64)
	var steps := ["內　掌心互搓", "外　手背搓洗", "夾　指縫交叉", "弓　指背摩擦", "大　握住拇指", "立　指尖搓掌", "腕　清洗手腕"]
	for i in range(steps.size()):
		_label(root, steps[i], Vector3(0.75, 1.85 - i * 0.1, ROOM_Z0 + 0.045), 0.0009, Pal.ui_ink, 48)
	# 檯面
	MeshGen.box(Vector3(0.5, 0.04, 0.30), Mats.plastic(Pal.cream, 0.3), root, Vector3(sx + 0.55, 0.9, ROOM_Z0 + 0.16))
	MeshGen.box(Vector3(0.5, 0.86, 0.28), Mats.wood(Pal.wood, Pal.wood_dark), root, Vector3(sx + 0.55, 0.45, ROOM_Z0 + 0.16))
	info.surfaces = [Vector3(sx + 0.45, 0.92, ROOM_Z0 + 0.16), Vector3(sx + 0.68, 0.92, ROOM_Z0 + 0.20), Vector3(sx - 0.62, 1.55, ROOM_Z0 + 0.12)]
	info.points["sink"] = Vector3(sx, 0.98, ROOM_Z0 + 0.32)
	info.points["sink_stand"] = Vector3(sx, 0, ROOM_Z0 + 0.78)
	info.marks = {"L": Vector3(-0.85, 0, -1.25), "C": Vector3(0.0, 0, -0.6), "R": Vector3(0.75, 0, -0.85)}
	info.focus = Vector3(-0.2, 1.15, -1.4)

# ------------------------------------------------------------------ 準備室
static func _utility(root: Node3D, info: Dictionary) -> void:
	var steel := Mats.metal(Pal.hsv(Pal.BASE_HUE, 0.04, 0.82), 0.22)
	var cz := ROOM_Z0 + 0.32
	MeshGen.box(Vector3(2.4, 0.04, 0.62), steel, root, Vector3(-0.9, 0.9, cz))
	MeshGen.box(Vector3(2.4, 0.86, 0.58), Mats.wood(Pal.wood, Pal.wood_dark), root, Vector3(-0.9, 0.44, cz - 0.01))
	for i in range(4):
		MeshGen.box(Vector3(0.01, 0.8, 0.005), Mats.wood(Pal.wood_dark, Pal.wood_dark), root, Vector3(-2.1 + 0.6 * (i + 1) - 0.0, 0.45, cz + 0.285), 0.0, false)
	# 水槽
	var basin := MeshGen.box(Vector3(0.5, 0.02, 0.4), Mats.metal(Pal.metal.darkened(0.2), 0.15), root, Vector3(-1.6, 0.915, cz), 0.0, false)
	var mm := Mats.metal(Pal.metal, 0.12)
	MeshGen.tube_between(Vector3(-1.6, 0.92, ROOM_Z0 + 0.05), Vector3(-1.6, 1.2, ROOM_Z0 + 0.05), 0.02, mm, root)
	MeshGen.tube_between(Vector3(-1.6, 1.2, ROOM_Z0 + 0.05), Vector3(-1.6, 1.18, ROOM_Z0 + 0.28), 0.016, mm, root)
	# 吊櫃
	MeshGen.box(Vector3(2.4, 0.7, 0.36), Mats.wood(Pal.wood, Pal.wood_dark), root, Vector3(-0.9, 1.95, ROOM_Z0 + 0.19))
	for i in range(4):
		MeshGen.box(Vector3(0.1, 0.02, 0.02), Mats.metal(Pal.metal), root, Vector3(-1.95 + 0.6 * i + 0.2, 1.7, ROOM_Z0 + 0.38), 0.0, false)
	# 冰箱
	var fr := Vector3(1.55, 0, ROOM_Z0 + 0.42)
	MeshGen.mesh_node(MeshGen.rounded_box(0.72, 1.75, 0.66, 8.0, 24), Mats.plastic(Color(0.95, 0.96, 0.96), 0.25), root, fr + Vector3(0, 0.875, 0))
	MeshGen.box(Vector3(0.70, 0.012, 0.01), Mats.plastic(Pal.metal.darkened(0.2), 0.3), root, fr + Vector3(0, 1.15, 0.333), 0.0, false)
	MeshGen.tube_between(fr + Vector3(-0.28, 1.25, 0.36), fr + Vector3(-0.28, 1.6, 0.36), 0.014, mm, root)
	MeshGen.tube_between(fr + Vector3(-0.28, 0.65, 0.36), fr + Vector3(-0.28, 1.05, 0.36), 0.014, mm, root)
	MeshGen.box(Vector3(0.14, 0.06, 0.01), Mats.emissive(Pal.hsv(Pal.BASE_HUE + 0.05, 0.5, 0.7), 0.8), root, fr + Vector3(0.12, 1.45, 0.335), 0.0, false)
	_label(root, "冰枕專用", Vector3(fr.x + 0.08, 1.33, fr.z + 0.34), 0.0009, Pal.ui_ink, 48)
	info.points["fridge"] = fr + Vector3(0, 1.2, 0.35)
	# 層架
	var rack_m := Mats.metal(Pal.metal, 0.35)
	for y: float in [0.3, 0.8, 1.3, 1.8]:
		MeshGen.box(Vector3(0.45, 0.03, 1.4), rack_m, root, Vector3(-2.9, y, -0.4))
	var cols := [Pal.hsv(Pal.BASE_HUE, 0.3, 0.75), Pal.hsv(Pal.WARM_HUE, 0.35, 0.85), Pal.hsv(0.6, 0.25, 0.8)]
	for i in range(9):
		MeshGen.box(Vector3(0.36, 0.22, 0.36), Mats.plastic(cols[i % 3], 0.5), root, Vector3(-2.9, 0.43 + (i % 3) * 0.5, -0.9 + (i / 3) * 0.45))
	# 污物桶
	MeshGen.mesh_node(MeshGen.lathe([Vector4(0, 0.16, 0.16, 0), Vector4(0.55, 0.19, 0.19, 0), Vector4(0.58, 0.19, 0.19, 0), Vector4(0.60, 0.001, 0.001, 0)], 20, 2.0, 1), Mats.plastic(Pal.hsv(0.02, 0.5, 0.7), 0.4), root, Vector3(0.65, 0, ROOM_Z0 + 0.35))
	info.surfaces = [Vector3(-1.05, 0.925, cz + 0.08), Vector3(-0.55, 0.925, cz + 0.12), Vector3(-0.15, 0.925, cz + 0.05)]
	info.marks = {"L": Vector3(-0.75, 0, -1.0), "C": Vector3(0.0, 0, -0.6), "R": Vector3(0.75, 0, -0.95)}
	info.focus = Vector3(-0.1, 1.1, -1.3)

# ------------------------------------------------------------------ 其他場景（給其他單元用）
static func _bathroom(root: Node3D, info: Dictionary) -> void:
	var tile := Mats.tiles(Pal.hsv(Pal.BASE_HUE, 0.06, 0.93), Pal.hsv(Pal.BASE_HUE, 0.08, 0.75), 0.2)
	MeshGen.box(Vector3(6.3, 1.8, 0.02), tile, root, Vector3(0, 0.9, ROOM_Z0 + 0.03), 0.0, false)
	var porcelain := Mats.plastic(Color(0.96, 0.96, 0.95), 0.12)
	var toilet := Vector3(-1.2, 0, ROOM_Z0 + 0.45)
	MeshGen.mesh_node(MeshGen.lathe([Vector4(0, 0.16, 0.2, 0), Vector4(0.3, 0.17, 0.22, 0.02), Vector4(0.42, 0.2, 0.26, 0.03), Vector4(0.44, 0.001, 0.001, 0.03)], 24, 2.2, 2), porcelain, root, toilet)
	MeshGen.box(Vector3(0.42, 0.38, 0.18), porcelain, root, toilet + Vector3(0, 0.62, -0.25))
	var mm := Mats.metal(Pal.metal, 0.2)
	MeshGen.tube_between(toilet + Vector3(0.38, 0.75, -0.2), toilet + Vector3(0.38, 0.75, 0.4), 0.018, mm, root)
	MeshGen.tube_between(Vector3(0.8, 0.9, ROOM_Z0 + 0.06), Vector3(1.8, 0.9, ROOM_Z0 + 0.06), 0.018, mm, root)
	MeshGen.tube_between(Vector3(1.4, 0.9, ROOM_Z0 + 0.08), Vector3(1.4, 2.0, ROOM_Z0 + 0.08), 0.012, mm, root)
	MeshGen.box(Vector3(0.45, 0.45, 0.35), Mats.plastic(Pal.cream, 0.4), root, Vector3(1.4, 0.225, ROOM_Z0 + 0.45))
	info.surfaces = [Vector3(1.3, 0.47, ROOM_Z0 + 0.45), Vector3(1.5, 0.47, ROOM_Z0 + 0.4), Vector3(-0.4, 0.05, ROOM_Z0 + 0.5)]
	info.marks = {"L": Vector3(-0.9, 0, -0.9), "C": Vector3(0.1, 0, -0.5), "R": Vector3(1.0, 0, -0.9)}
	info.focus = Vector3(0, 1.0, -1.3)

static func _corridor(root: Node3D, info: Dictionary) -> void:
	var mm := Mats.wood(Pal.wood, Pal.wood_dark)
	for x in [-ROOM_X + 0.05, ROOM_X - 0.05]:
		MeshGen.tube_between(Vector3(x, 0.85, ROOM_Z0 + 0.2), Vector3(x, 0.85, ROOM_Z1 - 0.2), 0.03, mm, root)
	MeshGen.tube_between(Vector3(-ROOM_X + 0.2, 0.85, ROOM_Z0 + 0.06), Vector3(ROOM_X - 0.2, 0.85, ROOM_Z0 + 0.06), 0.03, mm, root)
	for i in range(3):
		var x := -2.0 + i * 2.0
		MeshGen.box(Vector3(1.0, 2.1, 0.05), Mats.wood(Pal.wood, Pal.wood_dark), root, Vector3(x, 1.05, ROOM_Z0 + 0.03))
		_label(root, str(701 + i), Vector3(x, 2.3, ROOM_Z0 + 0.05), 0.0012, Pal.ui_ink, 64)
	var wc := MeshGen.box(Vector3(0.6, 0.45, 0.6), Mats.plastic(Pal.hsv(0.6, 0.2, 0.35), 0.5), root, Vector3(2.4, 0.45, -1.3))
	info.surfaces = [Vector3(2.4, 0.7, -1.3), Vector3(2.3, 0.7, -1.2), Vector3(2.5, 0.7, -1.4)]
	info.focus = Vector3(0, 1.1, -0.8)

static func _lounge(root: Node3D, info: Dictionary) -> void:
	_back_wall_with_window(root, -1.5, 1.5, 0.8, 2.3, false, null)
	var sofa_m := Mats.fabric(Pal.hsv(Pal.BASE_HUE, 0.3, 0.55), 8, Pal.hsv(Pal.BASE_HUE, 0.3, 0.55), 20.0)
	MeshGen.mesh_node(MeshGen.rounded_box(1.8, 0.42, 0.8, 4.0, 24), sofa_m, root, Vector3(-1.6, 0.21, -0.5)).rotation.x = PI * 0.5
	MeshGen.box(Vector3(0.8, 0.04, 0.5), Mats.wood(Pal.wood, Pal.wood_dark), root, Vector3(0.0, 0.45, 0.2))
	info.surfaces = [Vector3(-0.1, 0.48, 0.2), Vector3(0.15, 0.48, 0.25), Vector3(0.0, 0.48, 0.1)]
	info.focus = Vector3(0, 1.1, -0.6)

# ------------------------------------------------------------------ 燈光
static func _lights(root: Node3D, info: Dictionary, bg: String, night: bool) -> void:
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Pal.ui_dark
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	env.tonemap_exposure = 1.0
	if night:
		env.ambient_light_color = Pal.hsv(0.58, 0.30, 0.75)
		env.ambient_light_energy = 0.55
	else:
		env.ambient_light_color = Pal.hsv(Pal.BASE_HUE, 0.08, 0.95)
		env.ambient_light_energy = 0.62
	var we := WorldEnvironment.new()
	we.environment = env
	root.add_child(we)
	var key := DirectionalLight3D.new()
	key.shadow_enabled = true
	key.shadow_blur = 2.2
	key.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	key.directional_shadow_max_distance = 9.0
	key.shadow_bias = 0.04
	key.shadow_normal_bias = 1.2
	if bg in ["ward", "ward_night", "lounge"]:
		# 窗戶光（後右方斜射進來）
		key.rotation = Vector3(deg_to_rad(-38), deg_to_rad(-200), 0)
		if night:
			key.light_color = Pal.hsv(0.60, 0.25, 1.0)
			key.light_energy = 0.55
		else:
			key.light_color = Pal.hsv(Pal.WARM_HUE + 0.03, 0.18, 1.0)
			key.light_energy = 1.35
	else:
		key.rotation = Vector3(deg_to_rad(-55), deg_to_rad(-25), 0)
		key.light_color = Pal.hsv(Pal.WARM_HUE + 0.02, 0.10, 1.0)
		key.light_energy = 1.05
	root.add_child(key)
	# 臉部補光（從鏡頭方向，不投影）
	var fill := DirectionalLight3D.new()
	fill.rotation = Vector3(deg_to_rad(-18), deg_to_rad(15), 0)
	fill.light_color = Pal.hsv(Pal.WARM_HUE + 0.02, 0.12, 1.0)
	fill.light_energy = 0.45 if night else 0.42
	fill.shadow_enabled = false
	root.add_child(fill)
	var omni := OmniLight3D.new()
	omni.omni_range = 4.5
	omni.shadow_enabled = false
	if night:
		omni.position = Vector3(0.2, 1.7, -1.7)
		omni.light_color = Pal.hsv(Pal.WARM_HUE + 0.02, 0.45, 1.0)
		omni.light_energy = 1.6
	else:
		omni.position = Vector3(0, 2.5, 0.3)
		omni.light_color = Pal.hsv(Pal.WARM_HUE, 0.08, 1.0)
		omni.light_energy = 0.7
	root.add_child(omni)
