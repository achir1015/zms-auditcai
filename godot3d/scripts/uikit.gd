class_name UiKit
## 字型與樣式（思源黑體子集；桌面版另外掛完整字型當後備）

static var font_reg: FontVariation
static var font_bold: FontVariation
static var theme: Theme

static func init(full_font_path := "") -> void:
	if font_reg:
		return
	var ff: FontFile = load("res://fonts/NotoSansTC-sub.ttf")
	if full_font_path != "" and FileAccess.file_exists(full_font_path):
		var full := FontFile.new()
		if full.load_dynamic_font(full_font_path) == OK:
			ff.fallbacks = [full]
	var ts := TextServerManager.get_primary_interface()
	var wght := ts.name_to_tag("wght")
	font_reg = FontVariation.new()
	font_reg.base_font = ff
	font_reg.variation_opentype = {wght: 500}
	font_bold = FontVariation.new()
	font_bold.base_font = ff
	font_bold.variation_opentype = {wght: 800}
	theme = Theme.new()
	theme.default_font = font_reg
	theme.default_font_size = 22

static func box(bg: Color, radius := 18, border := 0, border_c := Color.TRANSPARENT, shadow := 10) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg
	s.set_corner_radius_all(radius)
	s.set_border_width_all(border)
	s.border_color = border_c
	s.shadow_color = Color(0, 0, 0, 0.28)
	s.shadow_size = shadow
	s.shadow_offset = Vector2(0, 3)
	s.anti_aliasing = true
	return s

static func label(text: String, size: int, col: Color, bold := false) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", col)
	if bold:
		l.add_theme_font_override("font", font_bold)
	return l

static func button(text: String, size: int, bg: Color, fg: Color, radius := 14) -> Button:
	var b := Button.new()
	b.text = text
	b.add_theme_font_size_override("font_size", size)
	b.add_theme_font_override("font", font_bold)
	b.add_theme_color_override("font_color", fg)
	b.add_theme_color_override("font_hover_color", fg)
	b.add_theme_color_override("font_pressed_color", fg)
	b.add_theme_color_override("font_focus_color", fg)
	b.add_theme_stylebox_override("normal", box(bg, radius, 0, Color.TRANSPARENT, 6))
	b.add_theme_stylebox_override("hover", box(bg.lightened(0.12), radius, 0, Color.TRANSPARENT, 8))
	b.add_theme_stylebox_override("pressed", box(bg.darkened(0.12), radius, 0, Color.TRANSPARENT, 2))
	b.add_theme_stylebox_override("focus", box(Color.TRANSPARENT, radius, 2, fg.lerp(bg, 0.4), 0))
	b.focus_mode = Control.FOCUS_NONE
	b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	return b
