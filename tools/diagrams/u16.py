"""單元 16 導尿管清潔：教學圖。只畫蓋好被子／穿好衣服的外形與抽象管子，不畫任何身體細節。"""
from make_diagrams import *  # noqa: F401,F403

URINE = "#F3D36B"


def _bag(x, y, s=1.0, fill=URINE):
    """尿袋（含刻度）：(x, y) 是掛鉤處"""
    return f"""
<g transform="translate({x},{y}) scale({s})">
 <path d="M-10,0 Q0,-14 10,0" fill="none" stroke="{STEEL_D}" stroke-width="5"/>
 <path d="M-70,10 L70,10 Q80,10 80,22 L80,170 Q80,190 60,190 L-60,190 Q-80,190 -80,170 L-80,22 Q-80,10 -70,10z" fill="#F4FAFD" stroke="#9FB7C8" stroke-width="4"/>
 <path d="M-76,110 L76,110 L76,170 Q76,186 58,186 L-58,186 Q-76,186 -76,170z" fill="{fill}" opacity=".85"/>
 <path d="M50,40 H70 M56,70 H70 M50,100 H70 M56,130 H70 M50,160 H70" stroke="#7F98AA" stroke-width="3"/>
 <rect x="-8" y="190" width="16" height="26" rx="4" fill="#9FB7C8"/>
</g>"""


def u16_bag_below():
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
<!-- 病床（床頭在左），病人平躺、被子蓋好 -->
<rect x="80" y="380" width="820" height="60" rx="12" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="80" y="440" width="820" height="24" fill="{STEEL}"/>
<rect x="120" y="464" width="18" height="160" fill="{STEEL_D}"/><rect x="840" y="464" width="18" height="160" fill="{STEEL_D}"/>
<circle cx="129" cy="628" r="15" fill="{INK}"/><circle cx="849" cy="628" r="15" fill="{INK}"/>
<rect x="100" y="338" width="150" height="44" rx="20" fill="#FFFFFF" stroke="#CBD5DC" stroke-width="3"/>
<circle cx="172" cy="312" r="44" fill="{SKIN}"/>
<path d="M172,268 A44,44 0 0 0 130,302 Q150,290 182,272z" fill="{HAIR}"/>
<path d="M220,380 L220,330 Q260,300 340,298 L820,306 Q880,310 880,350 L880,380z" fill="#A9CBEA" stroke="#7FA3CF" stroke-width="4"/>
<!-- 膀胱高度參考線 -->
<line x1="60" y1="345" x2="1240" y2="345" stroke="{TEAL}" stroke-width="4" stroke-dasharray="14 10"/>
<text x="1240" y="330" class="sm" text-anchor="end" style="fill:{TEAL};font-weight:800">膀胱高度</text>
<!-- 尿管：從被子下出來，沿床邊順順往下，無扭曲 -->
<path d="M500,372 C520,420 560,440 590,470 C620,500 640,520 640,548" fill="none" stroke="#E9DFA8" stroke-width="12" stroke-linecap="round"/>
<path d="M500,372 C520,420 560,440 590,470 C620,500 640,520 640,548" fill="none" stroke="#C9B85E" stroke-width="3"/>
<!-- 尿袋掛在床架上，低於床墊 -->
<rect x="600" y="458" width="80" height="10" rx="4" fill="{STEEL_D}"/>
{_bag(640, 468, 0.8)}
<!-- 高度差 -->
<line x1="740" y1="352" x2="740" y2="458" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>
<text x="756" y="420" class="lab" style="fill:{RED}">尿袋低於膀胱</text>
{label(560, 440, "尿管順暢無扭曲", 300, 560, "start")}
<!-- 右側：錯誤示範 -->
<rect x="1000" y="400" width="240" height="220" rx="20" fill="#FFFFFF" stroke="#E7C3B9" stroke-width="4"/>
<line x1="1010" y1="440" x2="1230" y2="440" stroke="{TEAL}" stroke-width="3" stroke-dasharray="10 8"/>
{_bag(1120, 410, 0.45)}
<path d="M1060,430 L1180,540 M1180,430 L1060,540" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>
<text x="1120" y="600" class="sm" text-anchor="middle" style="fill:{RED};font-weight:800">拿高：尿液逆流</text>
<text x="60" y="140" class="sm">移動尿袋時，也要保持尿袋低於膀胱</text>
"""
    return page("導尿管　尿袋低於膀胱", b, "稽核題號 09")


def _person(x, y, pants, extra="", sc=0.85):
    """正面站立、穿著整齊的中性人形（睡衣），(x, y) 為頭頂；extra 以人形座標畫在同一群組"""
    return f"""
<g transform="translate({x},{y}) scale({sc})">
 <circle cx="0" cy="50" r="46" fill="{SKIN}"/>
 <path d="M-46,46 Q-40,0 0,0 Q40,0 46,46 Q30,20 0,22 Q-30,20 -46,46z" fill="{HAIR}"/>
 <rect x="-18" y="92" width="36" height="22" fill="{SKIN}"/>
 <path d="M-80,120 Q0,100 80,120 L92,300 L-92,300z" fill="{pants}" stroke="#5F82AE" stroke-width="3"/>
 <path d="M-80,120 L-118,270 L-96,280 L-66,170z M80,120 L118,270 L96,280 L66,170z" fill="{pants}" stroke="#5F82AE" stroke-width="3"/>
 <circle cx="-108" cy="288" r="16" fill="{SKIN}"/><circle cx="108" cy="288" r="16" fill="{SKIN}"/>
 <path d="M-90,296 L90,296 L84,560 L14,560 L0,330 L-14,560 L-84,560z" fill="{pants}" stroke="#5F82AE" stroke-width="3"/>
 <rect x="-90" y="560" width="74" height="22" rx="10" fill="#6E7C88"/><rect x="16" y="560" width="74" height="22" rx="10" fill="#6E7C88"/>
 {extra}
</g>"""


def _tape(x, y, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})">'
            f'<rect x="-34" y="-14" width="68" height="28" rx="5" fill="#FFFFFF" stroke="#9FB0BC" stroke-width="3"/>'
            f'<path d="M-24,-8 v16 M-12,-8 v16 M0,-8 v16 M12,-8 v16 M24,-8 v16" stroke="#E1E7EB" stroke-width="3"/></g>')


def u16_fixation():
    fx, mx, top, sc = 330, 890, 175, 0.85
    zone_f = (f'<ellipse cx="36" cy="400" rx="30" ry="70" fill="{AMBER}" opacity=".35" stroke="{AMBER}" stroke-width="4" stroke-dasharray="10 6"/>'
              + _tape(36, 400, 84))
    zone_m = (f'<ellipse cx="0" cy="306" rx="74" ry="34" fill="{AMBER}" opacity=".35" stroke="{AMBER}" stroke-width="4" stroke-dasharray="10 6"/>'
              + _tape(14, 308, -10))
    b = f"""
<text x="360" y="128" class="lab" text-anchor="middle">女性：固定於大腿內側</text>
<text x="920" y="128" class="lab" text-anchor="middle">男性：固定於下腹部</text>
<rect x="110" y="150" width="500" height="540" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<rect x="670" y="150" width="500" height="540" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
{_person(fx, top, "url(#gown)", zone_f, sc)}
{_person(mx, top, "url(#stripe)", zone_m, sc)}
{label(fx + 70 * sc, top + 400 * sc, "大腿內側", 470, 580, "start", "sm")}
{label(mx + 78 * sc, top + 306 * sc, "下腹部", 1040, 520, "start", "sm")}
"""
    return page("導尿管固定位置", b, "稽核題號 08")


def u16_clean5cm():
    y = 360
    ox = 220
    cm = 150      # 示意比例：1 公分 = 150 px
    b = f"""
<!-- 抽象示意：左邊的圓盤代表尿道口，管子向右延伸 -->
<rect x="140" y="{y - 90}" width="80" height="180" rx="30" fill="{TEAL_L}" stroke="{TEAL}" stroke-width="4"/>
<text x="180" y="{y - 110}" class="lab" text-anchor="middle">尿道口</text>
<rect x="{ox}" y="{y - 16}" width="900" height="32" rx="16" fill="#F2EAD0" stroke="#C9B85E" stroke-width="3"/>
<text x="1140" y="{y + 10}" class="sm" style="fill:#8A7A35">尿管</text>
<!-- 清潔範圍 5 公分 -->
<rect x="{ox}" y="{y - 30}" width="{5 * cm}" height="60" rx="14" fill="{AMBER}" opacity=".25" stroke="{AMBER}" stroke-width="4" stroke-dasharray="12 8"/>
<!-- 尺 -->
<rect x="{ox}" y="{y + 60}" width="{5 * cm}" height="66" fill="#FFF6D8" stroke="#B9A35A" stroke-width="3"/>
{''.join(f'<line x1="{ox + i * cm}" y1="{y + 60}" x2="{ox + i * cm}" y2="{y + 94}" stroke="{INK}" stroke-width="3"/><text x="{ox + i * cm}" y="{y + 116}" text-anchor="middle" style="font-size:22px;font-weight:700">{i}</text>' for i in range(6))}
{''.join(f'<line x1="{ox + i * cm / 2}" y1="{y + 60}" x2="{ox + i * cm / 2}" y2="{y + 78}" stroke="{INK}" stroke-width="2"/>' for i in range(1, 10, 2))}
<text x="{ox + 5 * cm + 24}" y="{y + 116}" style="font-size:22px;font-weight:700">公分</text>
<text x="{ox + 5 * cm / 2 + 40}" y="{y - 52}" class="lab" text-anchor="middle" style="fill:#9A6A12">涵蓋 5 公分長</text>
<!-- 方向 -->
<line x1="{ox + 10}" y1="{y + 170}" x2="{ox + 5 * cm}" y2="{y + 170}" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>
<text x="{ox + 10}" y="{y + 215}" class="lab" style="fill:{RED};font-weight:800">依序由尿道口往尿道下方的方向清潔</text>
<!-- 步驟 -->
<g transform="translate(140,140)">
 <text x="0" y="0" class="sm">① 輕輕拉出尿管 0.5 公分</text>
 <text x="420" y="0" class="sm">② 優碘棉籤</text>
 <circle cx="570" cy="-8" r="13" fill="#9C5A2B"/>
 <text x="610" y="0" class="sm">③ 生理食鹽水棉籤</text>
 <circle cx="830" cy="-8" r="13" fill="#FFFFFF" stroke="#9FB7C8" stroke-width="3"/>
 <text x="870" y="0" class="sm">分別清潔</text>
</g>
"""
    return page("導尿管清潔　方向與範圍", b, "稽核題號 07")
