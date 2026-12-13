"""單元 09 教學圖：翻身護理。函式名稱＝圖名，回傳完整 SVG 字串。"""
import math

from make_diagrams import *  # noqa: F401,F403

PANTS = "#B9D3EE"; PANTS_D = "#7FA3CF"; PILLOW = "#FFFFFF"; PILLOW_D = "#B8C4CC"


def _badge(n, x, y, r=22):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{AMBER}"/>'
            f'<text x="{x}" y="{y + 9}" class="sm" text-anchor="middle" style="fill:#fff;font-weight:800">{n}</text>')


def _cg(x, y):
    """照服員（俯視小人：頭＋肩）"""
    return (f'<ellipse cx="{x}" cy="{y}" rx="34" ry="62" fill="{TEAL}"/>'
            f'<circle cx="{x}" cy="{y}" r="26" fill="#3B2F2A"/>')


def _cross(turn):
    """俯視（床頭在上）。turn='L' 左側臥前準備；'R' 右側臥前準備（左右鏡射）。
    仰臥、俯視、頭在上：病人的右邊＝畫面左邊。"""
    m = turn == "R"
    near = "左" if m else "右"          # 照服員站的那側＝要移過去的床邊
    top = "左" if m else "右"           # 在上面的腿
    tgt = "右" if m else "左"           # 要翻向的那側
    body = f"""
<g transform="{'translate(1280,0) scale(-1,1)' if m else ''}">
 <!-- 床（俯視）＋床欄 -->
 <rect x="390" y="96" width="500" height="600" rx="18" fill="#F7FAFC" stroke="{STEEL_D}" stroke-width="5"/>
 <rect x="372" y="200" width="14" height="380" rx="6" fill="{STEEL_D}"/>
 <rect x="894" y="200" width="14" height="380" rx="6" fill="{STEEL_D}"/>
 <rect x="440" y="110" width="200" height="70" rx="26" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="3"/>
 <!-- 病人：已移到靠近照服員的床邊 -->
 <circle cx="540" cy="160" r="46" fill="{SKIN}"/>
 <path d="M496,150 Q500,112 540,110 Q580,112 584,150 Q566,128 540,128 Q514,128 496,150z" fill="{HAIR}"/>
 <rect x="452" y="208" width="176" height="236" rx="46" fill="url(#gown)" stroke="{STEEL_D}" stroke-width="2"/>
 <rect x="426" y="222" width="34" height="190" rx="17" fill="url(#gown)" stroke="{STEEL_D}" stroke-width="2"/>
 <rect x="620" y="222" width="34" height="190" rx="17" fill="url(#gown)" stroke="{STEEL_D}" stroke-width="2"/>
 <rect x="460" y="420" width="160" height="80" rx="30" fill="{PANTS}" stroke="{PANTS_D}" stroke-width="2"/>
 <!-- 下面那條腿：病人{('右' if m else '左')}腿（髖在畫面右）斜向左下 -->
 <path d="M585,470 L505,650" stroke="{PANTS_D}" stroke-width="58" stroke-linecap="round"/>
 <path d="M585,470 L505,650" stroke="{PANTS}" stroke-width="52" stroke-linecap="round"/>
 <ellipse cx="496" cy="676" rx="22" ry="16" fill="{SKIN}"/>
 <!-- 上面那條腿：交叉壓在上面 -->
 <path d="M495,470 L585,650" stroke="{PANTS_D}" stroke-width="58" stroke-linecap="round"/>
 <path d="M495,470 L585,650" stroke="#D3E3F5" stroke-width="52" stroke-linecap="round"/>
 <ellipse cx="594" cy="676" rx="22" ry="16" fill="{SKIN}"/>
 <!-- 照服員站在近側 -->
 {_cg(300, 380)}
 <!-- 之後翻向對側 -->
 <path d="M690,470 C750,440 800,470 830,520" fill="none" stroke="{TEAL}" stroke-width="4" stroke-dasharray="14 9" marker-end="url(#ar)"/>
</g>"""
    # 文字不鏡射，各自依方向計算位置
    X = (lambda x: 1280 - x) if m else (lambda x: x)
    a_out, a_in = ("start", "end") if m else ("end", "start")  # a_out：靠外側對齊
    t = f"""
{body}
<text x="{X(300)}" y="480" class="sm" text-anchor="middle" style="font-weight:700">照服員</text>
<text x="{X(300)}" y="512" class="sm" text-anchor="middle">站病人{near}側</text>
<g class="sm">
 <text x="{X(930)}" y="130" text-anchor="{a_in}" style="fill:{TEAL};font-weight:700">俯視圖（床頭在上）</text>
 <text x="{X(930)}" y="180" text-anchor="{a_in}">① 放下{near}側床欄，</text>
 <text x="{X(930)}" y="214" text-anchor="{a_in}">　 將病人先移至{near}邊床邊</text>
 <text x="{X(930)}" y="264" text-anchor="{a_in}">② 雙腳呈交叉狀（{top}腿在上），</text>
 <text x="{X(930)}" y="298" text-anchor="{a_in}">　 拉起床欄</text>
</g>
<text x="{X(790)}" y="420" class="lab" text-anchor="middle" style="fill:{TEAL}">再翻向{tgt}側</text>
{label(X(560), 600, f"雙腳交叉：{top}腿在上", X(1250), 560, a_out)}
"""
    return page(f"{tgt}側臥準備：站{near}側、{top}腿在上", t, "稽核題號 " + ("09・10" if m else "06・07"))


def u09_cross_left():
    return _cross("L")


def u09_cross_right():
    return _cross("R")


def _lateral(turn):
    """俯視側臥（看到病人上側的身體側面）。turn='L' 左側臥（臉朝畫面右）；'R' 右側臥（鏡射）。"""
    m = turn == "R"
    low, up = ("右", "左") if m else ("左", "右")
    sx, sy = 650, 236                         # 下側肩膀
    a = math.radians(30)
    ex, ey = sx + 190 * math.sin(a), sy + 190 * math.cos(a)
    arc0 = (sx, sy + 110); arc1 = (sx + 110 * math.sin(a), sy + 110 * math.cos(a))
    body = f"""
<g transform="{'translate(1280,0) scale(-1,1)' if m else ''}">
 <rect x="330" y="96" width="620" height="604" rx="18" fill="#F7FAFC" stroke="{STEEL_D}" stroke-width="5"/>
 <rect x="312" y="200" width="14" height="380" rx="6" fill="{STEEL_D}"/>
 <rect x="954" y="200" width="14" height="380" rx="6" fill="{STEEL_D}"/>
 <!-- 頭下枕頭 -->
 <rect x="520" y="104" width="230" height="70" rx="26" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="3"/>
 <!-- 背部枕頭：支托頸部和上背部 -->
 <rect x="466" y="150" width="96" height="250" rx="40" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="4"/>
 <!-- 下側手臂（壓在身體下，只露出拉出來的部分）：肩拉出 30 度 -->
 <path d="M{sx},{sy} L{ex:.0f},{ey:.0f}" stroke="{STEEL_D}" stroke-width="46" stroke-linecap="round"/>
 <path d="M{sx},{sy} L{ex:.0f},{ey:.0f}" stroke="url(#gown)" stroke-width="40" stroke-linecap="round"/>
 <!-- 頭（側面，臉朝前） -->
 <circle cx="630" cy="146" r="50" fill="{SKIN}"/>
 <path d="M580,150 Q578,100 628,94 Q660,94 668,112 Q630,110 612,136 Q606,160 580,150z" fill="{HAIR}"/>
 <path d="M676,150 q10,8 0,14" stroke="{SKIN_D}" stroke-width="4" fill="none"/>
 <!-- 軀幹（側面） -->
 <rect x="566" y="190" width="128" height="290" rx="52" fill="url(#gown)" stroke="{STEEL_D}" stroke-width="2"/>
 <rect x="566" y="440" width="138" height="80" rx="34" fill="{PANTS}" stroke="{PANTS_D}" stroke-width="2"/>
 <!-- 下側腿：伸直 -->
 <path d="M612,500 L612,672" stroke="{PANTS_D}" stroke-width="56" stroke-linecap="round"/>
 <path d="M612,500 L612,672" stroke="{PANTS}" stroke-width="50" stroke-linecap="round"/>
 <ellipse cx="626" cy="686" rx="30" ry="14" fill="{SKIN}"/>
 <!-- 上側腿下的枕頭 -->
 <ellipse cx="790" cy="590" rx="110" ry="70" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="4"/>
 <!-- 上側腿：彎曲，膝往前放在枕頭上 -->
 <path d="M666,490 L812,548 L790,660" fill="none" stroke="{PANTS_D}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M666,490 L812,548 L790,660" fill="none" stroke="#D3E3F5" stroke-width="50" stroke-linecap="round" stroke-linejoin="round"/>
 <ellipse cx="804" cy="676" rx="30" ry="14" fill="{SKIN}"/>
 <!-- 30 度：身體長軸（虛線）與拉出的下側手臂 -->
 <line x1="{sx}" y1="{sy}" x2="{sx}" y2="{sy + 200}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 8"/>
 <path d="M{arc0[0]},{arc0[1]} A110,110 0 0,0 {arc1[0]:.0f},{arc1[1]:.0f}" fill="none" stroke="{RED}" stroke-width="5"/>
</g>"""
    X = (lambda x: 1280 - x) if m else (lambda x: x)
    L_, R_ = ("end", "start") if m else ("start", "end")   # 畫面左欄、右欄的對齊
    LX, RX = X(30), X(1250)

    def two(x, y, a, l1, l2, cls="sm"):
        return (f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{a}">{l1}</text>'
                f'<text x="{x}" y="{y + 32}" class="sm" text-anchor="{a}">{l2}</text>')
    t = f"""
{body}
<text x="{X(sx + 40)}" y="{sy + 140}" class="lab" text-anchor="{L_}" style="fill:{RED}">30°</text>
<g class="sm"><text x="{RX}" y="120" text-anchor="{R_}" style="fill:{TEAL};font-weight:700">俯視圖（床頭在上）</text>
<text x="{RX}" y="156" text-anchor="{R_}">照服員站病人{low}側，</text>
<text x="{RX}" y="188" text-anchor="{R_}">扶肩、扶髖翻向{low}側</text></g>
<line x1="{RX}" y1="330" x2="{X(ex + 10):.0f}" y2="{ey:.0f}" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>
{two(RX, 280, R_, f"{low}肩拉出來", "（30 度）", "lab")}
<line x1="{RX}" y1="530" x2="{X(850)}" y2="580" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>
{two(RX, 480, R_, f"{up}腳彎曲", "並墊一枕頭支托", "lab")}
<text x="{RX}" y="660" class="sm" text-anchor="{R_}">最後拉起床欄</text>
<line x1="{LX}" y1="300" x2="{X(470)}" y2="290" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>
{two(LX, 250, L_, "背部墊枕頭", "支托頸部和上背部", "lab")}
<line x1="{LX}" y1="620" x2="{X(584)}" y2="620" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>
<text x="{LX}" y="600" class="lab" text-anchor="{L_}">{low}腳伸直</text>
"""
    return page(f"{low}側臥的擺位與支托", t, "稽核題號 " + ("11" if m else "08"))


def u09_lateral_left():
    return _lateral("L")


def u09_lateral_right():
    return _lateral("R")


def u09_tilt():
    # 從床尾看過去的軀幹橫切面；P 是身體靠床那一端。身體右側抬高 → 背朝右下，枕頭墊在右下背臀部
    PX, PY, HL_, RY, D = 470, 560, 150, 70, 52

    def u(deg):
        return math.cos(math.radians(deg)), -math.sin(math.radians(deg))

    def body(deg, ghost=False):
        ux, uy = u(deg)
        cx, cy = PX + HL_ * ux, PY + HL_ * uy
        st = (f'fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="10 8"' if ghost
              else f'fill="url(#gown)" stroke="{STEEL_D}" stroke-width="3"')
        return f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{HL_}" ry="{RY}" transform="rotate({-deg} {cx:.0f} {cy:.0f})" {st}/>'

    ux, uy = u(D)
    nx, ny = -uy, ux                        # 背側法線（朝右下）
    cx, cy = PX + HL_ * ux, PY + HL_ * uy
    bk1 = (cx + 0.55 * HL_ * ux + RY * nx * .9, cy + 0.55 * HL_ * uy + RY * ny * .9)
    back = (cx + RY * nx + 20 * nx, cy + RY * ny + 20 * ny)
    chest = (cx - RY * nx - 34 * nx, cy - RY * ny - 34 * ny)
    R, W = 420, 400

    def pt(deg, r):
        a, b_ = u(deg)
        return PX + r * a, PY + r * b_
    p45, p60 = pt(45, R), pt(60, R)
    w45, w60 = pt(45, W), pt(60, W)
    b = f"""
<!-- 背臀部下的枕頭（右下） -->
<path d="M{PX + 30},{PY} L{PX + 330},{PY} Q{PX + 330},{PY - 90} {bk1[0]:.0f},{bk1[1]:.0f} Q{PX + 120},{PY - 40} {PX + 30},{PY}z"
      fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="4"/>
<path d="M{PX},{PY} L{w45[0]:.0f},{w45[1]:.0f} A{W},{W} 0 0,0 {w60[0]:.0f},{w60[1]:.0f}z" fill="{AMBER}" opacity=".35"/>
{body(45, True)}{body(60, True)}
{body(D)}
<text x="{back[0]:.0f}" y="{back[1] + 10:.0f}" class="sm" style="font-weight:700">背</text>
<text x="{chest[0]:.0f}" y="{chest[1] + 10:.0f}" class="sm" text-anchor="middle" style="font-weight:700">胸前</text>
<!-- 床墊（從床尾看） -->
<rect x="80" y="{PY}" width="1120" height="90" rx="16" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="80" y="{PY + 90}" width="1120" height="20" fill="{STEEL}"/>
<text x="110" y="{PY + 56}" class="sm">床面</text>
<!-- 角度：床面與身體橫軸 -->
<line x1="{PX}" y1="{PY}" x2="{PX + R + 40}" y2="{PY}" stroke="{INK}" stroke-width="3"/>
<line x1="{PX}" y1="{PY}" x2="{p45[0]:.0f}" y2="{p45[1]:.0f}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="10 8"/>
<line x1="{PX}" y1="{PY}" x2="{p60[0]:.0f}" y2="{p60[1]:.0f}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="10 8"/>
<path d="M{PX + W},{PY} A{W},{W} 0 0,0 {w45[0]:.0f},{w45[1]:.0f}" fill="none" stroke="{RED}" stroke-width="5"/>
<text x="{p45[0] + 12:.0f}" y="{p45[1] + 12:.0f}" class="lab" style="fill:{RED}">45°</text>
<text x="{p60[0] + 6:.0f}" y="{p60[1] - 8:.0f}" class="lab" style="fill:{RED}">60°</text>
{label(PX + 250, PY - 40, "枕頭墊於背臀部", 1240, 470, "end")}
<text x="60" y="200" class="lab">翻身時身體成側斜</text>
<text x="60" y="246" class="lab" style="fill:{RED}">45–60 度角</text>
<text x="40" y="700" class="sm">從床尾看過去（軀幹橫切面示意）：身體與床面夾角 45–60 度</text>
"""
    return page("側斜 45–60 度角", b, "稽核題號 18")


def u09_supine():
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
<!-- 病床（側視，床頭在左） -->
<rect x="70" y="470" width="1140" height="60" rx="14" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="70" y="530" width="1140" height="20" fill="{STEEL}"/>
<rect x="120" y="550" width="16" height="86" fill="{STEEL_D}"/><rect x="1150" y="550" width="16" height="86" fill="{STEEL_D}"/>
<!-- 1 頭頸肩枕頭 -->
<rect x="100" y="420" width="250" height="50" rx="22" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="4"/>
<!-- 6 足底枕頭 -->
<rect x="1078" y="320" width="56" height="150" rx="24" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="4"/>
<!-- 身體（側視，躺平，臉朝上） -->
<rect x="222" y="362" width="46" height="54" rx="14" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>
<path d="M262,350 Q280,326 330,318 L560,330 Q630,336 664,360
         L650,468 L590,470 Q556,452 520,452 Q480,452 452,466 L400,466 Q352,450 330,426 L262,420z"
      fill="url(#gown)" stroke="{STEEL_D}" stroke-width="3"/>
<path d="M664,360 L800,386 Q850,392 930,404 L1040,416 L1042,452 L940,442 L850,432 L800,428 Q740,440 690,466 L650,468z"
      fill="{PANTS}" stroke="{PANTS_D}" stroke-width="3"/>
<!-- 腳掌（腳尖朝上，腳底抵住枕頭） -->
<path d="M1036,416 L1048,352 Q1060,342 1074,352 L1076,452 L1040,452z" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="3"/>
<!-- 頭（臉朝上） -->
<circle cx="185" cy="375" r="50" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>
<path d="M135,375 Q134,332 166,322 Q150,350 160,380 Q168,410 196,424 Q150,420 135,375z" fill="{HAIR}"/>
<path d="M200,326 q8,-14 16,0" stroke="{SKIN_D}" stroke-width="4" fill="none"/>
<!-- 2 頸下小枕、3 腰下小枕、4 膝下小枕、5 小腿下小枕 -->
<ellipse cx="246" cy="420" rx="28" ry="7" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="3"/>
<ellipse cx="520" cy="461" rx="44" ry="9" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="3"/>
<ellipse cx="800" cy="449" rx="62" ry="21" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="3"/>
<ellipse cx="950" cy="456" rx="56" ry="14" fill="{PILLOW}" stroke="{PILLOW_D}" stroke-width="3"/>
{_badge(1, 130, 446)}
<line x1="246" y1="413" x2="246" y2="232" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6"/><circle cx="246" cy="413" r="6" fill="{AMBER}"/>{_badge(2, 246, 220)}
<line x1="520" y1="456" x2="520" y2="232" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6"/><circle cx="520" cy="456" r="6" fill="{AMBER}"/>{_badge(3, 520, 220)}
<line x1="800" y1="436" x2="800" y2="232" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6"/><circle cx="800" cy="436" r="6" fill="{AMBER}"/>{_badge(4, 800, 220)}
<line x1="950" y1="448" x2="950" y2="232" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6"/><circle cx="950" cy="448" r="6" fill="{AMBER}"/>{_badge(5, 950, 220)}
<line x1="1106" y1="320" x2="1106" y2="232" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6"/><circle cx="1106" cy="320" r="6" fill="{AMBER}"/>{_badge(6, 1106, 220)}
<!-- 說明 -->
<g class="sm" style="font-size:22px">
 <text x="40" y="118">① 枕頭墊高頭、頸及肩部</text>
 <text x="40" y="152">② 頸部以下凹陷處懸空→小枕頭支托</text>
 <text x="40" y="186">③ 腰部以下凹陷處懸空→小枕頭支托</text>
 <text x="660" y="118">④ 雙膝下置一小枕頭</text>
 <text x="660" y="152">⑤ 兩小腿下置一小枕頭</text>
 <text x="660" y="186">⑥ 雙腿自然伸直，外側可放枕頭，雙足抵住枕頭</text>
</g>
<text x="40" y="694" class="sm">側視圖（床頭在左）：仰臥步驟 1～6</text>
"""
    return page("仰臥擺位：六個支托點", b, "稽核題號 12–17")
