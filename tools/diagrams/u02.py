"""單元 02 口腔護理技術 教學圖。函式名稱＝圖名（uNN_xxx），回傳完整 SVG 字串。"""
import math

from make_diagrams import *  # noqa: F401,F403

GUM = "#F2A7B5"; GUM_D = "#D97A8E"; MOUTH = "#8E3B46"; TONGUE = "#E58C98"; TOOTH = "#FFFFFF"; TOOTH_D = "#B8BEC4"
WOOD = "#E8C48E"; WOOD_D = "#B58C4F"


def _kidney(cx, cy, s=1.0, rot=0, rim=True):
    """彎盆（俯視）：腎形，內凹那邊＝小彎，外凸那邊＝大彎。未旋轉時小彎朝右。"""
    d = ("M40,-120 C-10,-150 -110,-140 -120,-40 C-130,60 -80,150 10,140 "
         "C60,134 70,100 52,70 C30,34 22,-30 40,-70 C56,-100 64,-112 40,-120z")
    inner = ("M30,-98 C-10,-122 -92,-112 -100,-36 C-108,48 -68,120 4,118 "
             "C38,114 44,92 32,70 C10,30 2,-34 22,-74 C32,-92 40,-96 30,-98z")
    return (f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})">'
            f'<path d="{d}" fill="url(#steel)" stroke="{STEEL_D}" stroke-width="{4 / s:.1f}"/>'
            + (f'<path d="{inner}" fill="#E3EAEF" stroke="#fff" stroke-width="{4 / s:.1f}" opacity=".9"/>' if rim else "")
            + '</g>')


def u02_basin():
    b = f"""
<!-- 床頭（坐臥姿，床頭搖高） -->
<rect x="320" y="150" width="480" height="570" rx="60" fill="#E4EEF2"/>
<!-- 肩膀、病人服 -->
<path d="M430,580 Q640,510 850,580 L890,720 L390,720z" fill="url(#gown)" stroke="{STEEL_D}" stroke-width="2"/>
<!-- 脖子、臉、頭髮 -->
<rect x="595" y="440" width="90" height="110" rx="30" fill="{SKIN}"/>
<ellipse cx="640" cy="340" rx="128" ry="152" fill="{SKIN}"/>
<path d="M518,300 Q530,180 640,172 Q750,180 762,300 Q740,230 640,222 Q540,230 518,300z" fill="{HAIR}"/>
<circle cx="640" cy="168" r="44" fill="{HAIR}"/>
<path d="M582,332 q22,12 44,0 M654,332 q22,12 44,0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M640,350 q-10,40 6,52" stroke="{SKIN_D}" stroke-width="4" fill="none"/>
<path d="M610,428 q30,14 60,0" stroke="#B55A4C" stroke-width="5" fill="none" stroke-linecap="round"/>
<!-- 塑膠圍巾：下巴及胸前 -->
<path d="M470,520 Q640,600 810,520 L840,690 Q640,740 440,690z" fill="#E9F4FB" stroke="#9CC3DB" stroke-width="4" opacity=".95"/>
<path d="M560,488 Q640,520 720,488 L740,540 Q640,580 540,540z" fill="#E9F4FB" stroke="#9CC3DB" stroke-width="3" opacity=".95"/>
<!-- 彎盆：直立在嘴角下方，小彎（內凹）貼著面頰 -->
{_kidney(486, 452, 0.95, -22)}
<path d="M512,352 C496,396 506,446 540,490" stroke="{RED}" stroke-width="7" fill="none" stroke-linecap="round" transform="translate(-6 0)"/>
{label(504, 400, "小彎處貼近面頰", 90, 250, "start")}
{label(690, 590, "塑膠圍巾鋪在下巴及胸前", 900, 560, "start")}
<text x="40" y="610" class="sm">彎盆在嘴角下方，</text><text x="40" y="645" class="sm">方便病人吐口水</text>
<text x="40" y="560" class="sm">姿勢：坐姿或坐臥姿</text>
<!-- 右上小圖：認識彎盆 -->
<rect x="930" y="100" width="310" height="300" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<text x="1085" y="140" class="sm" text-anchor="middle" style="fill:{TEAL}">認識彎盆（從上往下看）</text>
{_kidney(1060, 262, 0.75, 0)}
<path d="M1093,210 C1080,240 1080,290 1098,320" stroke="{RED}" stroke-width="7" fill="none" stroke-linecap="round"/>
<text x="1112" y="282" class="lab" style="fill:{RED}">小彎</text>
<text x="975" y="392" class="sm" text-anchor="middle" style="fill:{STEEL_D}">大彎</text>
"""
    return page("口腔護理　彎盆與圍巾", b, "稽核題號 05・06・07")


def u02_tongue():
    # 正面張嘴示意：上排牙、下排牙、舌頭；壓舌板包紗布端沾溼，從嘴角（口腔側面）伸入撥開內頰
    cx, cy = 520, 405
    up = "".join(f'<rect x="{cx - 210 + i * 42}" y="{cy - 130 + abs(i - 4.5) ** 2 * 3.2:.0f}" width="38" height="52" rx="12" fill="{TOOTH}" stroke="{TOOTH_D}" stroke-width="2"/>' for i in range(10))
    lo = "".join(f'<rect x="{cx - 210 + i * 42}" y="{cy + 66 - abs(i - 4.5) ** 2 * 3.2:.0f}" width="38" height="48" rx="12" fill="{TOOTH}" stroke="{TOOTH_D}" stroke-width="2"/>' for i in range(10))
    b = f"""
<!-- 臉下半部（只畫嘴部） -->
<ellipse cx="{cx}" cy="{cy}" rx="380" ry="250" fill="{SKIN}"/>
<!-- 嘴唇與口腔 -->
<ellipse cx="{cx}" cy="{cy}" rx="300" ry="185" fill="#C9675F"/>
<ellipse cx="{cx}" cy="{cy}" rx="272" ry="160" fill="{MOUTH}"/>
<!-- 內頰（右側被撥開，露出空間） -->
<path d="M{cx + 200},{cy - 110} Q{cx + 300},{cy} {cx + 200},{cy + 110} Q{cx + 236},{cy} {cx + 200},{cy - 110}z" fill="{GUM}" opacity=".9"/>
<path d="M{cx - 200},{cy - 110} Q{cx - 262},{cy} {cx - 200},{cy + 110} Q{cx - 236},{cy} {cx - 200},{cy - 110}z" fill="{GUM}" opacity=".9"/>
<!-- 牙齦 -->
<path d="M{cx - 220},{cy - 72} Q{cx},{cy - 170} {cx + 220},{cy - 72}" stroke="{GUM}" stroke-width="40" fill="none"/>
<path d="M{cx - 220},{cy + 82} Q{cx},{cy + 170} {cx + 220},{cy + 82}" stroke="{GUM}" stroke-width="40" fill="none"/>
{up}
{lo}
<!-- 舌頭 -->
<ellipse cx="{cx}" cy="{cy + 40}" rx="140" ry="62" fill="{TONGUE}"/>
<path d="M{cx},{cy + 10} v50" stroke="#C96B79" stroke-width="4"/>
<!-- 壓舌板：從右側嘴角伸入，包紗布端在內頰與牙齒之間 -->
<rect x="{cx + 230}" y="{cy - 18}" width="420" height="36" rx="12" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="3"/>
<rect x="{cx + 150}" y="{cy - 30}" width="140" height="60" rx="26" fill="#FDFDFD" stroke="#9FB0BC" stroke-width="3"/>
<path d="M{cx + 170},{cy - 26} l20,52 M{cx + 200},{cy - 28} l20,56 M{cx + 230},{cy - 28} l20,56 M{cx + 260},{cy - 26} l18,48" stroke="#D6DEE4" stroke-width="3"/>
<path d="M{cx + 172},{cy + 44} q-8,14 0,20 q8,-6 0,-20z M{cx + 214},{cy + 48} q-8,14 0,20 q8,-6 0,-20z" fill="#5AA7DE"/>
<!-- 撥開內頰（向外） -->
<path d="M{cx + 250},{cy - 120} q80,0 90,50" stroke="{TEAL}" stroke-width="7" fill="none"/>
<path d="M{cx + 326},{cy - 78} L{cx + 354},{cy - 78} L{cx + 340},{cy - 52}z" fill="{TEAL}"/>
<!-- 分開上下排牙齒 -->
<line x1="{cx - 100}" y1="{cy - 20}" x2="{cx - 100}" y2="{cy - 80}" stroke="{TEAL}" stroke-width="7"/>
<path d="M{cx - 116},{cy - 70} L{cx - 100},{cy - 96} L{cx - 84},{cy - 70}z" fill="{TEAL}"/>
<line x1="{cx - 100}" y1="{cy + 10}" x2="{cx - 100}" y2="{cy + 62}" stroke="{TEAL}" stroke-width="7"/>
<path d="M{cx - 116},{cy + 54} L{cx - 100},{cy + 80} L{cx - 84},{cy + 54}z" fill="{TEAL}"/>
{label(cx + 200, cy + 30, "包紗布端先沾溼", 900, 640, "start")}
{label(cx + 470, cy + 20, "手持壓舌板", 1060, 560, "start")}
<text x="{cx + 330}" y="{cy - 140}" class="sm" style="fill:{TEAL}">撥開內頰</text>
{label(cx - 116, cy - 8, "分開上下排牙齒", 60, 170, "start")}
<!-- 步驟 -->
<rect x="30" y="580" width="560" height="120" rx="16" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<text x="50" y="622" class="sm">① 包紗布端先沾溼　② 由口腔側面輕輕伸入</text>
<text x="50" y="672" class="sm">③ 撥開內頰　　　　④ 分開上下排牙齒</text>
"""
    return page("口腔檢查　壓舌板由側面伸入", b, "稽核題號 08")


def _arch(cx, cy, upper=True):
    """牙弓（咬合面俯視）：外圈藍綠＝外面，內圈琥珀＝內面，牙冠中央＝咀嚼面"""
    sgn = -1 if upper else 1
    rx, ry = 120, 150
    def pt(t, k=1.0):
        return cx + k * rx * math.cos(t), cy + sgn * k * ry * math.sin(t)
    ts = [math.radians(a) for a in range(-10, 191, 2)]
    outer = " ".join("%.0f,%.0f" % pt(t, 1.28) for t in ts)
    inner = " ".join("%.0f,%.0f" % pt(t, 0.72) for t in ts)
    teeth = ""
    for i in range(14):
        t = math.radians(-2 + i * (184 / 13))
        x, y = pt(t)
        size = 30 if 4 <= i <= 9 else 40
        ang = math.degrees(math.atan2(sgn * ry * math.cos(t), -rx * math.sin(t)))
        teeth += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.0f})">'
                  f'<rect x="{-size / 2}" y="-24" width="{size}" height="48" rx="12" fill="{TOOTH}" stroke="{TOOTH_D}" stroke-width="2"/>'
                  f'<circle r="5" fill="{AMBER}" opacity=".0"/>'
                  f'<path d="M{-size / 4},0 h{size / 2}" stroke="#D9C8A0" stroke-width="4" stroke-linecap="round"/></g>')
    return (f'<polyline points="{outer}" fill="none" stroke="{TEAL}" stroke-width="12" stroke-linecap="round" opacity=".85"/>'
            f'<polyline points="{inner}" fill="none" stroke="{AMBER}" stroke-width="12" stroke-linecap="round" opacity=".9"/>'
            + teeth)


def u02_brush():
    b = f"""
<text x="60" y="130" class="sm">先漱口沖掉口腔殘渣，再刷牙：</text>
<!-- 上顎、下顎牙弓 -->
<rect x="40" y="150" width="760" height="420" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
{_arch(230, 420, True)}
<text x="230" y="545" class="lab" text-anchor="middle">上顎</text>
{_arch(600, 230, False)}
<text x="600" y="215" class="lab" text-anchor="middle" style="opacity:0">下顎</text>
<text x="600" y="545" class="lab" text-anchor="middle">下顎</text>
<!-- 圖例 -->
<rect x="360" y="420" width="40" height="14" rx="7" fill="{TEAL}"/><text x="410" y="436" class="sm">牙齒外面</text>
<rect x="360" y="460" width="40" height="14" rx="7" fill="{AMBER}"/><text x="410" y="476" class="sm">牙齒內面</text>
<rect x="360" y="492" width="40" height="22" rx="8" fill="#fff" stroke="{TOOTH_D}" stroke-width="2"/><path d="M370,503 h20" stroke="#D9C8A0" stroke-width="4"/><text x="410" y="512" class="sm">咀嚼面</text>
<!-- 右：一顆牙的側面＋牙齦 -->
<rect x="830" y="150" width="410" height="420" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<path d="M960,330 L1110,330 L1110,560 L960,560z" fill="{GUM}" stroke="{GUM_D}" stroke-width="3"/>
<path d="M975,330 C965,270 975,230 1000,226 Q1020,236 1035,226 Q1050,236 1070,226 C1095,230 1105,270 1095,330 L1080,420 L1060,420 L1040,360 L1030,360 L1010,420 L990,420z"
      fill="{TOOTH}" stroke="{TOOTH_D}" stroke-width="3"/>
<path d="M960,330 Q1035,300 1110,330" stroke="{GUM_D}" stroke-width="3" fill="{GUM}"/>
{label(1035, 230, "咀嚼面", 1060, 195, "start")}
{label(972, 280, "外面", 860, 250, "start")}
{label(1098, 280, "內面", 1210, 260, "end")}
{label(1035, 330, "牙齦", 1190, 430, "end")}
<!-- 清單 -->
<rect x="40" y="590" width="1200" height="110" rx="20" fill="#E8F4F3"/>
<text x="70" y="635" class="lab" style="fill:{TEAL}">刷牙範圍</text>
<text x="230" y="635" class="lab">✔ 牙齒內外面　✔ 咀嚼面　✔ 上下顎</text>
<text x="230" y="682" class="lab">✔ 牙齦　　　　✔ 內頰　　✔ 舌頭</text>
"""
    return page("口腔護理　刷牙範圍", b, "稽核題號 09・10")
