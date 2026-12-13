"""單元 08 教學圖：洗手技術。函式名稱＝圖名，回傳完整 SVG 字串。"""
from make_diagrams import *  # noqa: F401,F403

HL = "#F4B942"   # 搓洗部位標示色


def _hand(x, y, back=False, zone="", s=1.0):
    """一隻手（手指朝上、掌心或手背朝外）；zone：palm / back / gaps / web / wrist 用琥珀色標出搓洗部位"""
    fingers = [(-48, 58), (-24, 74), (0, 82), (24, 74)]   # 小指、無名指、中指、食指（拇指在右）
    f = "".join(f'<rect x="{fx}" y="{-40 - h}" width="21" height="{h + 20}" rx="10.5" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2.5"/>'
                for fx, h in fingers)
    nails = "".join(f'<rect x="{fx + 4}" y="{-36 - h}" width="13" height="15" rx="6" fill="#F7E3D4" stroke="{SKIN_D}" stroke-width="1.5"/>'
                    for fx, h in fingers) if back else ""
    thumb = (f'<rect x="-11" y="-50" width="23" height="64" rx="11.5" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2.5" '
             f'transform="translate(52,10) rotate(38)"/>')
    palm = f'<rect x="-52" y="-46" width="102" height="104" rx="26" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2.5"/>'
    wrist = f'<rect x="-36" y="50" width="70" height="70" rx="12" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2.5"/>'
    sleeve = f'<rect x="-44" y="112" width="86" height="28" rx="8" fill="{TEAL}"/>'
    z = ""
    if zone == "palm":
        z = f'<ellipse cx="-2" cy="6" rx="40" ry="40" fill="{HL}" opacity=".85"/>'
    elif zone == "back":
        z = f'<rect x="-46" y="-40" width="90" height="92" rx="22" fill="{HL}" opacity=".85"/>'
    elif zone == "gaps":
        z = "".join(f'<rect x="{gx}" y="-104" width="9" height="66" rx="4.5" fill="{HL}"/>' for gx in (-29, -5, 19))
    elif zone == "web":
        z = f'<path d="M26,-46 Q50,-42 70,-12 Q60,8 44,10 Q36,-16 26,-46z" fill="{HL}"/>'
    elif zone == "wrist":
        z = f'<rect x="-40" y="62" width="78" height="40" rx="10" fill="{HL}" opacity=".9"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{sleeve}{wrist}{thumb}{f}{palm}{nails}{z}</g>'


def _spin(cx, cy, r=34):
    """順時針搓揉箭頭"""
    return (f'<path d="M{cx - r},{cy} A{r},{r} 0 1,1 {cx},{cy + r}" fill="none" stroke="{RED}" stroke-width="5"/>'
            f'<path d="M{cx + 12},{cy + r - 11} L{cx - 4},{cy + r} L{cx + 12},{cy + r + 11}z" fill="{RED}"/>')


def u08_steps():
    steps = [("1", "手掌互搓", "palm", False, ""),
             ("2", "右手掌與左手背互搓", "back", True, "（再換手）"),
             ("3", "雙手指間", "gaps", False, ""),
             ("4", "虎口", "web", False, ""),
             ("5", "手腕", "wrist", False, "")]
    cards = []
    for i, (n, name, zone, back, note) in enumerate(steps):
        x = 40 + i * 244
        cx = x + 112
        cards.append(f"""
<rect x="{x}" y="110" width="224" height="440" rx="20" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<circle cx="{x + 34}" cy="146" r="22" fill="{TEAL}"/><text x="{x + 34}" y="155" class="sm" text-anchor="middle" style="fill:#fff;font-weight:800">{n}</text>
{_hand(cx, 330, back, zone)}
{_spin(cx + 70, 220, 26)}
<text x="{cx}" y="{506 if not note else 496}" class="sm" text-anchor="middle" style="font-weight:700">{name}</text>
<text x="{cx}" y="530" class="sm" text-anchor="middle" style="font-size:21px;fill:{RED}">{note}</text>""")
    b = f"""
{''.join(cards)}
<rect x="40" y="576" width="1200" height="110" rx="18" fill="{TEAL_L}"/>
<rect x="70" y="602" width="34" height="24" rx="6" fill="{HL}"/>
<text x="116" y="622" class="sm">＝要搓洗的部位</text>
<text x="70" y="668" class="lab">各部位 5 次或至少搓洗 15 秒，搓揉至泡沫產生</text>
<text x="1210" y="668" class="sm" text-anchor="end">手部保持低於手肘</text>
"""
    return page("洗手搓洗的部位與順序", b, "稽核題號 04")


def u08_elbow():
    # 側視：洗手台、水龍頭、前臂往下斜，手比手肘低
    ex, ey = 420, 330      # 手肘
    hx, hy = 690, 470      # 手
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
<!-- 洗手台 -->
<rect x="560" y="520" width="520" height="40" rx="10" fill="{STEEL}" stroke="{STEEL_D}" stroke-width="4"/>
<path d="M600,560 L1040,560 L990,640 L650,640z" fill="url(#steel)" stroke="{STEEL_D}" stroke-width="4"/>
<!-- 水龍頭與流動的水 -->
<path d="M960,520 L960,330 Q960,300 930,300 L700,300" fill="none" stroke="{STEEL_D}" stroke-width="22" stroke-linecap="round"/>
<path d="M692,312 L692,440" stroke="#7FC3E8" stroke-width="16" opacity=".75" stroke-linecap="round"/><path d="M770,520 L776,540" stroke="#7FC3E8" stroke-width="12" opacity=".75" stroke-linecap="round"/>
<!-- 上臂（袖子）、前臂、手 -->
<path d="M300,180 L{ex},{ey}" stroke="{TEAL}" stroke-width="64" stroke-linecap="round"/>
<path d="M{ex},{ey} L{hx - 40},{hy - 20}" stroke="{SKIN}" stroke-width="46" stroke-linecap="round"/>
<path d="M{ex},{ey} L{hx - 40},{hy - 20}" stroke="{SKIN_D}" stroke-width="2" opacity=".4"/>
<ellipse cx="{hx}" cy="{hy + 6}" rx="62" ry="34" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="3" transform="rotate(32 {hx} {hy + 6})"/>
<path d="M{hx + 30},{hy + 30} L{hx + 80},{hy + 70}" stroke="{SKIN}" stroke-width="22" stroke-linecap="round"/>
<g fill="#FFFFFF" stroke="#C9DCE8" stroke-width="2"><circle cx="{hx - 20}" cy="{hy - 20}" r="12"/><circle cx="{hx + 6}" cy="{hy - 30}" r="9"/><circle cx="{hx + 30}" cy="{hy - 6}" r="11"/></g>
<!-- 手肘高度線 -->
<line x1="200" y1="{ey}" x2="1240" y2="{ey}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="12 9"/>
<text x="1230" y="{ey - 12}" class="sm" text-anchor="end" style="fill:{TEAL}">手肘高度</text>
<!-- 高度差 -->
<line x1="{hx + 140}" y1="{ey + 6}" x2="{hx + 140}" y2="{hy + 40}" stroke="{RED}" stroke-width="5" marker-start="url(#ar)" marker-end="url(#ar)"/>
{label(ex - 6, ey + 12, "手肘", 330, 470, "end")}
{label(hx + 40, hy + 52, "手部低於手肘", 560, 610, "end")}
<text x="{hx + 160}" y="{(ey + hy) // 2 + 30}" class="lab" style="fill:{RED}">手較低</text>
<text x="40" y="690" class="sm">搓揉至泡沫產生、以流動自來水下直接沖洗時，都要保持手部低於手肘</text>
"""
    return page("手部低於手肘（側視）", b, "稽核題號 04・05")


def u08_time():
    # 時間軸 0～60 秒，1 秒 = 15 px
    X0, S = 280, 15
    ticks = "".join(f'<line x1="{X0 + t * S}" y1="520" x2="{X0 + t * S}" y2="536" stroke="{INK}" stroke-width="3"/>'
                    f'<text x="{X0 + t * S}" y="568" class="sm" text-anchor="middle">{t}</text>' for t in range(0, 61, 10))
    b = f"""
<!-- 濕洗手 -->
<path d="M110,180 Q80,230 110,250 Q140,230 110,180z" fill="#7FC3E8" stroke="#3E8EBF" stroke-width="3" transform="translate(0,-10) scale(1)"/>
<text x="60" y="300" class="lab">濕洗手</text>
<text x="60" y="334" class="sm" style="font-size:20px">洗手液＋流動水</text>
<rect x="{X0}" y="200" width="{40 * S}" height="80" rx="10" fill="{TEAL_L}"/>
<rect x="{X0 + 40 * S}" y="200" width="{20 * S}" height="80" rx="10" fill="{TEAL}"/>
<text x="{X0 + 50 * S}" y="252" class="lab" text-anchor="middle" style="fill:#fff">40–60 秒</text>
<!-- 乾洗手 -->
<rect x="94" y="384" width="34" height="62" rx="8" fill="#F2F7FA" stroke="{STEEL_D}" stroke-width="3"/>
<rect x="102" y="368" width="18" height="18" fill="{STEEL_D}"/>
<text x="60" y="476" class="lab">乾洗手</text>
<text x="60" y="508" class="sm" style="font-size:20px">酒精乾洗手液</text>
<rect x="{X0}" y="380" width="{20 * S}" height="80" rx="10" fill="#F7E1B5"/>
<rect x="{X0 + 20 * S}" y="380" width="{10 * S}" height="80" rx="10" fill="{AMBER}"/>
<text x="{X0 + 25 * S}" y="432" class="lab" text-anchor="middle" style="fill:#fff">20–30</text>
<text x="{X0 + 30 * S + 20}" y="432" class="lab">秒</text>
<!-- 時間軸 -->
<line x1="{X0}" y1="528" x2="{X0 + 62 * S}" y2="528" stroke="{INK}" stroke-width="3"/>
{ticks}
<text x="{X0 + 62 * S}" y="568" class="sm">秒</text>
<text x="60" y="650" class="lab">完成濕洗手至少需 40–60 秒；乾洗手至少需 20–30 秒</text>
"""
    return page("濕洗手與乾洗手的時間", b, "稽核題號 10・11")


def u08_moments():
    names = ["接觸病人前", "執行清潔／無菌操作技術前", "曝觸病人體液風險後", "接觸病人後", "接觸病人週遭環境後"]

    def badge(n, x, y, r=26):
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{AMBER}"/>'
                f'<text x="{x}" y="{y + 10}" class="lab" text-anchor="middle" style="fill:#fff">{n}</text>')

    lst = "".join(badge(i + 1, 690, 170 + i * 100) + f'<text x="736" y="{180 + i * 100}" class="lab">{t}</text>'
                  for i, t in enumerate(names))
    b = f"""
<!-- 病人週遭環境 -->
<rect x="40" y="100" width="570" height="560" rx="40" fill="{TEAL_L}" opacity=".55" stroke="{TEAL}" stroke-width="3" stroke-dasharray="14 10"/>
<text x="60" y="140" class="sm" style="fill:{TEAL};font-weight:700">病人週遭環境</text>
<!-- 床（俯視） -->
<rect x="200" y="160" width="250" height="440" rx="18" fill="#F7FAFC" stroke="{STEEL_D}" stroke-width="5"/>
<rect x="240" y="176" width="170" height="56" rx="24" fill="#FFFFFF" stroke="{STEEL}" stroke-width="3"/>
<circle cx="325" cy="222" r="38" fill="{SKIN}"/>
<path d="M287,214 Q296,180 325,180 Q354,180 363,214 Q345,198 325,198 Q305,198 287,214z" fill="{HAIR}"/>
<rect x="222" y="262" width="206" height="316" rx="30" fill="#A9CBEA" stroke="#7FA3CF" stroke-width="3"/>
<text x="325" y="430" class="lab" text-anchor="middle">病人</text>
<rect x="180" y="300" width="14" height="220" rx="6" fill="{STEEL_D}"/><rect x="456" y="300" width="14" height="220" rx="6" fill="{STEEL_D}"/>
<rect x="482" y="470" width="110" height="100" rx="10" fill="#D8B98A" stroke="#A8865A" stroke-width="3"/>
<text x="537" y="528" class="sm" text-anchor="middle">床旁桌</text>
<!-- 1、2：接觸前（箭頭進）；3、4：接觸後（箭頭出）；5：環境 -->
<line x1="104" y1="290" x2="214" y2="290" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>
<line x1="104" y1="420" x2="214" y2="420" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>
{badge(1, 80, 290)}{badge(2, 80, 420)}
<line x1="440" y1="250" x2="510" y2="250" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>
<line x1="440" y1="370" x2="510" y2="370" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>
{badge(4, 540, 250)}{badge(3, 540, 370)}
{badge(5, 537, 462, 24)}
{lst}
<text x="690" y="660" class="sm">前＝接觸／操作之前洗手；後＝接觸之後洗手</text>
"""
    return page("洗手五時機", b, "稽核題號 12")
