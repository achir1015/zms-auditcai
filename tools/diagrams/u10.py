"""單元 10 教學圖：背部護理。函式名稱＝圖名，回傳完整 SVG 字串。
背部一律用中性素色剪影＋浴巾覆蓋臀部，不畫任何身體細節。"""
from make_diagrams import *  # noqa: F401,F403

SIL = "#D9C7B8"; SIL_D = "#B49C88"; TOWEL = "#F3EBDD"; TOWEL_D = "#CDBFA6"

# 自訂小箭頭（使用者座標，不隨線寬放大）
DEFS = f"""<defs>
 <marker id="a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="22" markerHeight="22" markerUnits="userSpaceOnUse" orient="auto">
  <path d="M0,0L10,5L0,10z" fill="{TEAL}"/></marker>
 <marker id="a3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="22" markerHeight="22" markerUnits="userSpaceOnUse" orient="auto">
  <path d="M0,0L10,5L0,10z" fill="{RED}"/></marker>
 <pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="14" height="14" fill="#F6D2C8"/><rect width="6" height="14" fill="{RED}" opacity=".55"/></pattern>
</defs>"""


def _back(cx=640):
    """背面剪影（頭、肩、兩上臂、背、浴巾蓋住臀部），中線 cx"""
    def mx(x):
        return 2 * cx - x
    left = "M{0},228 Q{1},232 {2},262 Q{3},300 {4},420 L{5},560".format(cx - 30, cx - 120, cx - 150, cx - 160, cx - 130, cx - 140)
    torso = (f'M{cx - 30},226 Q{cx - 120},230 {cx - 150},262 Q{cx - 158},320 {cx - 128},430 Q{cx - 140},500 {cx - 146},580 '
             f'L{mx(cx - 146)},580 Q{mx(cx - 140)},500 {mx(cx - 128)},430 Q{mx(cx - 158)},320 {mx(cx - 150)},262 '
             f'Q{mx(cx - 120)},230 {mx(cx - 30)},226z')
    arm = (f'M{cx - 150},262 Q{cx - 196},270 {cx - 204},330 L{cx - 214},470 Q{cx - 196},482 {cx - 176},470 L{cx - 160},340z')
    arm_r = (f'M{mx(cx - 150)},262 Q{mx(cx - 196)},270 {mx(cx - 204)},330 L{mx(cx - 214)},470 Q{mx(cx - 196)},482 {mx(cx - 176)},470 '
             f'L{mx(cx - 160)},340z')
    _ = left
    return f"""
<path d="{arm}" fill="{SIL}" stroke="{SIL_D}" stroke-width="3"/>
<path d="{arm_r}" fill="{SIL}" stroke="{SIL_D}" stroke-width="3"/>
<path d="{torso}" fill="{SIL}" stroke="{SIL_D}" stroke-width="3"/>
<rect x="{cx - 24}" y="196" width="48" height="40" rx="12" fill="{SIL}"/>
<circle cx="{cx}" cy="156" r="52" fill="{SIL}" stroke="{SIL_D}" stroke-width="3"/>
<path d="M{cx - 52},156 Q{cx - 50},100 {cx},102 Q{cx + 50},100 {cx + 52},156 Q{cx + 40},176 {cx},180 Q{cx - 40},176 {cx - 52},156z" fill="{HAIR}"/>
<!-- 浴巾覆蓋臀部 -->
<path d="M{cx - 190},560 L{cx + 190},560 L{cx + 200},690 L{cx - 200},690z" fill="{TOWEL}" stroke="{TOWEL_D}" stroke-width="3"/>
<path d="M{cx - 180},584 L{cx + 180},584" stroke="{TOWEL_D}" stroke-width="2" stroke-dasharray="6 6"/>
<text x="{cx}" y="650" class="sm" text-anchor="middle" style="fill:#8A7A60">浴巾覆蓋</text>
"""


def u10_basin():
    # 臉盆側剖面：深 200 px，1/2＝100、2/3≈133；水面畫在 2/3 與 1/2 之間
    top, bot = 300, 500
    h = bot - top
    y12, y23 = bot - h / 2, bot - h * 2 / 3
    wl = (y12 + y23) / 2
    b = f"""
{DEFS}
<!-- 臉盆（側剖面） -->
<path d="M260,{top} L740,{top} L690,{bot} L310,{bot}z" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="6"/>
<path d="M{260 + (wl - top) * 50 / h:.0f},{wl:.0f} L{740 - (wl - top) * 50 / h:.0f},{wl:.0f} L690,{bot} L310,{bot}z" fill="#9FD0EC" opacity=".85"/>
<rect x="240" y="{top - 14}" width="520" height="16" rx="8" fill="{STEEL_D}"/>
<!-- 刻度 -->
<line x1="740" y1="{y12}" x2="860" y2="{y12}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="10 6"/>
<line x1="740" y1="{y23:.0f}" x2="860" y2="{y23:.0f}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="10 6"/>
<text x="870" y="{y12 + 10}" class="lab">1/2</text>
<text x="870" y="{y23 + 10:.0f}" class="lab">2/3</text>
<path d="M940,{y23:.0f} L960,{y23:.0f} L960,{y12} L940,{y12}" fill="none" stroke="{RED}" stroke-width="4"/>
<text x="975" y="{(y12 + y23) / 2 + 10:.0f}" class="lab" style="fill:{RED}">盛水在這之間</text>
<!-- 溫度計 -->
<rect x="1180" y="140" width="34" height="300" rx="17" fill="#FFFFFF" stroke="{STEEL_D}" stroke-width="4"/>
<circle cx="1197" cy="460" r="30" fill="{RED}"/>
<rect x="1189" y="250" width="16" height="200" fill="{RED}"/>
<text x="1160" y="258" class="lab" text-anchor="end">41–43℃</text>
<line x1="1166" y1="250" x2="1184" y2="250" stroke="{INK}" stroke-width="3"/>
<text x="60" y="150" class="lab">臉盆盛水 1/2～2/3</text>
<text x="60" y="640" class="lab">水溫測量：41–43℃</text>
"""
    return page("備水與水溫", b, "稽核題號 04・05")


def u10_wipe():
    cx = 640
    b = f"""
{DEFS}
{_back(cx)}
<!-- 擦拭方向：自頸、肩部往下到臀部 -->
<path d="M{cx - 70},250 L{cx - 70},540" stroke="{TEAL}" stroke-width="8" marker-end="url(#a2)"/>
<path d="M{cx},240 L{cx},540" stroke="{TEAL}" stroke-width="8" marker-end="url(#a2)"/>
<path d="M{cx + 70},250 L{cx + 70},540" stroke="{TEAL}" stroke-width="8" marker-end="url(#a2)"/>
{label(cx - 30, 236, "自頸、肩部", 300, 180, "end")}
{label(cx - 130, 560, "擦拭至臀部", 300, 600, "end")}
<text x="900" y="200" class="lab">擦澡毛巾包裹手上</text>
<text x="900" y="240" class="sm">沾濕再擰乾</text>
<text x="900" y="300" class="sm">由上往下擦</text>
"""
    return page("背部清潔：自頸、肩部擦拭至臀部", b, "稽核題號 10")


def u10_stroke():
    cx = 640

    def loop(s):
        """s=-1 左半、+1 右半：尾椎→沿脊椎上推→頸肩→轉向上臂→回到尾椎"""
        def x(d):
            return cx + s * d
        up = f"M{x(18)},540 L{x(18)},262"
        sh = f"M{x(26)},244 Q{x(100)},238 {x(168)},290"
        dn = f"M{x(160)},320 Q{x(120)},430 {x(30)},552"
        return (f'<path d="{up}" fill="none" stroke="{RED}" stroke-width="7" marker-end="url(#a3)"/>'
                f'<path d="{sh}" fill="none" stroke="{RED}" stroke-width="7" marker-end="url(#a3)"/>'
                f'<path d="{dn}" fill="none" stroke="{RED}" stroke-width="7" stroke-dasharray="14 8" marker-end="url(#a3)"/>')
    b = f"""
{DEFS}
{_back(cx)}
<line x1="{cx}" y1="236" x2="{cx}" y2="556" stroke="{SIL_D}" stroke-width="4" stroke-dasharray="6 8"/>
{loop(-1)}{loop(1)}
<circle cx="{cx}" cy="552" r="10" fill="{INK}"/>
<circle cx="{cx - 50}" cy="400" r="18" fill="#FFFFFF" stroke="{RED}" stroke-width="3"/><text x="{cx - 50}" y="408" class="sm" text-anchor="middle" style="fill:{RED};font-weight:800">1</text><circle cx="{cx - 90}" cy="212" r="18" fill="#FFFFFF" stroke="{RED}" stroke-width="3"/><text x="{cx - 90}" y="220" class="sm" text-anchor="middle" style="fill:{RED};font-weight:800">2</text><circle cx="{cx - 140}" cy="420" r="18" fill="#FFFFFF" stroke="{RED}" stroke-width="3"/><text x="{cx - 140}" y="428" class="sm" text-anchor="middle" style="fill:{RED};font-weight:800">3</text>
<g>
 <circle cx="80" cy="160" r="22" fill="{RED}"/><text x="80" y="169" class="sm" text-anchor="middle" style="fill:#fff;font-weight:800">1</text>
 <text x="114" y="170" class="lab">沿脊椎推向頸肩</text>
 <circle cx="80" cy="240" r="22" fill="{RED}"/><text x="80" y="249" class="sm" text-anchor="middle" style="fill:#fff;font-weight:800">2</text>
 <text x="114" y="250" class="lab">轉向兩上臂</text>
 <circle cx="80" cy="320" r="22" fill="{RED}"/><text x="80" y="329" class="sm" text-anchor="middle" style="fill:#fff;font-weight:800">3</text>
 <text x="114" y="330" class="lab">再回到尾椎</text>
</g>
{label(cx + 8, 556, "尾椎", 1000, 600, "start")}
{label(cx + 150, 300, "上臂", 1000, 300, "start")}
<text x="1000" y="420" class="sm">每次按摩 4–6 分鐘</text>
<text x="1000" y="456" class="sm">每動作 3–5 次</text>
"""
    return page("按撫法的路線", b, "稽核題號 11")


def u10_cup():
    b = f"""
{DEFS}
<!-- 左：扣打法 雙手呈杯狀（側面） -->
<rect x="40" y="100" width="580" height="500" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="330" y="150" class="lab" text-anchor="middle">扣打法：雙手呈杯狀</text>
<!-- 杯狀手（側視）：手指併攏、掌心凹成杯 -->
<path d="M150,420 Q150,300 300,280 Q430,270 480,330 Q500,370 490,420 L460,420 Q450,360 400,346 Q320,330 250,360 Q200,380 190,420z"
      fill="{SKIN}" stroke="{SKIN_D}" stroke-width="4"/>
<path d="M190,420 Q200,380 250,360 Q320,330 400,346 Q450,360 460,420z" fill="#EAF6FB" stroke="#9CC3DB" stroke-width="3" stroke-dasharray="8 6"/>
<text x="325" y="404" class="sm" text-anchor="middle" style="fill:#3E8EBF">掌心凹空</text>
<path d="M340,292 L430,300 L476,232 L392,214z" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="4"/>
<rect x="382" y="200" width="104" height="40" rx="14" fill="{TEAL}" transform="rotate(14 434 220)"/>
<line x1="80" y1="430" x2="580" y2="430" stroke="{SIL_D}" stroke-width="6"/>
<text x="330" y="470" class="sm" text-anchor="middle">背部</text>
<text x="330" y="540" class="sm" text-anchor="middle">手指併攏、掌心拱起，</text>
<text x="330" y="574" class="sm" text-anchor="middle">輕輕敲打</text>
<!-- 右：敲打法 手掌小指側 -->
<rect x="660" y="100" width="580" height="500" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="950" y="150" class="lab" text-anchor="middle">敲打法：手掌小指側輕敲</text>
<!-- 側立的手掌（小指側朝下） -->
<path d="M860,420 L870,250 Q880,220 920,220 L1040,230 Q1070,236 1070,270 L1060,420z" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="4"/>
<path d="M870,300 L1066,306 M872,350 L1064,356" stroke="{SKIN_D}" stroke-width="3"/>
<rect x="900" y="190" width="130" height="40" rx="14" fill="{TEAL}"/>
<rect x="1050" y="250" width="34" height="90" rx="17" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="4" transform="rotate(20 1067 295)"/>
<line x1="862" y1="418" x2="1058" y2="418" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>
<line x1="700" y1="430" x2="1200" y2="430" stroke="{SIL_D}" stroke-width="6"/>
{label(960, 420, "小指側", 1060, 500, "start")}
<text x="950" y="574" class="sm" text-anchor="middle">手掌側立，以小指那一側輕敲</text>
<text x="640" y="660" class="sm" text-anchor="middle">老人、虛弱或背部疾病病人避免敲擊法</text>
"""
    return page("扣打法與敲打法的手勢", b, "稽核題號 11・12")


def u10_avoid():
    cx = 640
    b = f"""
{DEFS}
{_back(cx)}
<!-- 避開：脊椎骨 -->
<rect x="{cx - 18}" y="232" width="36" height="330" rx="12" fill="url(#hatch)" stroke="{RED}" stroke-width="3"/>
<!-- 避開：兩側腎臟部位（下背、腰部兩側） -->
<ellipse cx="{cx - 80}" cy="480" rx="50" ry="46" fill="url(#hatch)" stroke="{RED}" stroke-width="3"/>
<ellipse cx="{cx + 80}" cy="480" rx="50" ry="46" fill="url(#hatch)" stroke="{RED}" stroke-width="3"/>
{label(cx - 20, 300, "避開脊椎骨", 330, 230, "end")}
{label(cx - 128, 486, "避開兩側腎臟部位", 330, 560, "end")}
{label(cx + 128, 486, "（兩側都要避開）", 950, 580, "start")}
<rect x="900" y="470" width="34" height="24" fill="url(#hatch)" stroke="{RED}" stroke-width="2"/>
<text x="946" y="490" class="sm">＝敲擊與扣打法要避開</text>
"""
    return page("敲擊與扣打要避開的部位", b, "稽核題號 12")
