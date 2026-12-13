"""單元 05 床上擦澡技術 教學圖。函式名稱＝圖名（uNN_xxx），回傳完整 SVG 字串。"""
from make_diagrams import *  # noqa: F401,F403

WATER = "#8FC7EA"; WATER_D = "#4F94C4"; BASIN = "#7DC2A5"; BASIN_D = "#3F8F6E"


def _badge(x, y, n, r=20, fill=AMBER):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="3"/>'
            f'<text x="{x}" y="{y + r * .36:.0f}" text-anchor="middle" style="fill:#fff;font-size:{int(r * 1.1)}px;font-weight:800">{n}</text>')


def u05_basin():
    # 臉盆剖面：盆深 300；1/2 在 150、2/3 在 200（由盆底往上量）
    bx0, bx1, top, bot = 240, 760, 260, 560
    depth = bot - top
    y_half = bot - depth / 2
    y_23 = bot - depth * 2 / 3
    y_w = (y_half + y_23) / 2
    def xs(y):  # 盆壁內側（梯形）
        t = (y - top) / depth
        return bx0 + 50 * t, bx1 - 50 * t
    wl, wr = xs(y_w)
    b = f"""
<!-- 臉盆剖面 -->
<path d="M{bx0},{top} L{bx1},{top} L{bx1 - 50},{bot} L{bx0 + 50},{bot}z" fill="#EAF6F0" stroke="{BASIN_D}" stroke-width="6"/>
<path d="M{wl:.0f},{y_w:.0f} L{wr:.0f},{y_w:.0f} L{bx1 - 50},{bot} L{bx0 + 50},{bot}z" fill="{WATER}" opacity=".85"/>
<path d="M{wl:.0f},{y_w:.0f} q40,-10 80,0 t80,0 t80,0 t80,0 t80,0 t{wr - wl - 400:.0f},0" stroke="{WATER_D}" stroke-width="4" fill="none"/>
<rect x="{bx0 - 20}" y="{top - 14}" width="{bx1 - bx0 + 40}" height="18" rx="9" fill="{BASIN}" stroke="{BASIN_D}" stroke-width="3"/>
<!-- 刻度 -->
<line x1="{bx1 + 40}" y1="{top}" x2="{bx1 + 40}" y2="{bot}" stroke="{INK}" stroke-width="3"/>
<line x1="{bx1 + 30}" y1="{bot}" x2="{bx1 + 50}" y2="{bot}" stroke="{INK}" stroke-width="3"/>
<line x1="{bx1 + 30}" y1="{top}" x2="{bx1 + 50}" y2="{top}" stroke="{INK}" stroke-width="3"/>
<text x="{bx1 + 62}" y="{top + 9}" class="sm">滿</text>
<text x="{bx1 + 62}" y="{bot + 9}" class="sm">盆底</text>
<line x1="{bx0}" y1="{y_23:.0f}" x2="{bx1 + 50}" y2="{y_23:.0f}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 8"/>
<line x1="{bx0}" y1="{y_half:.0f}" x2="{bx1 + 50}" y2="{y_half:.0f}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 8"/>
<text x="{bx1 + 62}" y="{y_23 + 10:.0f}" class="lab" style="fill:{RED}">2/3</text>
<text x="{bx1 + 62}" y="{y_half + 10:.0f}" class="lab" style="fill:{RED}">1/2</text>
<path d="M{bx1 + 150},{y_23:.0f} q24,0 24,{(y_half - y_23) / 2:.0f} q0,{(y_half - y_23) / 2:.0f} -24,{(y_half - y_23) / 2:.0f}" stroke="{TEAL}" stroke-width="5" fill="none"/>
<text x="{bx1 + 190}" y="{y_w + 10:.0f}" class="lab" style="fill:{TEAL}">水面在這裡</text>
<text x="500" y="160" class="lab" text-anchor="middle">臉盆盛水量約 1/2～2/3</text>
<text x="500" y="640" class="sm" text-anchor="middle">（臉盆側面剖開示意）</text>
<!-- 右下小圖：太滿 -->
<rect x="960" y="470" width="280" height="200" rx="18" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<path d="M1010,530 L1190,530 L1172,620 L1028,620z" fill="{WATER}" stroke="{BASIN_D}" stroke-width="4"/>
<path d="M1000,532 q-14,20 -4,40 M1200,532 q14,20 4,40" stroke="{WATER_D}" stroke-width="4" fill="none"/>
<text x="1100" y="508" class="lab" text-anchor="middle" style="fill:{RED}">✘ 裝太滿</text>
<text x="1100" y="656" class="sm" text-anchor="middle">端起來容易灑出</text>
"""
    return page("床上擦澡　臉盆盛水量", b, "稽核題號 03")


def u05_face():
    # 正面臉部：①眼 ②臉 ③鼻 ④耳 ⑤頸
    cx, cy = 470, 350
    b = f"""
<!-- 肩與大單 -->
<path d="M230,690 Q250,560 470,540 Q690,560 710,690z" fill="url(#gown)" stroke="{STEEL_D}" stroke-width="2"/>
<!-- 頸 -->
<rect x="{cx - 50}" y="{cy + 120}" width="100" height="110" rx="30" fill="{SKIN}"/>
<!-- 耳 -->
<ellipse cx="{cx - 150}" cy="{cy + 10}" rx="24" ry="42" fill="{SKIN_D}"/>
<ellipse cx="{cx + 150}" cy="{cy + 10}" rx="24" ry="42" fill="{SKIN_D}"/>
<!-- 臉 -->
<ellipse cx="{cx}" cy="{cy}" rx="150" ry="180" fill="{SKIN}"/>
<path d="M{cx - 150},{cy - 30} Q{cx - 140},{cy - 190} {cx},{cy - 196} Q{cx + 140},{cy - 190} {cx + 150},{cy - 30} Q{cx + 120},{cy - 120} {cx},{cy - 126} Q{cx - 120},{cy - 120} {cx - 150},{cy - 30}z" fill="{HAIR}"/>
<circle cx="{cx}" cy="{cy - 196}" r="50" fill="{HAIR}"/>
<path d="M{cx - 80},{cy - 10} q24,12 48,0 M{cx + 32},{cy - 10} q24,12 48,0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M{cx},{cy + 4} q-14,44 6,56" stroke="{SKIN_D}" stroke-width="5" fill="none"/>
<path d="M{cx - 36},{cy + 100} q36,16 72,0" stroke="#B55A4C" stroke-width="5" fill="none" stroke-linecap="round"/>
<!-- 號碼 -->
{_badge(cx - 56, cy - 44, 1, 24)}
{_badge(cx + 92, cy + 80, 2, 24)}
{_badge(cx + 30, cy + 44, 3, 24)}
{_badge(cx + 200, cy + 10, 4, 24)}
{_badge(cx, cy + 196, 5, 24)}
<!-- 右側順序 -->
<rect x="790" y="120" width="440" height="520" rx="22" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<text x="1010" y="178" class="lab" text-anchor="middle" style="fill:{TEAL}">小毛巾擦洗順序</text>
{_badge(860, 250, 1, 24)}<text x="905" y="262" class="lab">眼</text>
{_badge(860, 330, 2, 24)}<text x="905" y="342" class="lab">臉</text>
{_badge(860, 410, 3, 24)}<text x="905" y="422" class="lab">鼻</text>
{_badge(860, 490, 4, 24)}<text x="905" y="502" class="lab">耳</text>
{_badge(860, 570, 5, 24)}<text x="905" y="582" class="lab">頸</text>
<path d="M860,276 V302 M860,356 V382 M860,436 V462 M860,516 V542" stroke="{AMBER}" stroke-width="5"/>
<text x="1000" y="380" class="sm">眼 → 臉 → 鼻</text>
<text x="1000" y="420" class="sm">→ 耳 → 頸</text>
"""
    return page("床上擦澡　小毛巾擦洗順序", b, "稽核題號 07")


def u05_wash():
    def card(x, n, title, icon):
        return (f'<rect x="{x}" y="200" width="300" height="340" rx="26" fill="#fff" stroke="{TEAL_L}" stroke-width="4"/>'
                f'{_badge(x + 150, 200, n, 34, TEAL)}{icon}'
                f'<text x="{x + 150}" y="500" class="lab" text-anchor="middle" style="font-size:40px">{title}</text>')
    drop = lambda x: (f'<path d="M{x + 150},270 C{x + 100},350 {x + 90},380 {x + 90},400 A60,60 0 0,0 {x + 210},400 C{x + 210},380 {x + 200},350 {x + 150},270z" '
                      f'fill="{WATER}" stroke="{WATER_D}" stroke-width="4"/>')
    soap = (f'<rect x="560" y="330" width="160" height="96" rx="26" fill="#F7D9E3" stroke="#C98AA0" stroke-width="4"/>'
            f'<circle cx="590" cy="318" r="18" fill="#fff" stroke="{WATER_D}" stroke-width="3"/><circle cx="630" cy="300" r="12" fill="#fff" stroke="{WATER_D}" stroke-width="3"/>'
            f'<circle cx="690" cy="312" r="22" fill="#fff" stroke="{WATER_D}" stroke-width="3"/>')
    arrow = lambda x: f'<path d="M{x},360 h40" stroke="{AMBER}" stroke-width="12"/><path d="M{x + 36},336 L{x + 70},360 L{x + 36},384z" fill="{AMBER}"/>'
    b = f"""
{card(90, 1, "清水", drop(90))}
{arrow(405)}
{card(490, 2, "肥皂", soap)}
{arrow(805)}
{card(890, 3, "清水", drop(890))}
<text x="640" y="620" class="lab" text-anchor="middle">每個部位都照這個順序擦洗：清水 → 肥皂 → 清水</text>
<text x="640" y="670" class="sm" text-anchor="middle">過程中檢視水溫及水的污濁度，水髒了就換乾淨的水並清洗臉盆</text>
"""
    return page("床上擦澡　擦洗順序", b, "稽核題號 08・10")


def _figure(cx, top, s=1.0, back=False):
    """穿著衣褲的中性人形（正面或背面），只露臉、手、腳"""
    g = f'<g transform="translate({cx},{top}) scale({s})">'
    g += f'<line x1="-60" y1="70" x2="-118" y2="250" stroke="{STEEL_D}" stroke-width="50" stroke-linecap="round"/>'
    g += f'<line x1="60" y1="70" x2="118" y2="250" stroke="{STEEL_D}" stroke-width="50" stroke-linecap="round"/>'
    g += f'<line x1="-60" y1="70" x2="-118" y2="250" stroke="#F7FAFC" stroke-width="44" stroke-linecap="round"/>'
    g += f'<line x1="60" y1="70" x2="118" y2="250" stroke="#F7FAFC" stroke-width="44" stroke-linecap="round"/>'
    g += f'<circle cx="-124" cy="276" r="22" fill="{SKIN}"/><circle cx="124" cy="276" r="22" fill="{SKIN}"/>'
    g += f'<path d="M-46,250 L-50,470 L-6,470 L0,262 L6,470 L50,470 L46,250z" fill="url(#stripe)" stroke="#7FA3CF" stroke-width="3"/>'
    g += f'<path d="M-80,60 Q0,40 80,60 L66,262 L-66,262z" fill="url(#gown)" stroke="{STEEL_D}" stroke-width="3"/>'
    g += f'<ellipse cx="-28" cy="484" rx="26" ry="14" fill="{SKIN}"/><ellipse cx="28" cy="484" rx="26" ry="14" fill="{SKIN}"/>'
    g += f'<rect x="-18" y="20" width="36" height="40" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="0" r="44" fill="{SKIN if not back else HAIR}"/>'
    if not back:
        g += f'<path d="M-44,-4 Q-40,-48 0,-48 Q40,-48 44,-4 Q30,-30 0,-30 Q-30,-30 -44,-4z" fill="{HAIR}"/>'
    return g + '</g>'


def u05_route():
    steps = ["雙手", "手臂", "腋下", "胸部", "腹部", "大腿", "小腿", "足部", "背部", "會陰"]
    cx, top = 330, 140
    # 號碼位置（正面）：只標在右側肢體，左右兩側都要擦
    pts = [(cx + 124, top + 276), (cx + 96, top + 180), (cx + 66, top + 82), (cx, top + 120),
           (cx, top + 210), (cx + 26, top + 320), (cx + 28, top + 420), (cx + 28, top + 484)]
    route = " ".join(f"{x},{y}" for x, y in pts)
    badges = "".join(_badge(x, y, i + 1, 20) for i, (x, y) in enumerate(pts))
    lst = "".join(f'{_badge(930 + 160 * (i // 5), 172 + 68 * (i % 5), i + 1, 20, AMBER if i < 9 else RED)}'
                  f'<text x="{960 + 160 * (i // 5)}" y="{182 + 68 * (i % 5)}" class="lab" style="font-size:28px">{t}</text>'
                  for i, t in enumerate(steps))
    b = f"""
{_figure(cx, top)}
<polyline points="{route}" fill="none" stroke="{AMBER}" stroke-width="4" stroke-dasharray="8 8"/>
{badges}
<text x="{cx}" y="{top + 540}" class="sm" text-anchor="middle">正面（左右兩側都要擦）</text>
<!-- 翻身 → 背部 -->
<path d="M520,300 q60,-60 120,0" stroke="{TEAL}" stroke-width="6" fill="none"/>
<path d="M626,284 L648,306 L620,316z" fill="{TEAL}"/>
<text x="580" y="250" class="sm" text-anchor="middle" style="fill:{TEAL}">協助翻身</text>
{_figure(740, 200, .72, back=True)}
{_badge(740, 200 + 110, 9, 22)}
<text x="740" y="{200 + 400}" class="sm" text-anchor="middle">背面</text>
<!-- 順序表 -->
<rect x="890" y="110" width="360" height="360" rx="22" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
{lst}
<rect x="890" y="490" width="360" height="150" rx="22" fill="#FDF0E9" stroke="{RED}" stroke-width="3"/>
<text x="1070" y="545" class="lab" text-anchor="middle" style="fill:{RED}">⑩ 會陰放在最後</text>
<text x="1070" y="590" class="sm" text-anchor="middle">用大單遮蓋，</text>
<text x="1070" y="624" class="sm" text-anchor="middle">擦哪裡才露哪裡</text>
"""
    return page("床上擦澡　大毛巾擦洗順序", b, "稽核題號 09")
