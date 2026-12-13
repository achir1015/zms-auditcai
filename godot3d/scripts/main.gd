extends Node3D
## 3D 動漫播放器：讀取 assets/units/<u>.json，依分鏡建場景、擺角色與道具、播放真人配音、
## 依台詞與 act 決定手勢與鏡頭。時間邏輯對齊 2D 版 js/anime.js（片頭、分鏡標題卡、稽核重點、對話框、片尾）。

const INTRO_AFTER_CLICK := 1.0
const FIRST_LINE_AT := 1.4
const CLEAR_COLOR := Color(0.10, 0.20, 0.23)

var loader: AssetLoader
var ui: PlayerUI
var director: Director
var actors: Node3D
var world: Node3D
var set_info := {}
var unit := {}
var uid := "01"
var faces := {}
var fronts := {}
var people := {}
var voices := {}
var player: AudioStreamPlayer
var props := {}
var temp_props: Array = []
var attached: Array = []
var scene_people := {}
var prev_cast: Array = []

var started := false
var playing := false
var intro := false
var intro_t0 := 0.0
var ended := false
var transitioning := false
var scene := -1
var line := -1
var clock := 0.0
var scene_t0 := 0.0
var line_t0 := 0.0
var line_dur := 3.0
var line_done := false
var wait_t := 0.0
var plan := {}
var speaker: Person = null
var listener: Person = null
var shot_n := 0
var hot: Array = []
var shots_mode := false
var embedded := false
var text_full := ""

func _ready() -> void:
	RenderingServer.set_default_clear_color(CLEAR_COLOR)
	Mats.init()
	loader = AssetLoader.new()
	add_child(loader)
	UiKit.init("" if loader.web else loader.app_dir + "tools/fonts/NotoSansTC-VF.ttf")
	actors = Node3D.new()
	actors.name = "Actors"
	add_child(actors)
	director = Director.new()
	add_child(director)
	ui = PlayerUI.new()
	add_child(ui)
	ui.start_pressed.connect(_on_start)
	ui.toggle_pressed.connect(toggle)
	ui.next_line_pressed.connect(next_line)
	ui.next_scene_pressed.connect(next_scene)
	ui.replay_pressed.connect(replay)
	ui.quiz_pressed.connect(func(): loader.post_to_parent({"type": "quiz", "unit": uid, "source": "anime3d"}))
	ui.set_hud_visible(false)
	player = AudioStreamPlayer.new()
	add_child(player)
	player.finished.connect(_on_voice_end)
	shots_mode = "--shots" in OS.get_cmdline_user_args()
	embedded = loader.embedded()
	_load_all()

# ------------------------------------------------------------------ 載入
func _load_all() -> void:
	uid = loader.unit_id()
	var j = await loader.get_json("units/%s.json" % uid)
	if typeof(j) != TYPE_DICTIONARY:
		ui.fill_start({"id": uid, "title": "", "story_title": "找不到這個單元"}, [])
		ui.set_start_ready(false, "讀不到 units/%s.json" % uid)
		return
	unit = j
	var codes: Array = []
	for c in unit.get("cast", []):
		if not codes.has(c):
			codes.append(c)
	for sc in unit.scenes:
		for c in sc.cast:
			if not codes.has(c.who):
				codes.append(c.who)
		for ln in sc.lines:
			if ln.who != "narrator" and not codes.has(ln.who):
				codes.append(ln.who)
	ui.set_start_ready(false, "載入人物中…")
	var face_list: Array = []
	for c in codes:
		var fi: Image = await loader.get_image("cast/%s_face.png" % c)
		var fr: Image = await loader.get_image("cast/%s_front.png" % c)
		faces[c] = fi
		fronts[c] = fr
		if unit.get("cast", []).has(c) and fi:
			var info: Dictionary = Person.CAST.get(c, {})
			face_list.append({"tex": ImageTexture.create_from_image(fi), "name": info.get("name", c), "role": info.get("role", "")})
	ui.fill_start(unit, face_list)
	ui.set_start_ready(false, "建立 3D 角色中…")
	await get_tree().process_frame
	for c in codes:
		var p := Person.new()
		p.name = c
		p.setup(c, faces[c], fronts[c])
		people[c] = p
	ui.set_start_ready(false, "載入配音中…")
	if unit.scenes.size() > 0:
		for ln in unit.scenes[0].lines:
			await _load_voice(str(ln.get("v", "")))
	ui.set_start_ready(true, "準備好了！共 %d 個分鏡，請按「開始播放」（記得開喇叭）" % unit.scenes.size())
	_load_rest_voices()
	if shots_mode:
		_run_shots()

func _load_voice(v: String) -> void:
	if v == "" or voices.has(v):
		return
	voices[v] = false
	var s: AudioStreamMP3 = await loader.get_mp3("voice/u/%s.mp3" % v)
	voices[v] = s if s else null

func _load_rest_voices() -> void:
	for sc in unit.scenes:
		for ln in sc.lines:
			await _load_voice(str(ln.get("v", "")))

# ------------------------------------------------------------------ 控制
func _on_start() -> void:
	if started:
		return
	started = true
	ui.hide_start()
	ui.set_hud_visible(true)
	playing = true
	intro = true
	intro_t0 = clock
	ui.set_playing(true)
	loader.post_to_parent({"type": "start", "unit": uid, "source": "anime3d"})

func toggle() -> void:
	if not started:
		return
	if ended:
		replay()
		return
	playing = not playing
	player.stream_paused = not playing
	for p in scene_people.values():
		(p as Person).set_speaking(playing and p == speaker)
	ui.set_playing(playing)

func next_line() -> void:
	if not started or ended or transitioning or intro:
		return
	if line < 0:
		_start_line(0)
		return
	line_done = true
	wait_t = clock - 1.0
	player.stop()

func next_scene() -> void:
	if not started or transitioning:
		return
	if intro:
		intro = false
		_go_scene(0)
		return
	if scene + 1 < unit.scenes.size():
		_go_scene(scene + 1)
	else:
		_end()

func replay() -> void:
	ui.hide_end()
	ended = false
	playing = true
	ui.set_playing(true)
	_go_scene(0)

func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed and not e.echo:
		match e.keycode:
			KEY_SPACE:
				if started:
					toggle()
				else:
					if ui.start_btn and not ui.start_btn.disabled:
						_on_start()
			KEY_RIGHT:
				next_line()
			KEY_PAGEDOWN, KEY_N:
				next_scene()

# ------------------------------------------------------------------ 時間軸
func _estimate(text: String) -> float:
	return clampf(text.length() * 0.24 + 0.8, 2.2, 12.0)

func _process(delta: float) -> void:
	if started and playing and not transitioning:
		_step(delta)
	_frame(delta)

func _step(dt: float) -> void:
	clock += dt
	if intro:
		if clock - intro_t0 > INTRO_AFTER_CLICK:
			intro = false
			_go_scene(0)
		return
	if ended or scene < 0:
		return
	var sc: Dictionary = unit.scenes[scene]
	var since := clock - scene_t0
	if line < 0:
		if since > FIRST_LINE_AT:
			_start_line(0)
		return
	var el := clock - line_t0
	var done := (clock - wait_t > 0.35) if line_done else (el > line_dur + 0.45)
	if not done:
		return
	if line + 1 < sc.lines.size():
		_start_line(line + 1)
	elif scene + 1 < unit.scenes.size():
		_go_scene(scene + 1)
	else:
		_end()

func _end() -> void:
	ended = true
	player.stop()
	for p in scene_people.values():
		(p as Person).set_speaking(false)
		(p as Person).set_gesture("")
	ui.hide_dialog()
	ui.hide_badge()
	ui.show_end(str(unit.get("story_title", "")), embedded)
	var f: Vector3 = set_info.get("focus", Vector3(0, 1, -1))
	director.orbit(f, 3.2, -0.5, 0.5, 1.9, 14.0, 52.0)
	loader.post_to_parent({"type": "end", "unit": uid, "source": "anime3d"})

# ------------------------------------------------------------------ 分鏡
func _go_scene(i: int, with_fade := true) -> void:
	if transitioning:
		return
	transitioning = true
	player.stop()
	if with_fade and world:
		await ui.fade_to(1.0, 0.35).finished
	else:
		ui.fade.color.a = 1.0
	_build_scene(i)
	scene_t0 = clock
	line = -1
	ended = false
	ui.fade_to(0.0, 0.5)
	transitioning = false

func _clear_scene() -> void:
	for p in people.values():
		(p as Person).release_all()
		(p as Person).set_speaking(false)
		(p as Person).set_gesture("")
		(p as Person).fever = 0.0
	for n in temp_props + attached:
		if is_instance_valid(n):
			n.queue_free()
	temp_props.clear()
	attached.clear()
	props.clear()
	for p in actors.get_children():
		actors.remove_child(p)
	scene_people.clear()
	if world:
		world.queue_free()
		world = null

func _build_scene(i: int) -> void:
	var sc: Dictionary = unit.scenes[i]
	var was: Array = prev_cast.duplicate() if i > 0 and i == scene + 1 else []
	_clear_scene()
	scene = i
	shot_n = 0
	speaker = null
	listener = null
	plan = {}
	var has_bed := false
	for c in sc.cast:
		if c.at == "bed":
			has_bed = true
	set_info = SetBuilder.build(str(sc.bg), has_bed)
	world = set_info.node
	add_child(world)
	director.bounds = set_info.bounds
	var marks: Dictionary = set_info.marks
	var used := {}
	var patient: Person = null
	for c in sc.cast:
		var p: Person = people.get(c.who)
		if p == null:
			continue
		actors.add_child(p)
		scene_people[c.who] = p
		if c.at == "bed" and not set_info.bed.is_empty():
			p.set_lying(true)
			var hip: Vector3 = set_info.bed.hip
			var s := p.body.scale.y
			p.place_at(Vector3(hip.x, hip.y - p.hips.position.y * s, hip.z), 0.0)
			patient = p
		else:
			p.set_lying(false)
			var at: String = c.at if marks.has(c.at) else "C"
			var m: Vector3 = marks[at]
			if used.has(at):
				m += Vector3(0.75 * (1.0 if m.x <= 0.0 else -1.0), 0, 0.35)
			used[at] = true
			if i > 0 and not was.has(c.who):
				var away := Vector3(signf(m.x) if absf(m.x) > 0.2 else -1.0, 0, 0.6).normalized()
				p.place_at(m + away * 1.4, 0.0)
				p.walk_to(m)
			else:
				p.place_at(m, 0.0)
	prev_cast = []
	for c in sc.cast:
		prev_cast.append(c.who)
	SetBuilder.add_blanket(set_info, patient != null)
	# 道具
	var surf: Array = set_info.surfaces
	var k := 0
	var has_place := false
	for ln in sc.lines:
		if str(ln.text).find("腋下") >= 0 and (str(ln.text).find("放") >= 0):
			has_place = true
	for code in sc.get("props", []):
		var n := Props3D.make(code)
		if code == "clock" and set_info.points.has("wall_clock"):
			world.add_child(n)
			var xf: Transform3D = set_info.points.wall_clock
			n.global_transform = Transform3D(Basis(), xf.origin - Vector3(0, 0.16, 0))
		elif code == "id_band" and patient:
			patient.hand[1].add_child(n)
			n.position = Vector3(0, -0.005, 0)
			n.rotation = Vector3(PI * 0.5, 0, 0)
			attached.append(n)
		elif code == "ice_pack" and patient and not has_place:
			patient.spine.add_child(n)
			n.position = Vector3(-0.16, 0.38, 0.07)
			n.rotation = Vector3(0, 0, 1.3)
			_wrap(n)
			attached.append(n)
		elif code == "towel" and patient and not has_place:
			n.queue_free()
			continue
		else:
			world.add_child(n)
			var pos: Vector3 = surf[k % surf.size()] if surf.size() > 0 else Vector3(0.3 * k, 0.8, -1.0)
			n.global_position = pos
			n.rotation.y = 0.3 * k - 0.2
			k += 1
		props[code] = n
	# 初始朝向
	for p in scene_people.values():
		_face_group(p, 0.35)
	_look_all_default()
	var n_sc: int = unit.scenes.size()
	ui.show_card(i, n_sc, str(sc.get("title", "")))
	ui.show_point(str(sc.get("point", "")), sc.get("items", []))
	hot = []
	for code in sc.get("props", []):
		hot.append(false)
	_refresh_chips()
	ui.hide_dialog()
	ui.hide_badge()
	# 定場鏡頭
	var f: Vector3 = set_info.focus
	var a0 := -0.55 if i % 2 == 0 else 0.45
	director.orbit(f, 3.1, a0, a0 * 0.15, 1.75, FIRST_LINE_AT + 1.2, 52.0)
	loader.post_to_parent({"type": "scene", "unit": uid, "index": i, "source": "anime3d"})

func _wrap(n: Node3D) -> void:
	if n.get_node_or_null("Wrap"):
		return
	var tm := Mats.fabric(Pal.hsv(Pal.BASE_HUE + 0.02, 0.10, 0.95), 6, Pal.hsv(Pal.BASE_HUE, 0.25, 0.8), 60.0)
	var w := MeshGen.mesh_node(MeshGen.rounded_box(0.23, 0.06, 0.17, 2.4, 20), tm, n, Vector3(0, 0.0225, 0))
	w.name = "Wrap"

func _refresh_chips() -> void:
	var labels: Array = []
	var sc: Dictionary = unit.scenes[scene]
	for code in sc.get("props", []):
		labels.append(Props3D.label_of(code))
	ui.show_props(labels, hot)

func _present() -> Array:
	return scene_people.values()

func _patient() -> Person:
	for p in scene_people.values():
		if (p as Person).lying:
			return p
	return null

func _face_group(p: Person, cam_cheat: float) -> void:
	if p.lying:
		return
	var tgt := Vector3.ZERO
	var n := 0
	for q in scene_people.values():
		if q != p:
			tgt += (q as Person).head_global() if not (q as Person).lying else (q as Person).chest_global()
			n += 1
	if n == 0:
		tgt = p.global_position + Vector3(0, 0, 2)
	else:
		tgt /= n
	if p.walking:
		return
	var d := tgt - p.global_position
	d.y = 0
	var cam_d := Vector3(0, 0, 1)
	var dir := d.normalized().lerp(cam_d, cam_cheat).normalized()
	p.face_yaw = atan2(dir.x, dir.z)

func _look_all_default() -> void:
	for p in scene_people.values():
		var best: Person = null
		var bd := 1e9
		for q in scene_people.values():
			if q == p:
				continue
			var dd: float = (q as Person).global_position.distance_to(p.global_position)
			if dd < bd:
				bd = dd
				best = q
		if best:
			(p as Person).look_at_point(best.head_global())

# ------------------------------------------------------------------ 台詞
func _start_line(i: int) -> void:
	var sc: Dictionary = unit.scenes[scene]
	var ln: Dictionary = sc.lines[i]
	line = i
	line_t0 = clock
	line_done = false
	var text := str(ln.get("text", ""))
	text_full = text
	line_dur = _estimate(text)
	var who := str(ln.get("who", "narrator"))
	if speaker:
		speaker.set_speaking(false)
	speaker = null
	if who != "narrator":
		speaker = people.get(who)
		if speaker and not scene_people.has(who):
			_enter(speaker)
	# 下一句的人還沒進場：先走進來
	if i + 1 < sc.lines.size():
		var nw := str(sc.lines[i + 1].get("who", "narrator"))
		if nw != "narrator" and people.has(nw) and not scene_people.has(nw):
			_enter(people[nw])
	listener = _pick_listener(sc, i)
	plan = _plan(ln, sc)
	_apply_plan(ln)
	# 配音
	player.stop()
	var v := str(ln.get("v", ""))
	var s = voices.get(v)
	if s is AudioStreamMP3:
		player.stream = s
		player.play()
		player.stream_paused = not playing
		line_dur = (s as AudioStreamMP3).get_length() + 0.15
	elif not voices.has(v) and v != "":
		_late_voice(v, scene, i)
	# 介面
	var info: Dictionary = Person.CAST.get(who, {})
	var col: Color = speaker.tag_color if speaker else Pal.ui_mid
	var nm := "旁白" if who == "narrator" else "%s・%s" % [info.get("name", who), info.get("role", "")]
	ui.set_dialog(nm, col, "", who == "narrator")
	var act := str(ln.get("act", ""))
	if act == "wrong" or act == "ok":
		ui.show_badge(act == "ok")
	else:
		ui.hide_badge()
	hot = []
	var mention: Array = plan.get("mention", [])
	for code in sc.get("props", []):
		hot.append(mention.has(code))
	_refresh_chips()
	_choose_shot(ln)
	loader.post_to_parent({"type": "line", "unit": uid, "scene": scene, "line": i, "source": "anime3d"})

func _late_voice(v: String, sci: int, li: int) -> void:
	await _load_voice(v)
	var s = voices.get(v)
	if s is AudioStreamMP3 and scene == sci and line == li and clock - line_t0 < 0.8:
		player.stream = s
		player.play()
		player.stream_paused = not playing
		line_dur = (s as AudioStreamMP3).get_length() + 0.15 + (clock - line_t0)

func _on_voice_end() -> void:
	if line >= 0:
		line_done = true
		wait_t = clock

func _enter(p: Person) -> void:
	actors.add_child(p)
	scene_people[p.code] = p
	p.set_lying(false)
	var marks: Dictionary = set_info.marks
	var taken: Array = []
	for q in scene_people.values():
		if q != p:
			taken.append((q as Person).global_position)
	var best := Vector3(0, 0, 0.6)
	var bd := -1.0
	for key in ["L", "C", "R"]:
		var m: Vector3 = marks[key]
		var md := 1e9
		for tp in taken:
			md = minf(md, Vector3(tp.x, 0, tp.z).distance_to(m))
		if md > bd:
			bd = md
			best = m
	p.place_at(set_info.door, 0.0)
	p.walk_to(best)

func _pick_listener(sc: Dictionary, i: int) -> Person:
	var who := str(sc.lines[i].get("who", ""))
	for k in range(i - 1, -1, -1):
		var w := str(sc.lines[k].get("who", ""))
		if w != who and w != "narrator" and scene_people.has(w):
			return scene_people[w]
	for k in range(i + 1, sc.lines.size()):
		var w2 := str(sc.lines[k].get("who", ""))
		if w2 != who and w2 != "narrator" and people.has(w2):
			if scene_people.has(w2):
				return scene_people[w2]
	var pt := _patient()
	if pt and pt.code != who:
		return pt
	for p in scene_people.values():
		if (p as Person).code != who:
			return p
	return null

## 依台詞文字＋act 決定動作
func _plan(ln: Dictionary, sc: Dictionary) -> Dictionary:
	var text := str(ln.get("text", ""))
	var act := str(ln.get("act", "talk"))
	var who := str(ln.get("who", "narrator"))
	var codes: Array = sc.get("props", []).duplicate()
	for extra in ["ice_pack", "towel", "record", "basin", "alcohol", "soap"]:
		if not codes.has(extra):
			codes.append(extra)
	var mention := Props3D.mentioned(text, codes)
	var res := {"actor": speaker, "g": "talk", "target": null, "prop": "", "side": -1, "prop2": "", "side2": 1,
		"look": null, "look_first": null, "walk": null, "face": null, "mention": mention, "nod": act == "nod", "insert": null}
	var actor: Person = speaker
	var pt := _patient()
	if who == "narrator":
		actor = null
		res.g = ""
		# 旁白描述動作 → 現場的照服員／護理師演出來
		var cand: Person = null
		for p in scene_people.values():
			if not (p as Person).lying and ((p as Person).code.begins_with("cg") or (p as Person).code.begins_with("nurse")):
				if cand == null or (p as Person).code.begins_with("cg"):
					cand = p
		if cand and (text.find("腋下") >= 0 or text.find("洗") >= 0 or text.find("記") >= 0):
			actor = cand
		res.actor = actor
		if actor == null:
			return res
	if actor and actor.lying:
		res.g = "talk"
		return res
	var has_sink: bool = set_info.points.has("sink")
	if text.find("洗手液") >= 0 or (text.find("洗乾淨") >= 0 and has_sink and not mention.has("ice_pack")):
		res.g = "wash"
		if has_sink:
			res.walk = set_info.points.sink_stand
			res.face = set_info.points.sink
			res.insert = set_info.points.sink
		return res
	if who == "narrator" and (text.find("洗一次手") >= 0 or text.find("洗手") >= 0):
		res.g = "wash"
		return res
	if text.find("腋下") >= 0 and pt and actor:
		var side := 1 if actor.global_position.x > pt.global_position.x else -1
		var placed := props.has("ice_pack") and (props.ice_pack as Node3D).get_parent() == pt.spine
		res.target = pt.armpit_global(side)
		res.look = res.target
		res.insert = res.target
		if placed:
			res.g = "support"
		else:
			res.g = "place"
			res.prop = "ice_pack"
		return res
	if text.find("冰箱") >= 0 and set_info.points.has("fridge"):
		res.g = "point"
		res.target = set_info.points.fridge
		res.look = res.target
		return res
	if text.find("包") >= 0 and mention.has("ice_pack"):
		if act == "point" and props.has("towel"):
			res.g = "point"
			res.target = (props.towel as Node3D).global_position + Vector3(0, 0.05, 0)
			res.look = res.target
			return res
		res.g = "wrap"
		res.prop = "ice_pack"
		res.side = 1
		return res
	if text.find("清水") >= 0:
		res.g = "rinse"
		res.prop = "ice_pack"
		res.side = 1
		if props.has("basin"):
			res.look = (props.basin as Node3D).global_position
		return res
	if text.find("酒精") >= 0 and text.find("擦") >= 0:
		res.g = "wipe"
		res.prop = "ice_pack"
		res.side = 1
		res.prop2 = "alcohol"
		res.side2 = -1
		return res
	if text.find("記下") >= 0 or text.find("寫") >= 0:
		res.g = "write"
		res.prop = "record"
		res.side = 1
		if props.has("clock") and (text.find("時間") >= 0 or text.find("點") >= 0):
			res.look_first = (props.clock as Node3D).global_position + Vector3(0, 0.16, 0)
			res.insert = res.look_first
		return res
	if text.find("手圈") >= 0 and pt:
		res.g = "point"
		res.target = pt.wrist_global(1)
		res.look = res.target
		res.insert = res.target
		return res
	match act:
		"wrong":
			res.g = "wrong"
			if mention.has("ice_pack"):
				res.g = "offer"
				res.prop = "ice_pack"
		"ok":
			res.g = "ok"
		"nod":
			res.g = "nod"
		"point":
			res.g = "point"
			if text.find("洗手") >= 0 and has_sink:
				res.target = set_info.points.sink
			elif mention.size() > 0 and props.has(mention.back()):
				res.target = (props[mention.back()] as Node3D).global_position + Vector3(0, 0.05, 0)
			elif pt and pt != actor:
				res.target = pt.chest_global()
			elif listener:
				res.target = listener.head_global()
			else:
				res.target = actor.global_position + actor.global_transform.basis.z * 1.0 + Vector3(0, 1.2, 0)
		_:
			res.g = "talk"
			if text.find("怎麼辦") >= 0:
				res.g = "plead"
			elif scene == unit.scenes.size() - 1 and (shot_n % 2 == 1):
				res.g = "present"
	return res

func _get_prop(code: String) -> Node3D:
	if props.has(code) and is_instance_valid(props[code]):
		return props[code]
	var t := Props3D.make(code)
	world.add_child(t)
	temp_props.append(t)
	props[code] = t
	return t

func _apply_plan(ln: Dictionary) -> void:
	var actor: Person = plan.actor
	var pt := _patient()
	for p in scene_people.values():
		var q: Person = p
		var keep_wash: bool = q.gesture == "wash" and set_info.points.has("sink") and q.global_position.distance_to(set_info.points.sink_stand) < 0.3
		if q != actor:
			if not keep_wash:
				q.release_all()
				q.set_gesture("")
			q.nodding = false
		q.set_speaking(q == speaker and playing)
	if speaker:
		speaker.set_speaking(playing)
	if actor:
		# 不需要的道具放回去
		var need := [plan.prop, plan.prop2]
		for s in actor.held.keys():
			var h: Dictionary = actor.held[s]
			var code := str((h.node as Node3D).get_meta("code", ""))
			if not need.has(code):
				actor.release(s)
		if plan.prop != "":
			var n := _get_prop(plan.prop)
			if not (actor.held.has(plan.side) and actor.held[plan.side].node == n):
				if n.get_parent() and n.get_parent() != world and not temp_props.has(n):
					pass
				actor.grab(n, plan.side)
		if plan.prop2 != "":
			var n2 := _get_prop(plan.prop2)
			if not (actor.held.has(plan.side2) and actor.held[plan.side2].node == n2):
				actor.grab(n2, plan.side2)
		var tgt: Vector3 = plan.target if plan.target != null else Vector3.ZERO
		actor.set_gesture(plan.g, tgt)
		actor.nodding = plan.nod
		if plan.walk != null:
			actor.walk_to(plan.walk)
			actor.set_meta("face_after", plan.face)
		elif plan.g in ["place", "support", "point"] and plan.target != null:
			var d: Vector3 = plan.target - actor.global_position
			d.y = 0
			if d.length() > 0.1:
				actor.face_yaw = atan2(d.x, d.z)
		elif listener and not actor.walking:
			var d2 := listener.global_position - actor.global_position
			d2.y = 0
			var dir := d2.normalized().lerp(Vector3(0, 0, 1), 0.38).normalized()
			actor.face_yaw = atan2(dir.x, dir.z)
	# 視線
	for p in scene_people.values():
		var q: Person = p
		if q == actor:
			if plan.look != null:
				q.look_at_point(plan.look)
			elif listener and listener != q:
				q.look_at_point(listener.head_global())
		elif actor:
			if plan.g in ["place", "support"] and plan.target != null and q != pt:
				q.look_at_point(plan.target)
			else:
				q.look_at_point(actor.head_global())
			if not q.lying and not q.walking and q.gesture != "wash":
				var d3 := actor.global_position - q.global_position
				d3.y = 0
				var dir3 := d3.normalized().lerp(Vector3(0, 0, 1), 0.3).normalized()
				q.face_yaw = atan2(dir3.x, dir3.z)

# ------------------------------------------------------------------ 鏡頭
func _choose_shot(ln: Dictionary) -> void:
	shot_n += 1
	var dur := line_dur + 0.6
	var who := str(ln.get("who", "narrator"))
	var act := str(ln.get("act", ""))
	var g: String = plan.get("g", "")
	var actor: Person = plan.actor
	# 特寫插入（洗手、放冰枕、手圈、看時鐘）
	if plan.insert != null and (actor != null):
		var tp: Vector3 = plan.insert
		var side := Vector3(0.55, 0.30, 0.95).normalized()
		if g == "wash":
			var stand: Vector3 = set_info.points.sink_stand
			director.move(tp + Vector3(1.05, 0.55, 0.85), tp + Vector3(0.75, 0.45, 0.65), tp + Vector3(0, 0.15, 0.25), tp + Vector3(0, 0.12, 0.25), dur, 46, 42)
			return
		if g in ["place", "support"]:
			var off := Vector3(0.9 if actor.global_position.x < tp.x else -0.9, 0.55, 0.75)
			director.move(tp + off * 1.15, tp + off * 0.85, tp + Vector3(0, 0.0, 0), tp, dur, 46, 40)
			return
		if plan.look_first != null:
			director.move(tp + Vector3(0.25, -0.1, 1.4), tp + Vector3(0.15, -0.08, 0.9), tp, tp, dur * 0.9, 40, 36)
			return
		director.move(tp + side * 1.0, tp + side * 0.7, tp, tp, dur, 44, 40)
		return
	if who == "narrator" or actor == null:
		_wide(dur)
		return
	var sp := actor
	var head := sp.head_global()
	var push := act in ["point", "ok", "wrong"] or g in ["wrap", "rinse", "wipe", "write", "offer"]
	var lh := listener.head_global() if listener else head + Vector3(0, 0, 1)
	if sp.lying:
		var a := head + Vector3(0.55, 0.22, 1.15)
		director.move(a, a.lerp(head, 0.18), head - Vector3(0, 0.05, 0), head - Vector3(0, 0.06, 0), dur, 44, 42)
		return
	if push:
		var f := _front_dir(sp)
		var p0 := head + f * 1.75 + Vector3(0, -0.05, 0)
		var p1 := head + f * 1.05 + Vector3(0, -0.02, 0)
		var look0 := head - Vector3(0, 0.28, 0)
		var look1 := head - Vector3(0, 0.20, 0)
		if g == "point" and plan.target != null:
			var mid: Vector3 = (head + (plan.target as Vector3)) * 0.5
			var axis: Vector3 = (plan.target as Vector3) - head
			axis.y = 0
			var perp := axis.cross(Vector3.UP).normalized()
			if perp.z < 0:
				perp = -perp
			var dist := maxf(1.6, axis.length() * 1.2 + 0.9)
			director.move(mid + perp * dist + Vector3(0, 0.2, 0), mid + perp * (dist - 0.3) + Vector3(0, 0.15, 0), mid - Vector3(0, 0.15, 0), mid - Vector3(0, 0.12, 0), dur, 48, 46)
			return
		director.move(p0, p1, look0, look1, dur, 46, 44)
		return
	var k := shot_n % 3
	if k == 1 and listener and listener != sp and not listener.lying:
		# 越肩：從聽的人肩後看說話的人
		var d := head - lh
		d.y = 0
		d = d.normalized()
		var side := d.cross(Vector3.UP).normalized()
		var cand1 := lh - d * 0.55 + side * 0.32 + Vector3(0, 0.04, 0)
		var cand2 := lh - d * 0.55 - side * 0.32 + Vector3(0, 0.04, 0)
		var c := cand1 if cand1.z > cand2.z else cand2
		director.move(c, c + d * 0.12, head - Vector3(0, 0.16, 0), head - Vector3(0, 0.15, 0), dur, 44, 42)
		return
	if k == 2 and listener and listener != sp:
		_two_shot(sp, listener, dur)
		return
	var f2 := _front_dir(sp)
	var q0 := head + f2 * 1.45
	director.move(q0, head + f2 * 1.2, head - Vector3(0, 0.24, 0), head - Vector3(0, 0.22, 0), dur, 46, 44)

func _front_dir(p: Person) -> Vector3:
	var yaw := p.face_yaw
	var f := Vector3(sin(yaw), 0, cos(yaw))
	# 往鏡頭方向偏一點（3/4 側臉）
	f = f.lerp(Vector3(0, 0, 1), 0.35).normalized()
	f = f.rotated(Vector3.UP, 0.25 if (shot_n % 2 == 0) else -0.25)
	return f

func _two_shot(a: Person, b: Person, dur: float) -> void:
	var ha := a.head_global()
	var hb := b.head_global() if not b.lying else b.chest_global()
	var mid := (ha + hb) * 0.5
	var axis := hb - ha
	axis.y = 0
	var perp := axis.cross(Vector3.UP).normalized()
	if perp.z < 0:
		perp = -perp
	var dist := maxf(1.9, axis.length() * 1.25 + 1.0)
	var p0 := mid + perp * dist + Vector3(0, 0.15, 0) + axis.normalized() * 0.25
	var p1 := p0 - axis.normalized() * 0.35
	director.move(p0, p1, mid - Vector3(0, 0.25, 0), mid - Vector3(0, 0.22, 0), dur, 50, 48)

func _wide(dur: float) -> void:
	var c := Vector3.ZERO
	var n := 0
	for p in scene_people.values():
		c += (p as Person).head_global()
		n += 1
	var f: Vector3 = set_info.focus
	if n > 0:
		c = (c / n).lerp(f, 0.3)
	else:
		c = f
	var a := 0.35 if shot_n % 2 == 0 else -0.35
	var p0 := c + Vector3(sin(a) * 3.0, 0.55, cos(a) * 3.0)
	var p1 := c + Vector3(sin(a * 0.6) * 2.6, 0.5, cos(a * 0.6) * 2.6)
	director.move(p0, p1, c - Vector3(0, 0.2, 0), c - Vector3(0, 0.15, 0), dur, 52, 50)

# ------------------------------------------------------------------ 每格更新
func _frame(delta: float) -> void:
	if not started or scene < 0 or unit.is_empty():
		return
	var sc: Dictionary = unit.scenes[scene]
	var n_sc: int = unit.scenes.size()
	var frac := float(scene) / n_sc
	if line >= 0:
		frac += float(line + 1) / sc.lines.size() / n_sc
	ui.set_progress(scene, n_sc, frac)
	if line >= 0 and not ended:
		var el := clock - line_t0
		var shown := int(ceil(text_full.length() * clampf(el / maxf(0.6, line_dur * 0.85), 0.0, 1.0)))
		if shots_mode:
			shown = text_full.length()
		ui.dialog_text.text = text_full.substr(0, shown)
		# 先看時鐘再寫
		var actor: Person = plan.get("actor")
		if actor and plan.get("look_first") != null:
			if el < line_dur * 0.45:
				actor.look_at_point(plan.look_first)
			elif listener:
				actor.look_at_point(listener.head_global())
		# 把冰枕放到病人腋下
		if actor and plan.get("g", "") == "place" and el > 1.5 and not plan.get("placed", false):
			plan.placed = true
			var pt := _patient()
			if pt and actor.held.has(plan.side):
				var node: Node3D = actor.held[plan.side].node
				var side := 1 if actor.global_position.x > pt.global_position.x else -1
				actor.held.erase(plan.side)
				node.get_parent().remove_child(node)
				pt.spine.add_child(node)
				node.position = Vector3(0.16 * side, 0.38, 0.07)
				node.rotation = Vector3(0, 0, -1.3 * side)
				node.set_meta("held", false)
				if props.has("towel"):
					(props.towel as Node3D).visible = false
				_wrap(node)
				attached.append(node)
				actor.set_gesture("support", pt.armpit_global(side))
		if speaker and not shots_mode:
			var hp := speaker.head_global() + Vector3(0, 0.22, 0)
			if not director.is_behind(hp):
				ui.place_badge(director.screen_pos(hp))
	# 走到定點後轉向
	for p in scene_people.values():
		var q: Person = p
		if not q.walking and q.has_meta("face_after"):
			var fp = q.get_meta("face_after")
			q.remove_meta("face_after")
			if fp != null:
				var d: Vector3 = fp - q.global_position
				d.y = 0
				q.face_yaw = atan2(d.x, d.z)
	# 道具高亮、時鐘秒針
	var codes: Array = sc.get("props", [])
	for i in range(codes.size()):
		if props.has(codes[i]):
			var n: Node3D = props[codes[i]]
			if is_instance_valid(n):
				Props3D.set_highlight(n, i < hot.size() and hot[i], clock)
				if n.has_meta("tick"):
					(n.get_meta("tick") as Node3D).rotation.z = -TAU * fmod(Time.get_ticks_msec() / 60000.0, 1.0)

# ------------------------------------------------------------------ 截圖測試（--shots）
func _run_shots() -> void:
	var out := ProjectSettings.globalize_path("res://shots/")
	DirAccess.make_dir_recursive_absolute(out)
	await _wait(0.6)
	await _snap(out + "00_start.png")
	var plan_list := [[0, -1, 1.0], [0, 2, 1.8], [1, 0, 1.6], [2, 2, 2.2], [3, 2, 1.8], [4, 0, 1.6], [4, 2, 1.6], [5, 0, 2.0], [5, 3, 1.8], [6, 0, 1.6], [7, 1, 1.6], [8, 2, 1.6], [9, 3, 1.6]]
	_on_start()
	intro = false
	for it in plan_list:
		var si: int = it[0]
		var li: int = it[1]
		playing = true
		await _go_scene(si, false)
		if li >= 0:
			for k in range(li + 1):
				_start_line(k)
				if k < li:
					await _wait(0.3 if k < li - 1 else 0.8)
		player.stop()
		playing = false
		if speaker:
			speaker.set_speaking(true)
		await _wait(float(it[2]))
		await _snap(out + "%02d_s%d_l%d.png" % [plan_list.find(it) + 1, si + 1, li + 1])
	_end()
	await _wait(1.5)
	await _snap(out + "99_end.png")
	get_tree().quit()

func _wait(s: float) -> void:
	var t0 := Time.get_ticks_msec()
	while Time.get_ticks_msec() - t0 < int(s * 1000.0):
		clock += get_process_delta_time()
		await get_tree().process_frame

func _snap(path: String) -> void:
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	img.save_png(path)
	print("截圖 ", path)
