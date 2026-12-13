class_name PlayerUI
extends CanvasLayer
## 播放器介面：開始畫面、分鏡標題卡、稽核重點橫幅、對話框（名牌＋逐字）、道具標籤、控制列、進度、片尾

signal start_pressed
signal toggle_pressed
signal next_line_pressed
signal next_scene_pressed
signal replay_pressed
signal quiz_pressed

var root: Control
var fade: ColorRect
var dialog: PanelContainer
var dialog_text: Label
var name_tag: PanelContainer
var name_label: Label
var point_panel: PanelContainer
var point_label: Label
var point_head: Label
var card: Control
var card_num: Label
var card_title: Label
var chips: HBoxContainer
var play_btn: Button
var prog_label: Label
var prog_bar: ProgressBar
var total_bar: ColorRect
var total_bg: ColorRect
var badge: PanelContainer
var badge_label: Label
var start_layer: Control
var start_btn: Button
var start_status: Label
var end_layer: Control
var quiz_btn: Button
var controls: HBoxContainer
var _point_t := -1.0
var _card_t := -1.0
var _badge_t := -1.0

func _ready() -> void:
	layer = 10
	root = Control.new()
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.theme = UiKit.theme
	add_child(root)

	fade = ColorRect.new()
	fade.color = Color(0.03, 0.07, 0.08, 0.0)
	fade.set_anchors_preset(Control.PRESET_FULL_RECT)
	fade.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(fade)

	_build_point()
	_build_card()
	_build_dialog()
	_build_controls()
	_build_badge()
	_build_end()
	_build_start()

# ------------------------------------------------------------------ 稽核重點橫幅
func _build_point() -> void:
	point_panel = PanelContainer.new()
	point_panel.add_theme_stylebox_override("panel", _point_style())
	point_panel.position = Vector2(22, 22)
	point_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 2)
	point_head = UiKit.label("稽核重點", 18, Pal.ui_amber.darkened(0.25), true)
	point_label = UiKit.label("", 26, Pal.ui_ink, true)
	v.add_child(point_head)
	v.add_child(point_label)
	point_panel.add_child(v)
	point_panel.modulate.a = 0.0
	root.add_child(point_panel)

func _point_style() -> StyleBoxFlat:
	var s := UiKit.box(Color(Pal.ui_paper, 0.94), 16)
	s.border_width_left = 10
	s.border_color = Pal.ui_amber
	s.content_margin_left = 26
	s.content_margin_right = 24
	s.content_margin_top = 10
	s.content_margin_bottom = 12
	return s

func show_point(text: String, items: Array) -> void:
	point_label.text = text
	point_head.text = "稽核重點" + ("　題號 " + "、".join(items) if items.size() > 0 else "")
	_point_t = 0.0
	point_panel.reset_size()

# ------------------------------------------------------------------ 分鏡標題卡
func _build_card() -> void:
	card = Control.new()
	card.set_anchors_preset(Control.PRESET_FULL_RECT)
	card.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var band := ColorRect.new()
	band.color = Color(Pal.ui_dark, 0.78)
	band.anchor_left = 0
	band.anchor_right = 1
	band.anchor_top = 0.5
	band.anchor_bottom = 0.5
	band.offset_top = -66
	band.offset_bottom = 52
	band.mouse_filter = Control.MOUSE_FILTER_IGNORE
	card.add_child(band)
	var v := VBoxContainer.new()
	v.set_anchors_preset(Control.PRESET_FULL_RECT)
	v.alignment = BoxContainer.ALIGNMENT_CENTER
	v.mouse_filter = Control.MOUSE_FILTER_IGNORE
	band.add_child(v)
	card_num = UiKit.label("", 24, Pal.ui_amber.lightened(0.25), true)
	card_num.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	card_title = UiKit.label("", 42, Color.WHITE, true)
	card_title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(card_num)
	v.add_child(card_title)
	card.modulate.a = 0.0
	root.add_child(card)

func show_card(i: int, n: int, title: String) -> void:
	card_num.text = "分鏡 %d／%d" % [i + 1, n]
	card_title.text = title
	_card_t = 0.0

# ------------------------------------------------------------------ 對話框
func _build_dialog() -> void:
	dialog = PanelContainer.new()
	dialog.anchor_left = 0
	dialog.anchor_right = 1
	dialog.anchor_top = 1
	dialog.anchor_bottom = 1
	dialog.offset_left = 70
	dialog.offset_right = -70
	dialog.offset_top = -186
	dialog.offset_bottom = -34
	dialog.mouse_filter = Control.MOUSE_FILTER_IGNORE
	dialog_text = UiKit.label("", 32, Pal.ui_ink, true)
	dialog_text.autowrap_mode = TextServer.AUTOWRAP_ARBITRARY
	dialog_text.vertical_alignment = VERTICAL_ALIGNMENT_TOP
	dialog_text.add_theme_constant_override("line_spacing", 6)
	dialog.add_child(dialog_text)
	root.add_child(dialog)
	name_tag = PanelContainer.new()
	name_tag.mouse_filter = Control.MOUSE_FILTER_IGNORE
	name_label = UiKit.label("", 23, Color.WHITE, true)
	name_tag.add_child(name_label)
	root.add_child(name_tag)
	dialog.visible = false
	name_tag.visible = false

func set_dialog(name: String, col: Color, text: String, narrator: bool) -> void:
	dialog.visible = true
	var s := UiKit.box(Color(Pal.ui_dark, 0.86) if narrator else Color(Pal.ui_paper, 0.96), 22, 0 if narrator else 4, col, 14)
	s.content_margin_left = 38
	s.content_margin_right = 38
	s.content_margin_top = 34
	s.content_margin_bottom = 14
	dialog.add_theme_stylebox_override("panel", s)
	dialog_text.text = text
	dialog_text.add_theme_color_override("font_color", Color(0.97, 0.98, 0.98) if narrator else Pal.ui_ink)
	var ns := UiKit.box(col, 22, 0, Color.TRANSPARENT, 4)
	ns.content_margin_left = 20
	ns.content_margin_right = 20
	ns.content_margin_top = 5
	ns.content_margin_bottom = 7
	name_tag.add_theme_stylebox_override("panel", ns)
	name_label.text = name
	name_tag.visible = true
	name_tag.reset_size()

func hide_dialog() -> void:
	dialog.visible = false
	name_tag.visible = false

# ------------------------------------------------------------------ 控制列、道具標籤、進度
func _build_controls() -> void:
	var box := VBoxContainer.new()
	box.anchor_left = 1
	box.anchor_right = 1
	box.offset_left = -520
	box.offset_right = -20
	box.offset_top = 18
	box.alignment = BoxContainer.ALIGNMENT_BEGIN
	box.add_theme_constant_override("separation", 10)
	root.add_child(box)
	controls = HBoxContainer.new()
	controls.alignment = BoxContainer.ALIGNMENT_END
	controls.add_theme_constant_override("separation", 8)
	box.add_child(controls)
	play_btn = UiKit.button("暫停", 19, Pal.ui_dark, Color.WHITE)
	play_btn.custom_minimum_size = Vector2(86, 40)
	play_btn.pressed.connect(func(): toggle_pressed.emit())
	var nl := UiKit.button("下一句", 19, Pal.ui_mid, Color.WHITE)
	nl.custom_minimum_size = Vector2(86, 40)
	nl.pressed.connect(func(): next_line_pressed.emit())
	var ns := UiKit.button("下一分鏡", 19, Pal.ui_mid, Color.WHITE)
	ns.custom_minimum_size = Vector2(104, 40)
	ns.pressed.connect(func(): next_scene_pressed.emit())
	var pv := VBoxContainer.new()
	pv.add_theme_constant_override("separation", 3)
	prog_label = UiKit.label("分鏡 1／1", 16, Color.WHITE, true)
	prog_label.add_theme_color_override("font_outline_color", Color(Pal.ui_dark, 0.8))
	prog_label.add_theme_constant_override("outline_size", 6)
	prog_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	prog_bar = ProgressBar.new()
	prog_bar.show_percentage = false
	prog_bar.custom_minimum_size = Vector2(120, 8)
	prog_bar.add_theme_stylebox_override("background", UiKit.box(Color(Pal.ui_dark, 0.55), 4, 0, Color.TRANSPARENT, 0))
	prog_bar.add_theme_stylebox_override("fill", UiKit.box(Pal.ui_amber, 4, 0, Color.TRANSPARENT, 0))
	pv.add_child(prog_label)
	pv.add_child(prog_bar)
	controls.add_child(pv)
	controls.add_child(play_btn)
	controls.add_child(nl)
	controls.add_child(ns)
	chips = HBoxContainer.new()
	chips.alignment = BoxContainer.ALIGNMENT_END
	chips.add_theme_constant_override("separation", 8)
	chips.mouse_filter = Control.MOUSE_FILTER_IGNORE
	box.add_child(chips)
	total_bg = ColorRect.new()
	total_bg.color = Color(Pal.ui_dark, 0.5)
	total_bg.anchor_left = 0
	total_bg.anchor_right = 1
	total_bg.anchor_top = 1
	total_bg.anchor_bottom = 1
	total_bg.offset_top = -6
	total_bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(total_bg)
	total_bar = ColorRect.new()
	total_bar.color = Pal.ui_amber
	total_bar.anchor_top = 1
	total_bar.anchor_bottom = 1
	total_bar.offset_top = -6
	total_bar.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(total_bar)

func set_playing(p: bool) -> void:
	play_btn.text = "暫停" if p else "▶ 播放"

func set_progress(scene: int, n: int, frac: float) -> void:
	prog_label.text = "分鏡 %d／%d" % [scene + 1, n]
	prog_bar.max_value = n
	prog_bar.value = scene + 1
	total_bar.anchor_right = clampf(frac, 0.0, 1.0)
	total_bar.offset_right = 0

func show_props(labels: Array, hot: Array) -> void:
	for c in chips.get_children():
		c.queue_free()
	for i in range(labels.size()):
		var p := PanelContainer.new()
		var on: bool = hot[i]
		var s := UiKit.box(Pal.ui_amber if on else Color(Pal.ui_paper, 0.9), 16, 0, Color.TRANSPARENT, 4)
		s.content_margin_left = 14
		s.content_margin_right = 14
		s.content_margin_top = 4
		s.content_margin_bottom = 6
		p.add_theme_stylebox_override("panel", s)
		var l := UiKit.label(("● " if on else "") + str(labels[i]), 18, Pal.ui_ink if not on else Pal.ui_dark.darkened(0.3), true)
		p.add_child(l)
		p.mouse_filter = Control.MOUSE_FILTER_IGNORE
		chips.add_child(p)

# ------------------------------------------------------------------ 做對／做錯標章
func _build_badge() -> void:
	badge = PanelContainer.new()
	badge.mouse_filter = Control.MOUSE_FILTER_IGNORE
	badge_label = UiKit.label("", 26, Color.WHITE, true)
	badge.add_child(badge_label)
	badge.visible = false
	root.add_child(badge)

func show_badge(ok: bool) -> void:
	var s := UiKit.box(Pal.ui_ok if ok else Pal.ui_ng, 30, 3, Color.WHITE, 10)
	s.content_margin_left = 18
	s.content_margin_right = 20
	s.content_margin_top = 4
	s.content_margin_bottom = 8
	badge.add_theme_stylebox_override("panel", s)
	badge_label.text = "○ 做對了" if ok else "× 等一下"
	badge.visible = true
	_badge_t = 0.0

func hide_badge() -> void:
	badge.visible = false
	_badge_t = -1.0

func place_badge(screen: Vector2) -> void:
	badge.reset_size()
	var vs := root.get_viewport_rect().size
	var p := screen - Vector2(badge.size.x * 0.5, badge.size.y + 10)
	p.x = clampf(p.x, 20, vs.x - badge.size.x - 20)
	p.y = clampf(p.y, 120, vs.y - 260)
	badge.position = p

# ------------------------------------------------------------------ 開始畫面
func _build_start() -> void:
	start_layer = Control.new()
	start_layer.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.add_child(start_layer)
	var g := Gradient.new()
	g.set_color(0, Pal.ui_dark.darkened(0.15))
	g.set_color(1, Pal.ui_mid)
	var gt := GradientTexture2D.new()
	gt.gradient = g
	gt.fill_from = Vector2(0, 0)
	gt.fill_to = Vector2(1, 1)
	var bg := TextureRect.new()
	bg.texture = gt
	bg.stretch_mode = TextureRect.STRETCH_SCALE
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	bg.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	start_layer.add_child(bg)
	var v := VBoxContainer.new()
	v.set_anchors_preset(Control.PRESET_FULL_RECT)
	v.alignment = BoxContainer.ALIGNMENT_CENTER
	v.add_theme_constant_override("separation", 14)
	start_layer.add_child(v)
	v.set_meta("faces", true)
	start_status = UiKit.label("載入中…", 20, Color(1, 1, 1, 0.8))
	start_status.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER

func fill_start(unit: Dictionary, faces: Array) -> void:
	var v: VBoxContainer = start_layer.get_child(1)
	for c in v.get_children():
		v.remove_child(c)
		c.queue_free()
	var sub := UiKit.label("單元 %s　%s" % [unit.get("id", ""), unit.get("title", "")], 28, Pal.ui_amber.lightened(0.3), true)
	sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	var tt := UiKit.label(str(unit.get("story_title", "")), 66, Color.WHITE, true)
	tt.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	var app := UiKit.label("資料助秘照顧服務員稽核動漫CAI　3D 動漫", 20, Color(1, 1, 1, 0.78))
	app.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(sub)
	v.add_child(tt)
	v.add_child(app)
	var row := HBoxContainer.new()
	row.alignment = BoxContainer.ALIGNMENT_CENTER
	row.add_theme_constant_override("separation", 26)
	var sh: Shader = load("res://shaders/circle.gdshader")
	for f in faces:
		var col := VBoxContainer.new()
		col.add_theme_constant_override("separation", 6)
		var tr := TextureRect.new()
		tr.texture = f.tex
		tr.custom_minimum_size = Vector2(112, 112)
		tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		tr.stretch_mode = TextureRect.STRETCH_SCALE
		var m := ShaderMaterial.new()
		m.shader = sh
		m.set_shader_parameter("ring", Color.WHITE)
		m.set_shader_parameter("crop", Vector4(0.13, 0.04, 0.74, 0.54))
		tr.material = m
		var nm := UiKit.label(f.name, 20, Color.WHITE, true)
		nm.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		var rl := UiKit.label(f.role, 15, Color(1, 1, 1, 0.75))
		rl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		col.add_child(tr)
		col.add_child(nm)
		col.add_child(rl)
		row.add_child(col)
	var spacer := Control.new()
	spacer.custom_minimum_size = Vector2(0, 12)
	v.add_child(spacer)
	v.add_child(row)
	var spacer2 := Control.new()
	spacer2.custom_minimum_size = Vector2(0, 14)
	v.add_child(spacer2)
	var bc := CenterContainer.new()
	start_btn = UiKit.button("▶ 開始播放", 34, Pal.ui_amber, Pal.ui_dark.darkened(0.3), 34)
	start_btn.custom_minimum_size = Vector2(300, 76)
	start_btn.disabled = true
	start_btn.pressed.connect(func(): start_pressed.emit())
	bc.add_child(start_btn)
	v.add_child(bc)
	v.add_child(start_status)

func set_start_ready(ready: bool, msg: String) -> void:
	start_status.text = msg
	if start_btn:
		start_btn.disabled = not ready

func hide_start() -> void:
	var tw := create_tween()
	tw.tween_property(start_layer, "modulate:a", 0.0, 0.6)
	tw.tween_callback(func(): start_layer.visible = false)

# ------------------------------------------------------------------ 片尾
func _build_end() -> void:
	end_layer = Control.new()
	end_layer.set_anchors_preset(Control.PRESET_FULL_RECT)
	end_layer.visible = false
	root.add_child(end_layer)
	var bg := ColorRect.new()
	bg.color = Color(Pal.ui_dark.darkened(0.3), 0.82)
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	end_layer.add_child(bg)
	var v := VBoxContainer.new()
	v.set_anchors_preset(Control.PRESET_FULL_RECT)
	v.alignment = BoxContainer.ALIGNMENT_CENTER
	v.add_theme_constant_override("separation", 16)
	end_layer.add_child(v)
	var a := UiKit.label("— 完 —", 34, Pal.ui_amber.lightened(0.2), true)
	a.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	a.name = "a"
	var b := UiKit.label("", 54, Color.WHITE, true)
	b.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	b.name = "b"
	var c := UiKit.label("接下來到「③ 測驗」檢查自己學會了沒有", 26, Color(1, 1, 1, 0.9))
	c.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(a)
	v.add_child(b)
	v.add_child(c)
	var row := HBoxContainer.new()
	row.alignment = BoxContainer.ALIGNMENT_CENTER
	row.add_theme_constant_override("separation", 18)
	var rp := UiKit.button("重新播放", 24, Pal.ui_mid, Color.WHITE, 26)
	rp.custom_minimum_size = Vector2(180, 58)
	rp.pressed.connect(func(): replay_pressed.emit())
	quiz_btn = UiKit.button("去測驗", 24, Pal.ui_amber, Pal.ui_dark.darkened(0.3), 26)
	quiz_btn.custom_minimum_size = Vector2(180, 58)
	quiz_btn.pressed.connect(func(): quiz_pressed.emit())
	row.add_child(rp)
	row.add_child(quiz_btn)
	var sp := Control.new()
	sp.custom_minimum_size = Vector2(0, 10)
	v.add_child(sp)
	v.add_child(row)

func show_end(story: String, embedded: bool) -> void:
	(end_layer.get_child(1).get_node("b") as Label).text = story
	quiz_btn.visible = embedded
	end_layer.visible = true
	end_layer.modulate.a = 0.0
	create_tween().tween_property(end_layer, "modulate:a", 1.0, 0.8)

func hide_end() -> void:
	end_layer.visible = false

# ------------------------------------------------------------------ 轉場
func fade_to(a: float, dur: float) -> Tween:
	var tw := create_tween()
	tw.tween_property(fade, "color:a", a, dur)
	return tw

func set_hud_visible(v: bool) -> void:
	controls.get_parent().visible = v
	total_bar.visible = v
	total_bg.visible = v

func _process(delta: float) -> void:
	if name_tag.visible:
		name_tag.position = dialog.position + Vector2(28, -24)
	if _point_t >= 0.0:
		_point_t += delta
		var e := _ease((_point_t - 0.3) * 2.0)
		point_panel.modulate.a = e
		point_panel.position.x = 22 - (1.0 - e) * 70
		var pulse := 1.0 + 0.04 * sin(_point_t * 5.0) * clampf(3.0 - _point_t, 0.0, 1.0)
		point_panel.pivot_offset = Vector2(0, point_panel.size.y * 0.5)
		point_panel.scale = Vector2(pulse, pulse)
	if _card_t >= 0.0:
		_card_t += delta
		var a := 1.0
		if _card_t < 0.25:
			a = _card_t / 0.25
		elif _card_t > 1.25:
			a = maxf(0.0, 1.0 - (_card_t - 1.25) / 0.4)
		card.modulate.a = a
		card_title.position.x = 0.0
		if a <= 0.0 and _card_t > 1.3:
			_card_t = -1.0
	if _badge_t >= 0.0:
		_badge_t += delta
		var s := minf(1.0, _badge_t * 5.0)
		var b := 1.0 + 0.06 * sin(_badge_t * 8.0)
		badge.pivot_offset = badge.size * 0.5
		badge.scale = Vector2(s * b, s * b)

func hide_point() -> void:
	_point_t = -1.0
	point_panel.modulate.a = 0.0

static func _ease(t: float) -> float:
	if t <= 0.0:
		return 0.0
	if t >= 1.0:
		return 1.0
	return 1.0 - pow(1.0 - t, 3.0)
