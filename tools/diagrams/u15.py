"""單元 15 會陰沖洗護理：教學圖。只畫蓋好被子的外形、抽象箭頭與編號清單，不畫任何身體細節。"""
from make_diagrams import *  # noqa: F401,F403


def _bedpan_top(x, y, s=1.0):
    """俯視便盆：左邊寬圓的座部（在後），右邊窄的開口（朝前）"""
    return f"""
<g transform="translate({x},{y}) scale({s})">
 <path d="M-150,0 C-150,-90 -60,-96 30,-80 L150,-44 Q172,-36 172,0 Q172,36 150,44 L30,80 C-60,96 -150,90 -150,0z" fill="url(#steel)" stroke="{STEEL_D}" stroke-width="5"/>
 <ellipse cx="-20" cy="0" rx="92" ry="52" fill="#E9EEF2" stroke="{STEEL_D}" stroke-width="4"/>
 <path d="M72,-30 L150,-30 Q160,0 150,30 L72,30 Q86,0 72,-30z" fill="#DCE3E8" stroke="{STEEL_D}" stroke-width="4"/>
</g>"""


def u15_bedpan():
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
<!-- 病床側面（床頭在左） -->
<rect x="60" y="430" width="760" height="60" rx="12" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="60" y="490" width="760" height="22" fill="{STEEL}"/>
<rect x="100" y="512" width="16" height="118" fill="{STEEL_D}"/><rect x="760" y="512" width="16" height="118" fill="{STEEL_D}"/>
<circle cx="108" cy="632" r="14" fill="{INK}"/><circle cx="768" cy="632" r="14" fill="{INK}"/>
<!-- 枕頭與頭 -->
<rect x="80" y="388" width="150" height="44" rx="20" fill="#FFFFFF" stroke="#CBD5DC" stroke-width="3"/>
<circle cx="150" cy="358" r="44" fill="{SKIN}"/>
<path d="M150,314 A44,44 0 0 0 108,350 Q130,336 160,318z" fill="{HAIR}"/>
<!-- 便盆在臀下（側面），座部朝頭側、開口朝腳側 -->
<!-- 被子：全身蓋好，屈膝把被子撐成小山 -->
<path d="M190,400 Q200,330 300,318 L470,318 Q560,300 640,190 Q660,170 690,200 Q740,300 790,400 Q800,420 790,430 L470,430 Q300,430 190,430z" fill="#A9CBEA" stroke="#7FA3CF" stroke-width="4"/>
<text x="560" y="290" class="sm" text-anchor="middle" style="fill:#3E6390">屈膝仰臥</text>
<!-- 便盆（在被子下，以虛線透視）：座部朝頭側、開口朝腳側 -->
<path d="M400,430 L394,398 Q398,384 430,384 L470,386 L470,430z" fill="#E6ECF0" stroke="{STEEL_D}" stroke-width="4" stroke-dasharray="10 6" opacity=".95"/>
<path d="M470,430 L470,386 L540,400 Q560,404 560,430z" fill="#D3DCE2" stroke="{STEEL_D}" stroke-width="4" stroke-dasharray="10 6" opacity=".95"/>
<text x="432" y="416" text-anchor="middle" style="font-size:20px;font-weight:800">座部</text>
<text x="514" y="422" text-anchor="middle" style="font-size:20px;font-weight:800">開口</text>
{label(470, 436, "便盆置於臀下（被子下）", 220, 590, "start")}
<!-- 方向示意 -->
<line x1="600" y1="560" x2="740" y2="560" stroke="{TEAL}" stroke-width="5"/><path d="M736,546 L764,560 L736,574z" fill="{TEAL}"/>
<text x="680" y="546" class="sm" text-anchor="middle" style="fill:{TEAL}">腳的方向＝前</text>
<!-- 右側放大：便盆俯視 -->
<rect x="860" y="110" width="390" height="500" rx="24" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="1055" y="158" class="lab" text-anchor="middle">便盆（俯視）</text>
<text x="880" y="225" class="sm" style="fill:{STEEL_D}">← 頭側</text>
<text x="1230" y="225" class="sm" text-anchor="end" style="fill:{STEEL_D}">腳側 →</text>
{_bedpan_top(1040, 350, 0.95)}
<text x="935" y="475" class="lab" text-anchor="middle" style="fill:{RED}">座部在後</text>
<text x="1160" y="475" class="lab" text-anchor="middle" style="fill:{RED}">開口朝前</text>
<line x1="935" y1="440" x2="935" y2="400" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>
<line x1="1160" y1="440" x2="1160" y2="390" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>
<text x="1055" y="560" class="sm" text-anchor="middle">寬的座部墊在臀下</text>
<text x="1055" y="594" class="sm" text-anchor="middle">開口朝向腳的方向</text>
<text x="60" y="140" class="sm">先脫健側褲管；女性採屈膝仰臥式或平躺仰臥</text>
<text x="60" y="176" class="sm">（全程蓋好被子、拉起圍簾）</text>
"""
    return page("會陰沖洗　便盆方向", b, "稽核題號 05")


def u15_rinse():
    b = f"""
<rect x="140" y="130" width="560" height="520" rx="30" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<!-- 由上往下 -->
<text x="450" y="200" class="lab" text-anchor="middle">沖洗方向</text>
<rect x="300" y="250" width="300" height="80" rx="40" fill="{TEAL_L}" stroke="{TEAL}" stroke-width="4"/>
<text x="450" y="302" class="lab" text-anchor="middle">恥骨聯合處</text>
<line x1="450" y1="340" x2="450" y2="460" stroke="{RED}" stroke-width="12"/><path d="M420,455 L450,500 L480,455z" fill="{RED}"/>
<rect x="300" y="510" width="300" height="80" rx="40" fill="#F6E7C8" stroke="{AMBER}" stroke-width="4"/>
<text x="450" y="562" class="lab" text-anchor="middle">會陰部</text>
<text x="490" y="430" class="lab" style="fill:{RED}">往下沖洗</text>
<!-- 右側：不要反方向 -->
<rect x="780" y="230" width="380" height="300" rx="30" fill="#FFFFFF" stroke="#E7C3B9" stroke-width="4"/>
<line x1="970" y1="470" x2="970" y2="320" stroke="#B9C2C9" stroke-width="10"/><path d="M944,326 L970,286 L996,326z" fill="#B9C2C9"/>
<path d="M900,330 L1040,450 M1040,330 L900,450" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>
<text x="970" y="500" class="lab" text-anchor="middle" style="fill:{RED}">不要反方向</text>
<text x="640" y="695" class="sm" text-anchor="middle">由恥骨聯合處往會陰部沖洗</text>
"""
    return page("會陰沖洗　沖洗方向", b, "稽核題號 05")


def u15_swabs():
    rows = [
        ("1", "第一支棉棒", "分開小陰唇，清洗尿道、陰道口及小陰唇內面"),
        ("2", "第二支棉棒", "清洗遠側小陰唇及大陰唇內面"),
        ("3", "第三支棉棒", "清洗近側小陰唇外面及大陰唇內面"),
        ("4", "第四支棉棒", "清洗遠側大陰唇外面"),
        ("5", "第五支棉棒", "清洗近側大陰唇外面"),
    ]
    out = ""
    y0, dy = 150, 82
    for i, (n, t, d) in enumerate(rows):
        y = y0 + i * dy
        out += f"""
<rect x="90" y="{y}" width="1000" height="66" rx="33" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="3"/>
<circle cx="126" cy="{y + 33}" r="26" fill="{TEAL}"/>
<text x="126" y="{y + 43}" text-anchor="middle" style="font-size:28px;font-weight:800;fill:#fff">{n}</text>
<line x1="170" y1="{y + 33}" x2="250" y2="{y + 33}" stroke="#D8C9A8" stroke-width="6" stroke-linecap="round"/>
<ellipse cx="258" cy="{y + 33}" rx="14" ry="10" fill="#FFFFFF" stroke="#C9B994" stroke-width="3"/>
<text x="290" y="{y + 43}" class="sm" style="font-weight:800">{t}</text>
<text x="430" y="{y + 43}" class="sm">{d}</text>"""
    y = y0 + 5 * dy + 10
    out += f"""
<rect x="90" y="{y}" width="1000" height="66" rx="33" fill="#F6E7C8" stroke="{AMBER}" stroke-width="3"/>
<circle cx="126" cy="{y + 33}" r="26" fill="{AMBER}"/>
<text x="126" y="{y + 42}" text-anchor="middle" style="font-size:22px;font-weight:800;fill:#fff">乾</text>
<line x1="170" y1="{y + 33}" x2="250" y2="{y + 33}" stroke="#D8C9A8" stroke-width="8" stroke-linecap="round"/>
<ellipse cx="262" cy="{y + 33}" rx="20" ry="14" fill="#FFFFFF" stroke="#C9B994" stroke-width="3"/>
<text x="296" y="{y + 43}" class="sm" style="font-weight:800">最後：乾的大棉棒</text>
<text x="520" y="{y + 43}" class="sm">由小陰唇→大陰唇→會陰部周圍擦乾</text>"""
    b = f"""
<text x="90" y="125" class="sm" style="fill:{TEAL};font-weight:800">女性患者：每一支只用一次，照順序換下一支</text>
{out}
<g transform="translate(1170,360)">
 <line x1="0" y1="-200" x2="0" y2="190" stroke="{RED}" stroke-width="8" marker-end="url(#ar)"/>
 <text x="30" y="-120" class="lab" style="fill:{RED};writing-mode:tb">由內而外</text>
</g>
"""
    return page("會陰沖洗　五支棉棒的順序", b, "稽核題號 06")
