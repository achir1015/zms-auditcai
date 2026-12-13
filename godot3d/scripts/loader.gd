class_name AssetLoader
extends Node
## 讀取 app 的 assets（網頁：相對於匯出頁面的 ../；桌面／編輯器：app 的 assets 資料夾）

## 桌面版找不到相對路徑時用這個（可改）
const ASSETS_DIR_FALLBACK := "E:/照顧服務員稽核項目/zms-auditcai/assets/"

var web := false
var base_url := ""
var base_dir := ""
var app_dir := ""

func _init() -> void:
	web = OS.has_feature("web")

func _ready() -> void:
	if web:
		base_url = str(JavaScriptBridge.eval("new URL('../', location.href).href", true))
	else:
		var cands := [
			ProjectSettings.globalize_path("res://").path_join("../assets/"),
			OS.get_executable_path().get_base_dir().path_join("../assets/"),
			OS.get_executable_path().get_base_dir().path_join("assets/"),
			ASSETS_DIR_FALLBACK,
		]
		for c in cands:
			var p := String(c).simplify_path()
			if DirAccess.dir_exists_absolute(p.path_join("units")):
				base_dir = p + "/"
				break
		if base_dir == "":
			base_dir = ASSETS_DIR_FALLBACK
		app_dir = base_dir.path_join("..").simplify_path() + "/"

func unit_id() -> String:
	var u := ""
	if web:
		u = str(JavaScriptBridge.eval("new URLSearchParams(location.search).get('u')||''", true))
	else:
		for a in OS.get_cmdline_user_args():
			if a.begins_with("--u="):
				u = a.substr(4)
	u = u.strip_edges()
	if u == "" or not u.is_valid_int():
		u = "01"
	if u.length() < 2:
		u = "0" + u
	return u

func get_bytes(rel: String, nocache := false) -> PackedByteArray:
	if web:
		var req := HTTPRequest.new()
		req.use_threads = false
		req.timeout = 30.0
		add_child(req)
		var url := base_url + rel
		if nocache:
			url += "?t=" + str(Time.get_ticks_msec())
		if req.request(url) != OK:
			req.queue_free()
			return PackedByteArray()
		var res: Array = await req.request_completed
		req.queue_free()
		if int(res[0]) == HTTPRequest.RESULT_SUCCESS and int(res[1]) == 200:
			return res[3]
		return PackedByteArray()
	var p := base_dir + rel
	if FileAccess.file_exists(p):
		return FileAccess.get_file_as_bytes(p)
	return PackedByteArray()

func get_json(rel: String) -> Variant:
	var b: PackedByteArray = await get_bytes(rel, true)
	if b.is_empty():
		return null
	return JSON.parse_string(b.get_string_from_utf8())

func get_image(rel: String) -> Image:
	var b: PackedByteArray = await get_bytes(rel)
	if b.is_empty():
		return null
	var img := Image.new()
	var err := ERR_FILE_UNRECOGNIZED
	if rel.ends_with(".png"):
		err = img.load_png_from_buffer(b)
	elif rel.ends_with(".webp"):
		err = img.load_webp_from_buffer(b)
	elif rel.ends_with(".jpg"):
		err = img.load_jpg_from_buffer(b)
	if err != OK:
		return null
	return img

func get_mp3(rel: String) -> AudioStreamMP3:
	var b: PackedByteArray = await get_bytes(rel)
	if b.size() < 64:
		return null
	var s := AudioStreamMP3.new()
	s.data = b
	if s.get_length() <= 0.05:
		return null
	return s

func post_to_parent(msg: Dictionary) -> void:
	if not web:
		return
	var js := "try{var m=%s;(window.parent&&window.parent!==window?window.parent:window).postMessage(m,'*');window.dispatchEvent(new CustomEvent('anime3d',{detail:m}));}catch(e){}" % JSON.stringify(msg)
	JavaScriptBridge.eval(js, true)

func embedded() -> bool:
	if not web:
		return false
	return bool(JavaScriptBridge.eval("window.parent!==window", true))
