class_name Props3D
## 道具：簡單但有質感的程序化模型；名稱依 docs/內容格式.md 的道具代號

const LABEL := {
	"ice_pack": "冰枕", "towel": "毛巾", "basin": "臉盆", "water": "溫水", "soap": "洗手液", "body_soap": "肥皂", "sanitizer": "酒精乾洗手",
	"gloves": "手套", "mask": "口罩", "apron": "隔離衣", "toothbrush": "牙刷", "mouthwash": "漱口水", "cup": "水杯",
	"straw": "吸管", "swab": "棉棒", "lotion": "乳液", "comb": "梳子", "shampoo": "洗髮精", "hairdryer": "吹風機",
	"bedpan": "便盆", "toilet_paper": "衛生紙", "screen": "圍簾", "clothes": "衣服", "blanket": "被子", "pillow": "枕頭",
	"wheelchair": "輪椅", "walker": "助行器", "gait_belt": "移位腰帶", "slipper": "防滑鞋", "ng_syringe": "灌食空針",
	"formula": "灌食配方", "bowl": "碗", "spoon": "湯匙", "bib": "圍兜", "nail_clipper": "指甲剪", "nail_file": "指甲銼",
	"restraint": "約束帶", "bell": "呼叫鈴", "catheter": "導尿管", "urine_bag": "尿袋", "cotton": "棉球", "alcohol": "酒精",
	"thermometer": "體溫計", "clock": "時間", "record": "紀錄單", "id_band": "手圈", "trash": "感染垃圾桶", "bed_rail": "床欄",
	"stethoscope": "聽診器", "oil": "嬰兒油",
}

## 台詞裡出現這些字，就代表在講這個道具
const WORDS := {
	"ice_pack": ["冰枕", "冰寶"], "towel": ["毛巾", "冰枕套", "布"], "basin": ["清水", "臉盆"], "soap": ["洗手液"],
	"sanitizer": ["乾洗手"], "alcohol": ["酒精"], "record": ["記下", "記錄", "紀錄", "寫"], "clock": ["時間", "點", "分鐘"],
	"id_band": ["手圈"], "thermometer": ["體溫"], "gloves": ["手套"], "mask": ["口罩"], "cup": ["水杯", "喝水"],
	"towel_wrap": [],
}

static func label_of(code: String) -> String:
	return LABEL.get(code, code)

static func make(code: String) -> Node3D:
	var n := Node3D.new()
	n.name = "Prop_" + code
	n.set_meta("code", code)
	match code:
		"ice_pack":
			var m := Mats.surf({"base_color": Pal.hsv(0.55, 0.30, 0.90), "color2": Color(0.97, 0.99, 1.0), "pattern": 1, "scale": 18.0, "roughness_v": 0.12, "specular_v": 0.8, "normal_amt": 0.2, "normal_scale": 20.0, "sss": 0.18})
			var b := MeshGen.mesh_node(MeshGen.rounded_box(0.20, 0.045, 0.14, 2.6, 20), m, n, Vector3(0, 0.0225, 0))
		"towel":
			var tm := Mats.fabric(Pal.hsv(Pal.BASE_HUE + 0.02, 0.10, 0.95), 6, Pal.hsv(Pal.BASE_HUE, 0.25, 0.80), 60.0)
			for i in range(3):
				MeshGen.mesh_node(MeshGen.rounded_box(0.24, 0.022, 0.15, 3.0, 16), tm, n, Vector3(0, 0.011 + i * 0.021, 0))
		"clock":
			var rim := MeshInstance3D.new()
			var cy := CylinderMesh.new()
			cy.top_radius = 0.16
			cy.bottom_radius = 0.16
			cy.height = 0.04
			cy.radial_segments = 32
			rim.mesh = cy
			rim.material_override = Mats.wood(Pal.wood_dark, Pal.wood_dark.darkened(0.2))
			rim.rotation.x = PI * 0.5
			rim.position = Vector3(0, 0.16, 0)
			n.add_child(rim)
			var face := MeshInstance3D.new()
			var fc := CylinderMesh.new()
			fc.top_radius = 0.142
			fc.bottom_radius = 0.142
			fc.height = 0.044
			fc.radial_segments = 32
			face.mesh = fc
			face.material_override = Mats.plastic(Pal.ui_paper, 0.4)
			face.rotation.x = PI * 0.5
			face.position = Vector3(0, 0.16, 0.002)
			n.add_child(face)
			var ink := Mats.plastic(Pal.ui_ink, 0.5)
			for i in range(12):
				var a := TAU * i / 12.0
				var tick := MeshGen.box(Vector3(0.008, 0.024 if i % 3 == 0 else 0.014, 0.004), ink, n, Vector3(sin(a) * 0.118, 0.16 + cos(a) * 0.118, 0.026), 0.0, false)
				tick.rotation.z = -a
			# 十點二十分
			var hh := Node3D.new()
			hh.position = Vector3(0, 0.16, 0.03)
			hh.rotation.z = -TAU * (10.333 / 12.0)
			n.add_child(hh)
			MeshGen.box(Vector3(0.012, 0.07, 0.004), ink, hh, Vector3(0, 0.035, 0), 0.0, false)
			var mh := Node3D.new()
			mh.name = "minute"
			mh.position = Vector3(0, 0.16, 0.034)
			mh.rotation.z = -TAU * (20.0 / 60.0)
			n.add_child(mh)
			MeshGen.box(Vector3(0.008, 0.105, 0.004), ink, mh, Vector3(0, 0.05, 0), 0.0, false)
			var sh := Node3D.new()
			sh.name = "second"
			sh.position = Vector3(0, 0.16, 0.038)
			n.add_child(sh)
			MeshGen.box(Vector3(0.003, 0.11, 0.003), Mats.plastic(Pal.ui_ng, 0.4), sh, Vector3(0, 0.045, 0), 0.0, false)
			n.set_meta("tick", sh)
		"record":
			var board := MeshGen.box(Vector3(0.23, 0.012, 0.31), Mats.wood(Pal.wood_dark, Pal.wood_dark.darkened(0.25)), n, Vector3(0, 0.006, 0))
			MeshGen.box(Vector3(0.20, 0.004, 0.27), Mats.plastic(Pal.ui_paper, 0.8), n, Vector3(0, 0.014, 0.012))
			for i in range(6):
				MeshGen.box(Vector3(0.15, 0.001, 0.006), Mats.plastic(Pal.hsv(0.6, 0.3, 0.55), 0.8), n, Vector3(-0.01, 0.017, -0.06 + i * 0.03), 0.0, false)
			MeshGen.box(Vector3(0.09, 0.02, 0.03), Mats.metal(Pal.metal, 0.2), n, Vector3(0, 0.02, -0.14))
		"soap", "sanitizer", "alcohol", "lotion", "shampoo", "mouthwash", "oil":
			var col := Pal.hsv(Pal.BASE_HUE, 0.35, 0.75)
			var lbl := Pal.ui_paper
			if code == "sanitizer":
				col = Pal.hsv(0.55, 0.25, 0.85)
			elif code == "alcohol":
				col = Pal.hsv(Pal.WARM_HUE - 0.02, 0.55, 0.55)
			var bottle := MeshGen.lathe([Vector4(0, 0.035, 0.035, 0), Vector4(0.005, 0.042, 0.042, 0), Vector4(0.13, 0.042, 0.042, 0), Vector4(0.16, 0.022, 0.022, 0), Vector4(0.18, 0.014, 0.014, 0), Vector4(0.181, 0.001, 0.001, 0)], 20, 2.0, 2)
			var bm := Mats.surf({"base_color": col, "pattern": 0, "roughness_v": 0.15, "specular_v": 0.7, "normal_amt": 0.0, "sss": 0.15})
			MeshGen.mesh_node(bottle, bm, n)
			MeshGen.mesh_node(MeshGen.lathe([Vector4(0.0, 0.0435, 0.0435, 0), Vector4(0.08, 0.0435, 0.0435, 0)], 20, 2.0, 1), Mats.plastic(lbl, 0.6), n, Vector3(0, 0.03, 0))
			if code in ["soap", "sanitizer"]:
				MeshGen.tube_between(Vector3(0, 0.18, 0), Vector3(0, 0.22, 0), 0.01, Mats.plastic(Color(0.95, 0.95, 0.95), 0.3), n)
				MeshGen.tube_between(Vector3(0, 0.22, 0), Vector3(0, 0.215, 0.05), 0.008, Mats.plastic(Color(0.95, 0.95, 0.95), 0.3), n)
			else:
				MeshGen.tube_between(Vector3(0, 0.175, 0), Vector3(0, 0.205, 0), 0.016, Mats.plastic(Pal.cream, 0.3), n)
		"basin", "bowl":
			var r := 0.17 if code == "basin" else 0.07
			var bowl := MeshGen.lathe([Vector4(0, r * 0.55, r * 0.55, 0), Vector4(r * 0.5, r * 0.95, r * 0.95, 0), Vector4(r * 0.55, r, r, 0)], 28, 2.0, 2)
			MeshGen.mesh_node(bowl, Mats.surf({"base_color": Pal.hsv(Pal.BASE_HUE + 0.02, 0.18, 0.88), "pattern": 0, "roughness_v": 0.25, "specular_v": 0.6, "normal_amt": 0.0}, true), n)
			var water := MeshInstance3D.new()
			var wc := CylinderMesh.new()
			wc.top_radius = r * 0.93
			wc.bottom_radius = r * 0.93
			wc.height = 0.002
			water.mesh = wc
			water.material_override = Mats.glass(Pal.hsv(0.55, 0.35, 0.95), 0.55)
			water.position = Vector3(0, r * 0.42, 0)
			n.add_child(water)
		"id_band":
			var tor := TorusMesh.new()
			tor.inner_radius = 0.034
			tor.outer_radius = 0.042
			tor.rings = 24
			tor.ring_segments = 6
			var band := MeshGen.mesh_node(tor, Mats.plastic(Color(0.97, 0.97, 0.96), 0.4), n)
			band.scale = Vector3(1, 1.6, 0.8)
			MeshGen.box(Vector3(0.03, 0.02, 0.012), Mats.plastic(Pal.hsv(0.6, 0.45, 0.6), 0.4), n, Vector3(0, 0, 0.034), 0.0, false)
		"thermometer":
			MeshGen.tube_between(Vector3(0, 0.01, -0.06), Vector3(0, 0.01, 0.06), 0.008, Mats.plastic(Color(0.96, 0.96, 0.96), 0.3), n)
			MeshGen.box(Vector3(0.02, 0.004, 0.03), Mats.emissive(Pal.hsv(0.55, 0.3, 0.7), 0.6), n, Vector3(0, 0.018, 0.02))
		"cup":
			MeshGen.mesh_node(MeshGen.lathe([Vector4(0, 0.03, 0.03, 0), Vector4(0.09, 0.036, 0.036, 0), Vector4(0.095, 0.001, 0.001, 0)], 16, 2.0, 1), Mats.plastic(Pal.hsv(Pal.BASE_HUE, 0.25, 0.85), 0.2), n)
		"gloves", "mask":
			MeshGen.mesh_node(MeshGen.rounded_box(0.16, 0.04, 0.12, 3.0, 16), Mats.plastic(Pal.hsv(0.58, 0.25, 0.9), 0.5), n, Vector3(0, 0.02, 0))
		_:
			MeshGen.mesh_node(MeshGen.rounded_box(0.16, 0.10, 0.12, 4.0, 16), Mats.plastic(Pal.hsv(Pal.BASE_HUE, 0.2, 0.85), 0.4), n, Vector3(0, 0.05, 0))
	# 高亮光圈（被指到時）
	var ring := MeshInstance3D.new()
	var tr := TorusMesh.new()
	tr.inner_radius = 0.15
	tr.outer_radius = 0.165
	tr.rings = 32
	tr.ring_segments = 6
	ring.mesh = tr
	ring.material_override = Mats.unshaded(Color(Pal.ui_amber, 0.9))
	ring.name = "Halo"
	ring.visible = false
	ring.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	ring.position = Vector3(0, 0.01, 0)
	n.add_child(ring)
	return n

static func set_highlight(n: Node3D, on: bool, t: float) -> void:
	if n == null:
		return
	var halo := n.get_node_or_null("Halo") as MeshInstance3D
	if halo:
		halo.visible = on and not n.get_meta("held", false) and n.get_meta("code", "") != "clock" and n.get_meta("code", "") != "id_band"
		var s := 1.0 + 0.12 * sin(t * 6.0)
		halo.scale = Vector3(s, 1, s)

static func mentioned(text: String, codes: Array) -> Array:
	var out: Array = []
	for c in codes:
		for w in WORDS.get(c, [LABEL.get(c, c)]):
			if text.find(w) >= 0:
				out.append(c)
				break
	return out
