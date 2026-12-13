"""單元 01 冰枕(袋)使用技術 教學圖。函式名稱＝圖名（uNN_xxx），回傳完整 SVG 字串。"""
from make_diagrams import *  # noqa: F401,F403

ICE = "#8EC9EC"; ICE_D = "#4F94C4"; COVER = "#FFFFFF"; TOWEL = "#F3D9A4"; TOWEL_D = "#C9A15A"


def _icebag(x, y, w=230, h=130):
    """冰枕（袋）：藍色橡膠袋＋夾口"""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="{ICE}" stroke="{ICE_D}" stroke-width="4"/>'
            f'<rect x="{x + w - 8}" y="{y + h / 2 - 26}" width="34" height="52" rx="8" fill="{STEEL}" stroke="{STEEL_D}" stroke-width="4"/>'
            f'<path d="M{x + 30},{y + 34} q40,-14 80,0 M{x + 40},{y + 66} q50,-14 100,0 M{x + 30},{y + 98} q40,-14 80,0" '
            f'stroke="#fff" stroke-width="5" fill="none" opacity=".75" stroke-linecap="round"/>')


def _gel(x, y, w=170, h=110):
    """冰寶：小凝膠冰袋，有霜"""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#6FB7E6" stroke="{ICE_D}" stroke-width="4"/>'
            f'<rect x="{x + 8}" y="{y + 8}" width="{w - 16}" height="{h - 16}" rx="10" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 6"/>'
            + "".join(f'<path d="M{x + cx},{y + cy - 9} v18 M{x + cx - 9},{y + cy} h18" stroke="#fff" stroke-width="3"/>'
                      for cx, cy in ((40, 36), (95, 64), (135, 34), (55, 80))))


def _arrow(x1, y, x2):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2 - 26}" y2="{y}" stroke="{TEAL}" stroke-width="10"/>'
            f'<path d="M{x2 - 30},{y - 22} L{x2},{y} L{x2 - 30},{y + 22}z" fill="{TEAL}"/>')


def u01_wrap():
    b = f"""
<!-- 上排：冰枕（袋）用冰枕套包裹 -->
<rect x="40" y="100" width="1200" height="270" rx="22" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<text x="70" y="148" class="lab" style="fill:{TEAL}">冰枕（袋）：用冰枕套包裹</text>
{_icebag(110, 190)}
<text x="225" y="356" class="sm" text-anchor="middle">冰枕（袋）</text>
{_arrow(400, 255, 520)}
<!-- 冰枕套：白色布套，整個包住，只露夾口 -->
<rect x="560" y="182" width="290" height="146" rx="40" fill="{COVER}" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="590" y="200" width="230" height="110" rx="30" fill="none" stroke="#B9DCF2" stroke-width="3" stroke-dasharray="8 6"/>
<path d="M590,205 L590,305 M830,205 L830,305" stroke="#E3E8EC" stroke-width="3"/>
<path d="M850,230 q24,25 0,50" stroke="{STEEL_D}" stroke-width="4" fill="none"/>
<rect x="852" y="229" width="34" height="52" rx="8" fill="{STEEL}" stroke="{STEEL_D}" stroke-width="4"/>
<text x="705" y="263" class="sm" text-anchor="middle" style="fill:{STEEL_D}">冰枕套</text>
<text x="1000" y="236" class="lab" style="fill:{TEAL}">✔ 套好</text>
<text x="1000" y="282" class="sm">布套整個包住</text>
<text x="1000" y="316" class="sm">再拿去使用</text>

<!-- 下排：冰寶先用毛巾包裹再使用 -->
<rect x="40" y="395" width="1200" height="300" rx="22" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<text x="70" y="443" class="lab" style="fill:{TEAL}">冰寶：必須使用毛巾先包裹再使用</text>
{_gel(135, 490)}
<text x="220" y="650" class="sm" text-anchor="middle">冰寶</text>
{_arrow(400, 545, 520)}
<!-- 毛巾包好的冰寶 -->
<rect x="560" y="470" width="300" height="150" rx="18" fill="{TOWEL}" stroke="{TOWEL_D}" stroke-width="4"/>
<path d="M560,520 L860,520 M560,570 L860,570" stroke="{TOWEL_D}" stroke-width="3" stroke-dasharray="4 8"/>
<path d="M700,470 L760,545 L700,620" fill="#EBCB8B" stroke="{TOWEL_D}" stroke-width="3"/>
<text x="710" y="660" class="sm" text-anchor="middle">毛巾包好，冰寶不外露</text>
<text x="1000" y="520" class="lab" style="fill:{RED}">✘ 不可直接</text>
<text x="1000" y="560" class="lab" style="fill:{RED}">　碰觸皮膚</text>
<text x="1000" y="616" class="sm">每次使用</text>
<text x="1000" y="650" class="sm">15–20 分鐘</text>
"""
    return page("冰枕（袋）使用　先包好再用", b, "稽核題號 05・08")


def u01_place():
    # 俯視圖：病人平躺，頭在左；被蓋到胸口；右手稍外展，包好的冰枕放在腋下
    b = f"""
<!-- 病床（俯視） -->
<rect x="90" y="150" width="900" height="470" rx="26" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="5"/>
<rect x="110" y="300" width="150" height="170" rx="30" fill="#FFFFFF" stroke="#D5DEE4" stroke-width="3"/>
<!-- 頸、身體（睡衣）、被子 -->
<rect x="270" y="350" width="50" height="70" fill="{SKIN}"/>
<rect x="300" y="280" width="230" height="220" rx="40" fill="url(#stripe)" stroke="#7FA3CF" stroke-width="3"/>
<rect x="500" y="250" width="460" height="290" rx="30" fill="#A9CBEA" stroke="#7FA3CF" stroke-width="4"/>
<!-- 頭 -->
<ellipse cx="215" cy="385" rx="72" ry="66" fill="{SKIN}"/>
<path d="M150,385 Q148,320 215,316 Q262,320 272,360 Q240,340 200,346 Q165,356 150,385z" fill="{HAIR}"/>
<!-- 病人右手稍微外展，露出腋下 -->
<path d="M326,290 L440,198 L560,188" fill="none" stroke="#7FA3CF" stroke-width="50" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M326,290 L440,198 L560,188" fill="none" stroke="url(#stripe)" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
<ellipse cx="598" cy="186" rx="30" ry="22" fill="{SKIN}"/>
<!-- 包好毛巾的冰枕，夾在腋下（手臂與胸側之間） -->
<g transform="rotate(-36 410 262) translate(0 4)">
 <rect x="362" y="242" width="96" height="40" rx="14" fill="{TOWEL}" stroke="{TOWEL_D}" stroke-width="4"/>
 <path d="M380,262 h60" stroke="{TOWEL_D}" stroke-width="3" stroke-dasharray="4 6"/>
</g>
{label(410, 262, "包好毛巾的冰枕（袋）放在腋下", 140, 125, "start")}
<!-- 床頭、床尾 -->
<text x="110" y="600" class="sm" style="fill:{STEEL_D}">床頭</text>
<text x="970" y="600" class="sm" style="fill:{STEEL_D}" text-anchor="end">床尾</text>
<!-- 右側說明 -->
<rect x="1020" y="150" width="230" height="470" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<text x="1135" y="205" class="lab" text-anchor="middle" style="fill:{TEAL}">置於病人</text>
<text x="1135" y="245" class="lab" text-anchor="middle" style="fill:{TEAL}">所需使用</text>
<text x="1135" y="285" class="lab" text-anchor="middle" style="fill:{TEAL}">的部位</text>
<text x="1135" y="330" class="sm" text-anchor="middle">本例：腋下</text>
<circle cx="1135" cy="425" r="58" fill="#fff" stroke="{INK}" stroke-width="5"/>
<path d="M1135,425 L1135,382 M1135,425 L1166,440" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
<path d="M1135,367 A58,58 0 0,1 1185,396" stroke="{AMBER}" stroke-width="10" fill="none"/>
<text x="1135" y="530" class="sm" text-anchor="middle">依醫囑時間</text>
<text x="1135" y="566" class="sm" text-anchor="middle">每次 15–20 分鐘</text>
<text x="1135" y="600" class="sm" text-anchor="middle">隨時觀察反應</text>
<text x="90" y="680" class="sm">從上往下看：病人平躺，冰枕包好毛巾，放在醫囑需要的部位</text>
"""
    return page("冰枕（袋）放置部位", b, "稽核題號 06・07")
