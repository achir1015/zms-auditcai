class_name MeshGen
## 程序化曲面網格：旋轉體（橢圓／超橢圓截面，可前後偏移）、四肢膠囊、頭形、頭髮殼、被子、窗簾

## 依「外側方向」自動決定三角形繞序（Godot 正面為順時針）
static func _tri(st: SurfaceTool, verts: PackedVector3Array, a: int, b: int, c: int, outward: Vector3) -> void:
	var n := (verts[b] - verts[a]).cross(verts[c] - verts[a])
	if n.dot(outward) < 0.0:
		st.add_index(a); st.add_index(b); st.add_index(c)
	else:
		st.add_index(a); st.add_index(c); st.add_index(b)

## rings：Vector4(y, rx, rz, z 偏移)。expo：截面超橢圓指數（2＝橢圓，越大越方）
static func lathe(rings: Array, segs := 24, expo := 2.0, sub := 3, back_flat := 1.0, arc := TAU, start := 0.0, flip_y_axis := false) -> ArrayMesh:
	var rs: Array = []
	if sub <= 1 or rings.size() < 3:
		rs = rings.duplicate()
	else:
		for i in range(rings.size() - 1):
			var a: Vector4 = rings[i]
			var b: Vector4 = rings[i + 1]
			var pa: Vector4 = rings[max(i - 1, 0)]
			var pb: Vector4 = rings[min(i + 2, rings.size() - 1)]
			for k in range(sub):
				rs.append(a.cubic_interpolate(b, pa, pb, float(k) / sub))
		rs.append(rings[rings.size() - 1])
	var closed := is_equal_approx(arc, TAU)
	var cols := segs if closed else segs + 1
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var verts := PackedVector3Array()
	var centers := PackedVector3Array()
	var e := 2.0 / expo
	for r in rs:
		var rv: Vector4 = r
		for j in range(cols):
			var ang := start + arc * float(j) / segs
			var s := sin(ang)
			var c := cos(ang)
			var x := rv.y * signf(s) * pow(absf(s), e)
			var z := rv.z * signf(c) * pow(absf(c), e)
			if z < 0.0:
				z *= back_flat
			var v := Vector3(x, rv.x, z + rv.w)
			verts.append(v)
		centers.append(Vector3(0, rv.x, rv.w))
	for v in verts:
		st.add_vertex(v)
	var nr := rs.size()
	var cy := 0.0
	for r in rs:
		cy += (r as Vector4).x / nr
	for i in range(nr - 1):
		for j in range(segs):
			var j2 := (j + 1) % cols if closed else j + 1
			var a := i * cols + j
			var b := i * cols + j2
			var c := (i + 1) * cols + j
			var d := (i + 1) * cols + j2
			var mid := (verts[a] + verts[b] + verts[c] + verts[d]) * 0.25
			var ctr := (centers[i] + centers[i + 1]) * 0.5
			var out := mid - Vector3(ctr.x, lerpf(mid.y, cy, 0.35), ctr.z)
			if out.length() < 1e-5:
				out = Vector3(0, signf(mid.y - ctr.y), 0)
			_tri(st, verts, a, b, c, out)
			_tri(st, verts, b, d, c, out)
	st.generate_normals()
	return st.commit()

## 四肢：沿 -Y 延伸的膠囊（上端半徑 r0、下端 r1），flat＝前後扁平比例，bulge＝肌肉隆起
static func limb(L: float, r0: float, r1: float, flat := 1.0, segs := 16, bulge := 0.05, bulge_at := 0.3) -> ArrayMesh:
	var rings: Array = []
	var cap := 5
	for k in range(cap + 1):
		var a := float(k) / cap * PI * 0.5
		var r := r0 * sin(a)
		rings.append(Vector4(r0 * cos(a) * 0.9, max(r, 0.0005), max(r * flat, 0.0005), 0))
	var body := 6
	for k in range(1, body):
		var t := float(k) / body
		var r := lerpf(r0, r1, t) * (1.0 + bulge * exp(-pow((t - bulge_at) / 0.22, 2.0)))
		rings.append(Vector4(-L * t, r, r * flat, 0))
	for k in range(cap + 1):
		var a := float(k) / cap * PI * 0.5
		var r := r1 * cos(a)
		rings.append(Vector4(-L - r1 * sin(a) * 0.9, max(r, 0.0005), max(r * flat, 0.0005), 0))
	return lathe(rings, segs, 2.0, 1)

static func ellipsoid(rx: float, ry: float, rz: float, segs := 20, nrings := 12, expo := 2.0) -> ArrayMesh:
	var rings: Array = []
	for k in range(nrings + 1):
		var a := PI * float(k) / nrings
		var r := sin(a)
		rings.append(Vector4(-ry * cos(a), max(rx * r, 0.0005), max(rz * r, 0.0005), 0))
	return lathe(rings, segs, expo, 1)

## 圓角方塊（沿 Y 軸）：sx, sy, sz 為全長，round 為截面指數
static func rounded_box(sx: float, sy: float, sz: float, expo := 5.0, segs := 28) -> ArrayMesh:
	var rings: Array = []
	var hy := sy * 0.5
	var n := 6
	for k in range(n + 1):
		var a := float(k) / n * PI * 0.5
		var f := pow(sin(a), 2.0 / expo) if k > 0 else 0.0
		rings.append(Vector4(-hy * pow(cos(a), 2.0 / expo), max(sx * 0.5 * f, 0.0005), max(sz * 0.5 * f, 0.0005), 0))
	for k in range(n, -1, -1):
		var a := float(k) / n * PI * 0.5
		var f := pow(sin(a), 2.0 / expo) if k > 0 else 0.0
		rings.append(Vector4(hy * pow(cos(a), 2.0 / expo), max(sx * 0.5 * f, 0.0005), max(sz * 0.5 * f, 0.0005), 0))
	return lathe(rings, segs, expo, 1)

## 頭形變形（單位球 → 頭）：下顎收窄、臉部略平、後腦勺飽滿
static func head_shape(d: Vector3) -> Vector3:
	var v := d
	if v.y < 0.0:
		var t := -v.y
		v.x *= 1.0 - 0.24 * smoothstep(0.0, 1.0, t)
		v.z *= 1.0 - 0.10 * t
	if v.z > 0.0:
		v.z *= 0.93
	else:
		v.z *= 1.06 if v.y > -0.4 else 1.0
	return v

static func head_mesh(segs := 40, nrings := 30) -> ArrayMesh:
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var verts := PackedVector3Array()
	for i in range(nrings + 1):
		var th := PI * float(i) / nrings
		for j in range(segs):
			var ph := TAU * float(j) / segs
			var d := Vector3(sin(th) * sin(ph), cos(th), sin(th) * cos(ph))
			verts.append(head_shape(d))
	for v in verts:
		st.add_vertex(v)
	for i in range(nrings):
		for j in range(segs):
			var j2 := (j + 1) % segs
			var a := i * segs + j
			var b := i * segs + j2
			var c := (i + 1) * segs + j
			var dd := (i + 1) * segs + j2
			var out := (verts[a] + verts[dd]) * 0.5
			if i > 0:
				_tri(st, verts, a, b, c, out)
			if i < nrings - 1:
				_tri(st, verts, b, dd, c, out)
	st.generate_normals()
	return st.commit()

## 頭髮殼：hairline(d) 回傳該方向的髮際線 y（d 為單位方向），髮量從髮際往內加厚
static func hair_mesh(hairline: Callable, thick := 0.09, segs := 44, nrings := 32, lump := 0.025) -> ArrayMesh:
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var verts := PackedVector3Array()
	var keep := PackedByteArray()
	var noise := FastNoiseLite.new()
	noise.frequency = 2.2
	for i in range(nrings + 1):
		var th := PI * float(i) / nrings
		for j in range(segs):
			var ph := TAU * float(j) / segs
			var d := Vector3(sin(th) * sin(ph), cos(th), sin(th) * cos(ph))
			var hl: float = hairline.call(d)
			var inside := d.y - hl
			var r := 1.0 + 0.012 + thick * smoothstep(0.0, 0.22, inside) + lump * noise.get_noise_3dv(d * 1.0)
			verts.append(head_shape(d) * r)
			keep.append(1 if inside > -0.03 else 0)
	for k in range(verts.size()):
		st.add_vertex(verts[k])
	for i in range(nrings):
		for j in range(segs):
			var j2 := (j + 1) % segs
			var a := i * segs + j
			var b := i * segs + j2
			var c := (i + 1) * segs + j
			var dd := (i + 1) * segs + j2
			var out := (verts[a] + verts[dd]) * 0.5
			if keep[a] and keep[b] and keep[c] and i > 0:
				_tri(st, verts, a, b, c, out)
			if keep[b] and keep[dd] and keep[c] and i < nrings - 1:
				_tri(st, verts, b, dd, c, out)
	st.generate_normals()
	return st.commit()

## 高度場格網（被子、床單）：h(x, z) 回傳 y；x 範圍 [-w/2, w/2]，z 範圍 [z0, z1]
static func heightfield(w: float, z0: float, z1: float, nx: int, nz: int, h: Callable, ao: Callable = Callable()) -> ArrayMesh:
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var verts := PackedVector3Array()
	for i in range(nz + 1):
		var z := lerpf(z0, z1, float(i) / nz)
		for j in range(nx + 1):
			var x := lerpf(-w * 0.5, w * 0.5, float(j) / nx)
			var p := Vector3(x, h.call(x, z), z)
			verts.append(p)
	for k in range(verts.size()):
		if ao.is_valid():
			var a: float = ao.call(verts[k].x, verts[k].z)
			st.set_color(Color(a, a, a))
		st.add_vertex(verts[k])
	for i in range(nz):
		for j in range(nx):
			var a := i * (nx + 1) + j
			var b := a + 1
			var c := a + nx + 1
			var d := c + 1
			st.add_index(a); st.add_index(b); st.add_index(c)
			st.add_index(b); st.add_index(d); st.add_index(c)
	st.generate_normals()
	return st.commit()

## 布簾：寬 w、高 h，波浪皺褶（x 方向），底部擺動
static func curtain(w: float, h: float, folds: float, amp: float, nx := 48, ny := 10) -> ArrayMesh:
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var verts := PackedVector3Array()
	for i in range(ny + 1):
		var y := -h * float(i) / ny
		var t := float(i) / ny
		for j in range(nx + 1):
			var x := w * float(j) / nx
			var ph := x / w * folds * TAU
			var z := sin(ph) * amp * (0.8 + 0.35 * t) + sin(ph * 0.5 + 1.3) * amp * 0.25 * t
			verts.append(Vector3(x, y, z))
	for k in range(verts.size()):
		var j := k % (nx + 1)
		var x := w * float(j) / nx
		var s := sin(x / w * folds * TAU)
		var a := 0.78 + 0.22 * (s * 0.5 + 0.5)
		st.set_color(Color(a, a, a))
		st.add_vertex(verts[k])
	for i in range(ny):
		for j in range(nx):
			var a := i * (nx + 1) + j
			var b := a + 1
			var c := a + nx + 1
			var d := c + 1
			st.add_index(a); st.add_index(b); st.add_index(c)
			st.add_index(b); st.add_index(d); st.add_index(c)
	st.generate_normals()
	return st.commit()

## 管子（兩點之間的圓柱，金屬床欄、點滴架）
static func tube_between(a: Vector3, b: Vector3, r: float, mat: Material, parent: Node3D) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var cm := CylinderMesh.new()
	var L := a.distance_to(b)
	cm.top_radius = r
	cm.bottom_radius = r
	cm.height = L
	cm.radial_segments = 12
	cm.rings = 1
	mi.mesh = cm
	mi.material_override = mat
	parent.add_child(mi)
	var mid := (a + b) * 0.5
	var up := (b - a).normalized()
	var basis := Basis()
	var ref := Vector3.FORWARD if absf(up.dot(Vector3.FORWARD)) < 0.9 else Vector3.RIGHT
	var x := up.cross(ref).normalized()
	var z := x.cross(up).normalized()
	basis = Basis(x, up, z)
	mi.transform = Transform3D(basis, mid)
	return mi

static func box(size: Vector3, mat: Material, parent: Node3D, pos: Vector3, rot_y := 0.0, shadow := true) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var bm := BoxMesh.new()
	bm.size = size
	mi.mesh = bm
	mi.material_override = mat
	mi.position = pos
	mi.rotation.y = rot_y
	if not shadow:
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	parent.add_child(mi)
	return mi

static func mesh_node(m: Mesh, mat: Material, parent: Node3D, pos := Vector3.ZERO) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.mesh = m
	mi.material_override = mat
	mi.position = pos
	parent.add_child(mi)
	return mi
