"""單元 13 指（趾）甲護理：教學圖。函式名稱＝圖名（uNN_xxx），回傳完整 SVG 字串。"""
from make_diagrams import *  # noqa: F401,F403

LAV = "#B9A7D6"; LAV_D = "#8C78B0"


def u13_watertemp():
    lo_y, hi_y = 450, 330
    b = f"""
<!-- 臉盆（側面）＋溫水 -->
<path d="M120,360 L620,360 L560,560 Q370,590 180,560z" fill="#FFFFFF" stroke="#AFC0CC" stroke-width="6"/>
<ellipse cx="370" cy="360" rx="250" ry="34" fill="#BFE3F2" stroke="#AFC0CC" stroke-width="6"/>
<path d="M240,320 q-14,-24 0,-46 M330,312 q-14,-24 0,-46 M420,320 q-14,-24 0,-46" stroke="#C9D2D8" stroke-width="5" fill="none" stroke-linecap="round"/>
<!-- 水溫計 -->
<rect x="470" y="190" width="16" height="230" rx="8" fill="{STEEL}" stroke="{STEEL_D}" stroke-width="2" transform="rotate(12 478 420)"/>
<circle cx="520" cy="185" r="72" fill="#FFFFFF" stroke="{TEAL}" stroke-width="8"/>
<text x="520" y="202" text-anchor="middle" style="font-size:46px;font-weight:800;fill:{TEAL}">42℃</text>
<!-- 溫度條 -->
<clipPath id="bar"><rect x="800" y="150" width="70" height="440" rx="35"/></clipPath>
<g clip-path="url(#bar)">
 <rect x="800" y="150" width="70" height="{hi_y - 150}" fill="#F2B8A8"/>
 <rect x="800" y="{hi_y}" width="70" height="{lo_y - hi_y}" fill="#9ED6B8"/>
 <rect x="800" y="{lo_y}" width="70" height="{590 - lo_y}" fill="#B8D4EE"/>
</g>
<rect x="800" y="150" width="70" height="440" rx="35" fill="none" stroke="{STEEL_D}" stroke-width="3"/>
<line x1="780" y1="{hi_y}" x2="890" y2="{hi_y}" stroke="{INK}" stroke-width="4"/>
<line x1="780" y1="{lo_y}" x2="890" y2="{lo_y}" stroke="{INK}" stroke-width="4"/>
<text x="770" y="{hi_y + 10}" class="lab" text-anchor="end">43℃</text>
<text x="770" y="{lo_y + 10}" class="lab" text-anchor="end">41℃</text>
<text x="910" y="{(hi_y + lo_y) // 2 + 2}" class="lab" style="fill:#2E7D57">水溫</text>
<text x="910" y="{(hi_y + lo_y) // 2 + 38}" class="sm">41–43℃</text>
<text x="910" y="230" class="sm" style="fill:{RED}">太燙：會燙傷</text>
<text x="120" y="660" class="sm">用水溫計量，不可以用手憑感覺</text>
"""
    return page("指（趾）甲護理　水溫測量", b, "稽核題號 07")


def u13_soak():
    """俯視：床面上鋪防水布中單，臉盆放在中單上，病人雙手（薰衣草色毛衣袖）伸入溫水。"""
    b = f"""
<!-- 床面（俯視） -->
<rect x="0" y="76" width="1280" height="644" fill="#EEF3F6"/>
<rect x="0" y="600" width="1280" height="120" fill="#DCE5EA"/>
<line x1="0" y1="600" x2="1280" y2="600" stroke="{STEEL_D}" stroke-width="5"/>
<!-- 被子與身體（上方） -->
<path d="M0,76 L1280,76 L1280,150 Q640,190 0,150z" fill="#A9CBEA"/>
<!-- 防水布中單：藍色防水底＋白色吸水面 -->
<rect x="300" y="200" width="680" height="370" rx="10" fill="#4F86C6"/>
<rect x="318" y="216" width="644" height="338" rx="8" fill="#FFFFFF" stroke="#D3DDE4" stroke-width="2"/>
<path d="M318,300 H962 M318,385 H962 M318,470 H962" stroke="#EEF2F5" stroke-width="3"/>
<!-- 雙臂（毛衣袖）從被子下方伸出，前臂放在中單上 -->
<path d="M420,140 Q440,250 520,330 L575,300 Q520,230 500,140z" fill="{LAV}" stroke="{LAV_D}" stroke-width="3"/>
<path d="M860,140 Q840,250 760,330 L705,300 Q760,230 780,140z" fill="{LAV}" stroke="{LAV_D}" stroke-width="3"/>
<!-- 臉盆（俯視）＋溫水 -->
<circle cx="640" cy="400" r="160" fill="#FFFFFF" stroke="#AFC0CC" stroke-width="8"/>
<circle cx="640" cy="400" r="138" fill="#BFE3F2"/>
<!-- 雙手浸在水裡（手掌＋手指朝盆中央），水面半透明蓋過 -->
<line x1="540" y1="300" x2="582" y2="352" stroke="{SKIN}" stroke-width="48" stroke-linecap="round"/>
<line x1="740" y1="300" x2="698" y2="352" stroke="{SKIN}" stroke-width="48" stroke-linecap="round"/>
{_hand(586, 372, 155)}
{_hand(694, 372, -155)}
<circle cx="640" cy="400" r="138" fill="#9FD3EA" opacity=".3"/>
<path d="M570,480 q40,14 80,0 M610,510 q40,14 80,0" stroke="#7FBEDC" stroke-width="4" fill="none"/>
<text x="640" y="640" class="sm" text-anchor="middle" style="fill:#5F6B74">床緣（照服員這一側）</text>
{label(330, 540, "防水布中單鋪在手臂下", 40, 705, "start")}
{label(758, 520, "溫水臉盆置於中單上", 1240, 705, "end")}
<g transform="translate(1110,330)">
 <circle r="62" fill="#FFFFFF" stroke="{TEAL}" stroke-width="7"/>
 <path d="M0,0 L0,-62 A62,62 0 0 1 62,0 z" fill="{TEAL_L}"/>
 <line x1="0" y1="0" x2="0" y2="-46" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
 <line x1="0" y1="0" x2="40" y2="0" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
 <text y="100" class="sm" text-anchor="middle">浸泡</text>
 <text y="134" class="sm" text-anchor="middle">15–20 分鐘</text>
</g>
"""
    return page("指甲護理　中單與臉盆的位置", b, "稽核題號 08・09")


def _hand(x, y, rot):
    """俯視的手：手掌橢圓＋四指，rot 為指尖朝向"""
    f = "".join(f'<rect x="{dx - 9}" y="-{ln + 30}" width="18" height="{ln}" rx="9" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>'
                for dx, ln in ((-24, 44), (-8, 54), (8, 52), (24, 42)))
    return (f'<g transform="translate({x},{y}) rotate({rot})">{f}'
            f'<ellipse cx="0" cy="0" rx="36" ry="40" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>'
            '</g>')


def _finger(cx, base=620, w=130, top=270):
    """俯視手指：圓弧指尖、指甲、長出來的白色指甲前緣"""
    r = w / 2
    L, R = cx - r, cx + r
    nl, nr = cx - r + 18, cx + r - 18
    return f"""
<path d="M{L},{base} L{L},{top} A{r},{r} 0 0 1 {R},{top} L{R},{base}z" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="4"/>
<path d="M{nl},{top + 10} A{r - 18},{r - 18} 0 0 1 {nr},{top + 10} L{nr},{top + 130} Q{cx},{top + 150} {nl},{top + 130}z" fill="#F6DCD2" stroke="{SKIN_D}" stroke-width="3"/>
<path d="M{nl},{top - 8} A{r - 18},{r - 18} 0 0 1 {nr},{top - 8} L{nr},{top + 10} A{r - 18},{r - 18} 0 0 0 {nl},{top + 10}z" fill="#FFFFFF" stroke="{SKIN_D}" stroke-width="3"/>
<path d="M{nl},{top - 40} A{r - 18},{r - 18} 0 0 1 {nr},{top - 40} L{nr},{top - 8} A{r - 18},{r - 18} 0 0 0 {nl},{top - 8}z" fill="#FBF3E4" stroke="{SKIN_D}" stroke-width="3"/>"""


def _toe(cx, base=620, w=200, top=300):
    """俯視大腳趾：方一點的趾頭、指甲平的前緣"""
    r = w / 2
    L, R = cx - r, cx + r
    nl, nr = cx - r + 26, cx + r - 26
    return f"""
<path d="M{L},{base} L{L},{top + 30} Q{L},{top - 50} {cx},{top - 56} Q{R},{top - 50} {R},{top + 30} L{R},{base}z" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="4"/>
<path d="M{nl},{top + 10} L{nr},{top + 10} L{nr},{top + 150} Q{cx},{top + 172} {nl},{top + 150}z" fill="#F6DCD2" stroke="{SKIN_D}" stroke-width="3"/>
<path d="M{nl},{top - 40} L{nr},{top - 40} L{nr},{top + 10} L{nl},{top + 10}z" fill="#FBF3E4" stroke="{SKIN_D}" stroke-width="3"/>"""


def u13_nails():
    fx, ftop = 330, 300
    tx, ttop = 950, 320
    fr = 65 - 18
    b = f"""
<rect x="60" y="100" width="540" height="560" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<rect x="680" y="100" width="540" height="560" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="330" y="150" class="lab" text-anchor="middle">手指甲</text>
<text x="950" y="150" class="lab" text-anchor="middle">腳趾甲</text>
{_finger(fx, top=ftop)}
<path d="M{fx - fr - 10},{ftop - 6} A{fr + 10},{fr + 10} 0 0 1 {fx + fr + 10},{ftop - 6}" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 9"/>
{_toe(tx, top=ttop)}
<line x1="{tx - 100}" y1="{ttop - 10}" x2="{tx + 100}" y2="{ttop - 10}" stroke="{RED}" stroke-width="6" stroke-dasharray="14 9"/>
<text x="330" y="580" text-anchor="middle" style="font-size:40px;font-weight:800;fill:{RED}">剪成弧形</text>
<text x="950" y="580" text-anchor="middle" style="font-size:40px;font-weight:800;fill:{RED}">剪成平形</text>
<text x="330" y="625" class="sm" text-anchor="middle">沿著指尖的圓弧修剪</text>
<text x="950" y="625" class="sm" text-anchor="middle">兩角不剪圓，以免崁入</text>
<text x="640" y="700" class="sm" text-anchor="middle">紅色虛線＝修剪線　以指甲剪修剪，以免傷害周圍組織及崁入</text>
"""
    return page("指（趾）甲修剪　手弧形、腳平形", b, "稽核題號 13")


def u13_file():
    fx, ftop = 330, 300
    fr = 65 - 18
    b = f"""
<rect x="60" y="100" width="540" height="560" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<rect x="680" y="100" width="540" height="560" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="330" y="150" class="lab" text-anchor="middle">剪完：指甲銼刀磨平邊緣</text>
<text x="950" y="150" class="lab" text-anchor="middle">長繭處：先泡溫水，再用浮石</text>
<!-- 剪好的手指甲（弧形，邊緣短） -->
<g>
 <path d="M265,620 L265,{ftop} A65,65 0 0 1 395,{ftop} L395,620z" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="4"/>
 <path d="M283,{ftop + 6} A47,47 0 0 1 377,{ftop + 6} L377,{ftop + 130} Q330,{ftop + 150} 283,{ftop + 130}z" fill="#F6DCD2" stroke="{SKIN_D}" stroke-width="3"/>
 <path d="M283,{ftop} A47,47 0 0 1 377,{ftop} L377,{ftop + 6} A47,47 0 0 0 283,{ftop + 6}z" fill="#FFFFFF" stroke="{SKIN_D}" stroke-width="3"/>
</g>
<!-- 指甲銼刀斜靠在指甲前緣 -->
<g transform="translate(330,{ftop - 48}) rotate(-14)">
 <rect x="-170" y="-16" width="300" height="30" rx="14" fill="#D9C7A5" stroke="#A88E62" stroke-width="3"/>
 <path d="M-160,-10 l10,18 M-140,-10 l10,18 M-120,-10 l10,18 M-100,-10 l10,18 M-80,-10 l10,18 M-60,-10 l10,18 M-40,-10 l10,18 M-20,-10 l10,18 M0,-10 l10,18 M20,-10 l10,18 M40,-10 l10,18 M60,-10 l10,18" stroke="#B99E6E" stroke-width="3"/>
 <rect x="130" y="-14" width="80" height="26" rx="12" fill="{TEAL}"/>
</g>
<path d="M240,{ftop - 90} A100,100 0 0 1 420,{ftop - 90}" fill="none" stroke="{RED}" stroke-width="5" marker-end="url(#ar)" marker-start="url(#ar)"/>
<text x="330" y="580" class="sm" text-anchor="middle">沿著邊緣輕輕磨平</text>
<text x="330" y="616" class="sm" text-anchor="middle">才不會刮傷皮膚</text>
<!-- 腳底（俯視腳掌）＋腳跟厚繭＋浮石 -->
<path d="M950,190 Q1040,190 1050,300 Q1056,380 1030,450 Q1010,520 1020,580 Q1020,640 950,640 Q880,640 880,580 Q890,520 870,450 Q845,380 850,300 Q860,190 950,190z" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="4"/>
<ellipse cx="950" cy="585" rx="52" ry="34" fill="#E8C9A0" stroke="#C9A579" stroke-width="3"/>
<rect x="1010" y="520" width="120" height="70" rx="26" fill="#9AA0A6" stroke="#6E757C" stroke-width="3"/>
<circle cx="1040" cy="545" r="5" fill="#6E757C"/><circle cx="1070" cy="565" r="5" fill="#6E757C"/><circle cx="1100" cy="540" r="5" fill="#6E757C"/>
{label(960, 586, "厚繭", 760, 460, "start")}
{label(1070, 520, "浮石", 1180, 330, "end")}
"""
    return page("指（趾）甲修剪　磨平邊緣、磨去厚繭", b, "稽核題號 13")
