class_name Mats
## 材質工廠：全部程序化（雜訊紋理由 FastNoiseLite 同步產生，網頁單執行緒也能用）

static var _surf: Shader
static var _surf2: Shader
static var _head: Shader
static var noise_tex: ImageTexture
static var noise_nrm: ImageTexture

static func init() -> void:
	if _surf:
		return
	_surf = load("res://shaders/surf.gdshader")
	_surf2 = load("res://shaders/surf_2s.gdshader")
	_head = load("res://shaders/head.gdshader")
	var fn := FastNoiseLite.new()
	fn.noise_type = FastNoiseLite.TYPE_SIMPLEX_SMOOTH
	fn.frequency = 0.035
	fn.fractal_octaves = 4
	fn.seed = 7
	var img := fn.get_seamless_image(256, 256)
	img.convert(Image.FORMAT_RGBA8)
	var nimg := img.duplicate() as Image
	img.generate_mipmaps()
	noise_tex = ImageTexture.create_from_image(img)
	nimg.bump_map_to_normal_map(5.0)
	nimg.generate_mipmaps()
	noise_nrm = ImageTexture.create_from_image(nimg)

static func surf(params: Dictionary, two_sided := false) -> ShaderMaterial:
	init()
	var m := ShaderMaterial.new()
	m.shader = _surf2 if two_sided else _surf
	m.set_shader_parameter("noise_tex", noise_tex)
	m.set_shader_parameter("noise_nrm", noise_nrm)
	for k in params:
		m.set_shader_parameter(k, params[k])
	return m

static func head(face: Texture2D, skin: Color) -> ShaderMaterial:
	init()
	var m := ShaderMaterial.new()
	m.shader = _head
	m.set_shader_parameter("face_tex", face)
	m.set_shader_parameter("skin", skin)
	return m

static func paint(c: Color, ao := 1.0) -> ShaderMaterial:
	return surf({"base_color": c, "pattern": 0, "scale": 1.0, "roughness_v": 0.85, "normal_amt": 0.06, "normal_scale": 2.0, "floor_ao": ao, "specular_v": 0.3})

static func vinyl(c: Color, speck: Color) -> ShaderMaterial:
	return surf({"base_color": c, "color2": speck, "pattern": 1, "scale": 1.6, "roughness_v": 0.32, "normal_amt": 0.05, "normal_scale": 1.5, "specular_v": 0.55})

static func tiles(c: Color, grout: Color, size := 0.2) -> ShaderMaterial:
	return surf({"base_color": c, "color2": grout, "pattern": 2, "scale": 1.0 / size, "roughness_v": 0.25, "normal_amt": 0.04, "normal_scale": 2.0, "specular_v": 0.6})

static func wood(c: Color, c2: Color) -> ShaderMaterial:
	return surf({"base_color": c, "color2": c2, "pattern": 3, "scale": 2.2, "roughness_v": 0.55, "normal_amt": 0.08, "normal_scale": 4.0, "specular_v": 0.45})

static func metal(c: Color, rough := 0.35) -> ShaderMaterial:
	return surf({"base_color": c, "pattern": 10, "scale": 6.0, "roughness_v": rough, "metallic_v": 0.75, "normal_amt": 0.03, "normal_scale": 8.0, "specular_v": 0.6})

static func plastic(c: Color, rough := 0.45) -> ShaderMaterial:
	return surf({"base_color": c, "pattern": 0, "scale": 3.0, "roughness_v": rough, "normal_amt": 0.02, "normal_scale": 6.0, "specular_v": 0.5, "noise_amt": 0.3})

static func fabric(c: Color, pattern := 8, c2 := Color.WHITE, scale := 18.0, two_sided := false) -> ShaderMaterial:
	return surf({"base_color": c, "color2": c2, "color3": c.darkened(0.25), "pattern": pattern, "scale": scale, "roughness_v": 0.92, "normal_amt": 0.22, "normal_scale": 14.0, "specular_v": 0.25}, two_sided)

static func skin(c: Color) -> ShaderMaterial:
	return surf({"base_color": c, "pattern": 0, "scale": 4.0, "roughness_v": 0.62, "normal_amt": 0.03, "normal_scale": 10.0, "specular_v": 0.3, "noise_amt": 0.25, "sss": 0.06})

static func hair(c: Color) -> ShaderMaterial:
	return surf({"base_color": c, "pattern": 9, "scale": 1.0, "roughness_v": 0.5, "normal_amt": 0.18, "normal_scale": 30.0, "specular_v": 0.45})

static func emissive(c: Color, energy := 1.0) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	m.emission_enabled = true
	m.emission = c
	m.emission_energy_multiplier = energy
	return m

static func glass(c: Color, a := 0.25) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.albedo_color = Color(c, a)
	m.roughness = 0.05
	m.metallic_specular = 0.9
	return m

static func unshaded(c: Color) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.albedo_color = c
	if c.a < 1.0:
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	return m
