class_name Pal
## 相對配色：全部顏色都從同一組「醫院青綠＋暖奶油木色」基調推出來，
## 角色制服顏色從立繪取樣後，再用 HSV 壓進同一個飽和度／明度帶，避免刺眼的原色。

const BASE_HUE := 0.47          # 青綠（約 170 度）
const WARM_HUE := 0.09          # 暖木／琥珀（互補的暖色）

static func hsv(h: float, s: float, v: float, a: float = 1.0) -> Color:
	return Color.from_hsv(fposmod(h, 1.0), clampf(s, 0, 1), clampf(v, 0, 1), a)

# 場景
static var wall := hsv(BASE_HUE, 0.10, 0.90)          # 淡青灰牆
static var wall_accent := hsv(BASE_HUE, 0.22, 0.74)   # 腰牆青綠
static var wall_night := hsv(BASE_HUE + 0.06, 0.18, 0.55)
static var floor_c := hsv(WARM_HUE, 0.12, 0.74)       # 暖灰米色塑膠地板
static var floor_speck := hsv(BASE_HUE, 0.10, 0.48)
static var wood := hsv(WARM_HUE, 0.32, 0.78)          # 淺木紋
static var wood_dark := hsv(WARM_HUE - 0.01, 0.42, 0.55)
static var cream := hsv(WARM_HUE + 0.02, 0.10, 0.96)
static var metal := hsv(BASE_HUE + 0.08, 0.05, 0.80)
static var sheet := hsv(BASE_HUE + 0.05, 0.04, 0.96)
static var blanket := hsv(BASE_HUE + 0.04, 0.30, 0.66)
static var blanket2 := hsv(BASE_HUE + 0.04, 0.22, 0.80)
static var curtain := hsv(BASE_HUE, 0.20, 0.82)
static var curtain2 := hsv(BASE_HUE, 0.28, 0.70)
static var amber := hsv(WARM_HUE, 0.55, 0.92)          # 重點強調色

# 介面
static var ui_dark := hsv(BASE_HUE + 0.04, 0.55, 0.24)
static var ui_mid := hsv(BASE_HUE + 0.02, 0.45, 0.42)
static var ui_paper := hsv(WARM_HUE + 0.02, 0.05, 0.98)
static var ui_ink := hsv(BASE_HUE + 0.05, 0.45, 0.16)
static var ui_amber := hsv(WARM_HUE, 0.62, 0.86)
static var ui_ok := hsv(0.36, 0.45, 0.62)
static var ui_ng := hsv(0.01, 0.55, 0.78)

## 衣服顏色：保留色相，把飽和度／明度壓到和諧的帶子裡
static func harmonize(c: Color, s_lo := 0.10, s_hi := 0.58, v_lo := 0.22, v_hi := 0.88) -> Color:
	var h := c.h
	var s := clampf(c.s * 0.92, s_lo, s_hi)
	var v := clampf(c.v, v_lo, v_hi)
	# 非常低飽和的灰白，往基調青綠偏一點點，讓整體更統一
	if c.s < 0.12:
		h = BASE_HUE + 0.05
		s = clampf(c.s, 0.03, 0.10)
	return Color.from_hsv(h, s, v)

## 名牌／對話框的角色色（同一明度帶，夠深可放白字）
static func tag_color(c: Color) -> Color:
	var s := clampf(c.s, 0.35, 0.60)
	var v := clampf(c.v * 0.85, 0.40, 0.58)
	if c.s < 0.15:
		return hsv(BASE_HUE + 0.08, 0.40, 0.48)
	return Color.from_hsv(c.h, s, v)
