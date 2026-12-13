class_name Director
extends Node3D
## 攝影機導演：定場環繞、正反拍（越肩）、雙人鏡、推近、特寫插入；鏡頭內緩慢推軌＋輕微手持晃動

var cam: Camera3D
var kind := ""
var t := 0.0
var dur := 4.0
var p0 := Vector3.ZERO
var p1 := Vector3.ZERO
var l0 := Vector3.ZERO
var l1 := Vector3.ZERO
var orbit_c := Vector3.ZERO
var orbit_r := 3.0
var orbit_a0 := 0.0
var orbit_a1 := 0.0
var orbit_h := 1.6
var fov0 := 48.0
var fov1 := 48.0
var bounds := Rect2(-2.9, -2.0, 5.8, 5.0)
var shake := 1.0

func _ready() -> void:
	cam = Camera3D.new()
	cam.fov = 48.0
	cam.near = 0.04
	cam.far = 40.0
	add_child(cam)
	cam.current = true

func _clamp(p: Vector3) -> Vector3:
	return Vector3(clampf(p.x, bounds.position.x, bounds.end.x), clampf(p.y, 0.35, 2.55), clampf(p.z, bounds.position.y, bounds.end.y))

func move(from: Vector3, to: Vector3, look_from: Vector3, look_to: Vector3, d: float, f0 := 46.0, f1 := 46.0) -> void:
	kind = "move"
	p0 = _clamp(from)
	p1 = _clamp(to)
	l0 = look_from
	l1 = look_to
	dur = maxf(d, 0.5)
	fov0 = f0
	fov1 = f1
	t = 0.0
	_apply(0.0)

func orbit(center: Vector3, r: float, a0: float, a1: float, h: float, d: float, f := 50.0) -> void:
	kind = "orbit"
	orbit_c = center
	orbit_r = r
	orbit_a0 = a0
	orbit_a1 = a1
	orbit_h = h
	dur = d
	fov0 = f
	fov1 = f
	t = 0.0
	_apply(0.0)

func _apply(k: float) -> void:
	var e := k * k * (3.0 - 2.0 * k)
	var pos: Vector3
	var look: Vector3
	if kind == "orbit":
		var a := lerpf(orbit_a0, orbit_a1, e)
		pos = _clamp(orbit_c + Vector3(sin(a) * orbit_r, orbit_h - orbit_c.y, cos(a) * orbit_r))
		look = orbit_c
	else:
		pos = p0.lerp(p1, e)
		look = l0.lerp(l1, e)
	# 手持感：很輕微的低頻晃動
	var n := Vector3(sin(t * 0.9) * 0.006, sin(t * 1.3 + 1.0) * 0.005, 0) * shake
	cam.fov = lerpf(fov0, fov1, e)
	var xf := Transform3D(Basis(), pos + n)
	if pos.distance_to(look) > 0.01:
		xf = xf.looking_at(look + n * 0.5, Vector3.UP)
	cam.global_transform = xf

func _process(delta: float) -> void:
	t += delta
	_apply(clampf(t / dur, 0.0, 1.0))

func screen_pos(p: Vector3) -> Vector2:
	return cam.unproject_position(p)

func is_behind(p: Vector3) -> bool:
	return cam.is_position_behind(p)
