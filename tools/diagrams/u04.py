"""單元 04 床上使用便盆技術 教學圖。函式名稱＝圖名（uNN_xxx），回傳完整 SVG 字串。"""
from make_diagrams import *  # noqa: F401,F403

BLK = "#A9CBEA"; BLK_D = "#7FA3CF"; PAN = "#F4F7F9"; PAN_D = "#6F7E89"; GLOVE = "#7FB2E5"; GLOVE_D = "#4E86BF"
TOP = 420   # 床墊上緣


def _bed(x0=60, x1=1000):
    return (f'<rect x="{x0}" y="{TOP}" width="{x1 - x0}" height="60" rx="12" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>'
            f'<rect x="{x0}" y="{TOP + 60}" width="{x1 - x0}" height="22" fill="{STEEL}"/>'
            f'<rect x="{x0 + 50}" y="{TOP + 82}" width="16" height="110" fill="{STEEL_D}"/><rect x="{x1 - 66}" y="{TOP + 82}" width="16" height="110" fill="{STEEL_D}"/>'
            f'<rect x="{x0}" y="{TOP - 120}" width="20" height="200" rx="6" fill="{STEEL_D}"/>')


def _body(lift=0):
    """側面：病人仰臥、屈膝，被子從胸口蓋到腳；lift＝臀部抬高的高度"""
    hip_y = TOP - 36 - lift
    return f"""
<rect x="90" y="{TOP - 40}" width="150" height="40" rx="18" fill="#fff" stroke="#D5DEE4" stroke-width="3"/>
<circle cx="165" cy="{TOP - 78}" r="46" fill="{SKIN}"/>
<path d="M119,{TOP - 70} Q116,{TOP - 128} 170,{TOP - 126} Q206,{TOP - 122} 210,{TOP - 92} Q176,{TOP - 110} 150,{TOP - 96} Q128,{TOP - 84} 119,{TOP - 70}z" fill="{HAIR}"/>
<rect x="196" y="{TOP - 82}" width="50" height="36" fill="{SKIN}"/>
<path d="M230,{TOP - 46} L{560},{hip_y}" stroke="{BLK_D}" stroke-width="84" stroke-linecap="round"/>
<path d="M{560},{hip_y} L720,{TOP - 190} L840,{TOP - 26}" stroke="{BLK_D}" stroke-width="78" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M230,{TOP - 46} L{560},{hip_y}" stroke="{BLK}" stroke-width="76" stroke-linecap="round"/>
<path d="M{560},{hip_y} L720,{TOP - 190} L840,{TOP - 26}" stroke="{BLK}" stroke-width="70" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M232,{TOP - 84} Q246,{TOP - 46} 232,{TOP - 8}" stroke="url(#stripe)" stroke-width="16" fill="none"/>
"""


def _pan(x=470, y=TOP):
    """便盆側面：左邊寬圓的是座部，右邊較低、有把手的是開口端"""
    return (f'<path d="M{x},{y} L{x},{y - 30} Q{x},{y - 50} {x + 24},{y - 50} L{x + 96},{y - 50} Q{x + 112},{y - 50} {x + 124},{y - 36} '
            f'L{x + 186},{y - 24} Q{x + 198},{y - 22} {x + 198},{y - 12} L{x + 198},{y}z" fill="{PAN}" stroke="{PAN_D}" stroke-width="4"/>'
            f'<rect x="{x + 198}" y="{y - 22}" width="36" height="12" rx="5" fill="{PAN_D}"/>')


def _pan_top(cx, cy, s=1.0):
    """便盆俯視：左邊圓形座部（中間是開孔），右邊窄端是開口"""
    return (f'<g transform="translate({cx},{cy}) scale({s})">'
            f'<path d="M0,-64 Q-86,-64 -86,0 Q-86,64 0,64 L120,42 Q140,40 140,20 L140,-20 Q140,-40 120,-42z" fill="{PAN}" stroke="{PAN_D}" stroke-width="4"/>'
            f'<ellipse cx="6" cy="0" rx="58" ry="38" fill="#C9D2D8" stroke="{PAN_D}" stroke-width="3"/>'
            f'<path d="M64,-14 L140,-14 L140,14 L64,14 Q74,0 64,-14z" fill="#C9D2D8" stroke="{PAN_D}" stroke-width="3"/>'
            f'<rect x="140" y="-8" width="34" height="16" rx="6" fill="{PAN_D}"/></g>')


def _arm(x0, y0, x1, y1):
    """照服員的手：藍綠袖子＋藍色手套"""
    mx, my = x0 + (x1 - x0) * .7, y0 + (y1 - y0) * .7
    return (f'<line x1="{x0}" y1="{y0}" x2="{mx:.0f}" y2="{my:.0f}" stroke="{TEAL}" stroke-width="36" stroke-linecap="round"/>'
            f'<line x1="{mx:.0f}" y1="{my:.0f}" x2="{x1}" y2="{y1}" stroke="{GLOVE}" stroke-width="28" stroke-linecap="round"/>'
            f'<line x1="{mx:.0f}" y1="{my:.0f}" x2="{x1}" y2="{y1}" stroke="{GLOVE_D}" stroke-width="3" stroke-dasharray="2 14" opacity=".0"/>'
            f'<circle cx="{x1}" cy="{y1}" r="24" fill="{GLOVE}" stroke="{GLOVE_D}" stroke-width="3"/>')


def _dirs(y):
    return (f'<text x="70" y="{y}" class="lab" style="fill:{STEEL_D}">◀ 床頭</text>'
            f'<text x="990" y="{y}" class="lab" style="fill:{STEEL_D}" text-anchor="end">床尾 ▶</text>')


def u04_knees():
    b = f"""
{_bed()}
{_body(0)}
<!-- 腳掌踩床 -->
<path d="M836,{TOP - 8} L900,{TOP - 8}" stroke="{BLK_D}" stroke-width="16" stroke-linecap="round"/>
{label(720, TOP - 206, "雙膝彎曲", 560, 150, "start")}
{label(870, TOP - 10, "腳掌踩在床上", 1050, 300, "start")}
{label(400, TOP - 70, "仰臥（臉朝上）", 300, 200, "start")}
{_dirs(680)}
<rect x="1020" y="440" width="230" height="160" rx="18" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<text x="1135" y="488" class="lab" text-anchor="middle" style="fill:{TEAL}">屈膝仰臥式</text>
<text x="1135" y="530" class="sm" text-anchor="middle">雙腳才能施力</text>
<text x="1135" y="566" class="sm" text-anchor="middle">抬高臀部</text>
"""
    return page("床上使用便盆　屈膝仰臥式", b, "稽核題號 07")


def u04_bedpan():
    b = f"""
{_bed()}
{_body(56)}
{_pan(452)}
<path d="M560,{TOP - 140} v-24" stroke="{TEAL}" stroke-width="7"/><path d="M546,{TOP - 160} L560,{TOP - 186} L574,{TOP - 160}z" fill="{TEAL}"/>
<text x="480" y="{TOP - 196}" class="sm" style="fill:{TEAL}">抬高臀部</text>
{label(490, TOP - 40, "座部在後（靠床頭）", 120, 560, "start")}
{label(680, TOP - 18, "開口朝前（朝床尾）", 760, 560, "start")}
{_dirs(680)}
<!-- 右上：便盆俯視 -->
<rect x="910" y="96" width="340" height="300" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
<text x="1080" y="134" class="sm" text-anchor="middle" style="fill:{TEAL}">便盆（從上往下看）</text>
{_pan_top(1040, 230, 0.85)}
<text x="1040" y="324" class="sm" text-anchor="middle">座部</text>
<text x="1180" y="290" class="sm" text-anchor="middle">開口</text>
<text x="930" y="380" class="sm" style="fill:{STEEL_D}">◀ 床頭</text><text x="1230" y="380" class="sm" style="fill:{STEEL_D}" text-anchor="end">床尾 ▶</text>
"""
    return page("床上使用便盆　座部在後，開口朝前", b, "稽核題號 08")


def u04_remove():
    b = f"""
{_bed()}
{_body(46)}
<!-- 便盆被往外取出（稍微離開臀下） -->
<g opacity=".95">{_pan(452)}</g>
<!-- 照服員的兩隻手（從床的近側伸進去） -->
{_arm(270, 175, 372, TOP - 36)}
{_arm(510, 165, 586, TOP - 40)}
<!-- 雙足施力、臀部抬高 -->
<path d="M840,{TOP - 60} v40" stroke="{TEAL}" stroke-width="7"/><path d="M826,{TOP - 26} L840,{TOP} L854,{TOP - 26}z" fill="{TEAL}"/>
<text x="870" y="{TOP - 50}" class="sm" style="fill:{TEAL}">雙足施力</text>
{label(360, TOP - 20, "① 一手支托病人背部", 80, 580, "start")}
{label(590, TOP - 22, "② 一手伸進臀下取出便盆", 640, 580, "start")}
{_dirs(680)}
<text x="60" y="130" class="sm">請病人雙足施力抬高臀部，再取出便盆</text>
"""
    return page("床上使用便盆　取出便盆", b, "稽核題號 11")
