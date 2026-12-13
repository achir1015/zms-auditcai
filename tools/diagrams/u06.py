"""單元 06 更換清潔衣服技術 教學圖。函式名稱＝圖名（uNN_xxx），回傳完整 SVG 字串。"""
from make_diagrams import *  # noqa: F401,F403

BLK = "#A9CBEA"; BLK_D = "#7FA3CF"; PANTS = "#7FA3CF"


def _badge(x, y, n, r=26, fill=AMBER):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="3"/>'
            f'<text x="{x}" y="{y + r * .36:.0f}" text-anchor="middle" style="fill:#fff;font-size:{int(r * 1.1)}px;font-weight:800">{n}</text>')


def _caregiver(x, y):
    """照服員（從上往下看）：站在病床近側"""
    return (f'<ellipse cx="{x}" cy="{y}" rx="46" ry="92" fill="{TEAL}"/>'
            f'<circle cx="{x}" cy="{y}" r="34" fill="#3B3B3B"/>'
            f'<text x="{x}" y="{y + 130}" class="sm" text-anchor="middle" style="fill:{TEAL}">照服員</text>')


def _upper(first_near):
    """俯視：病人平躺，頭在上方；畫面左邊＝病人右側＝近側（照服員這側）"""
    n_near, n_far = (1, 2) if first_near else (2, 1)
    verb = "脫" if first_near else "穿"
    w1, w2 = ("先", "再") if first_near else ("再", "先")
    return f"""
<!-- 病床 -->
<rect x="360" y="96" width="560" height="620" rx="26" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="5"/>
<rect x="560" y="110" width="160" height="70" rx="22" fill="#fff" stroke="#D5DEE4" stroke-width="3"/>
<!-- 被子（腰部以下） -->
<rect x="420" y="470" width="440" height="230" rx="30" fill="{BLK}" stroke="{BLK_D}" stroke-width="4"/>
<!-- 兩隻袖子 -->
<line x1="560" y1="260" x2="500" y2="450" stroke="{BLK_D}" stroke-width="62" stroke-linecap="round"/>
<line x1="720" y1="260" x2="780" y2="450" stroke="{BLK_D}" stroke-width="62" stroke-linecap="round"/>
<line x1="560" y1="260" x2="500" y2="450" stroke="url(#stripe)" stroke-width="56" stroke-linecap="round"/>
<line x1="720" y1="260" x2="780" y2="450" stroke="url(#stripe)" stroke-width="56" stroke-linecap="round"/>
<circle cx="494" cy="478" r="24" fill="{SKIN}"/><circle cx="786" cy="478" r="24" fill="{SKIN}"/>
<!-- 身體 -->
<rect x="550" y="228" width="180" height="262" rx="40" fill="url(#stripe)" stroke="{BLK_D}" stroke-width="3"/>
<!-- 頭 -->
<rect x="620" y="200" width="40" height="36" fill="{SKIN}"/>
<circle cx="640" cy="168" r="50" fill="{SKIN}"/>
<path d="M592,160 Q596,116 640,114 Q684,116 688,160 Q670,136 640,134 Q610,136 592,160z" fill="{HAIR}"/>
<!-- 點滴（在病人左手＝遠側） -->
<rect x="1000" y="110" width="70" height="100" rx="14" fill="#E8F3FB" stroke="{STEEL_D}" stroke-width="3"/>
<rect x="1010" y="150" width="50" height="50" rx="8" fill="#BFE0F5"/>
<path d="M1035,210 C1030,320 900,360 796,420" stroke="{STEEL_D}" stroke-width="4" fill="none"/>
<rect x="784" y="410" width="30" height="22" rx="4" fill="#fff" stroke="{STEEL_D}" stroke-width="2"/>
<text x="1035" y="100" class="sm" text-anchor="middle">點滴</text>
<!-- 照服員在近側 -->
{_caregiver(270, 470)}
<!-- 號碼 -->
{_badge(520, 360, n_near)}
{_badge(760, 360, n_far)}
<!-- 左：近側 -->
<rect x="20" y="110" width="320" height="200" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
{_badge(66, 160, n_near, 24)}<text x="102" y="172" class="lab">{w1}{verb}</text>
<text x="40" y="228" class="sm">近側・健側</text>
<text x="40" y="270" class="sm">或沒打點滴的衣袖</text>
<!-- 右：遠側 -->
<rect x="940" y="250" width="320" height="200" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
{_badge(986, 300, n_far, 24)}<text x="1022" y="312" class="lab">{w2}{verb}</text>
<text x="960" y="368" class="sm">遠側・患側</text>
<text x="960" y="410" class="sm">或有打點滴的衣袖</text>
"""


def u06_undress():
    b = _upper(True) + f"""
<rect x="940" y="480" width="320" height="200" rx="20" fill="#FDF6E8" stroke="{AMBER}" stroke-width="3"/>
<text x="960" y="530" class="sm">脫下的衣袖</text>
<text x="960" y="570" class="sm">塞入背下，</text>
<text x="960" y="610" class="sm">移至另一側</text>
<text x="960" y="650" class="sm">再脫遠側</text>
"""
    return page("更換衣服　脫衣順序", b, "稽核題號 05・06")


def u06_dress():
    b = _upper(False) + f"""
<rect x="940" y="480" width="320" height="200" rx="20" fill="#FDF6E8" stroke="{AMBER}" stroke-width="3"/>
<text x="960" y="530" class="sm">穿衣順序與</text>
<text x="960" y="570" class="sm">脫衣相反：</text>
<text x="960" y="610" class="sm">先穿遠側、患側</text>
<text x="960" y="650" class="sm">或有打點滴的</text>
"""
    return page("更換衣服　穿衣順序", b, "稽核題號 07")


def _pants(x, y, gathered=False, briefs=True):
    """睡褲（正面平放）；gathered＝左右褲腳已分別套好（皺成一圈一圈）"""
    leg_h = 120 if gathered else 250
    g = (f'<path d="M{x},{y} L{x + 260},{y} L{x + 270},{y + 90 + leg_h} L{x + 150},{y + 90 + leg_h} L{x + 130},{y + 110} '
         f'L{x + 110},{y + 90 + leg_h} L{x - 10},{y + 90 + leg_h}z" fill="url(#stripe)" stroke="#5E83B3" stroke-width="4"/>'
         f'<rect x="{x - 4}" y="{y - 10}" width="268" height="24" rx="8" fill="#5E83B3"/>')
    if briefs:   # 內褲套在外褲裡面（虛線表示在裡層）
        g += (f'<path d="M{x + 10},{y + 14} L{x + 250},{y + 14} L{x + 236},{y + 96} Q{x + 130},{y + 120} {x + 24},{y + 96}z" '
              f'fill="#FFFFFF" fill-opacity=".85" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>')
    if gathered:
        for lx in (x - 6, x + 152):
            for k in range(4):
                yy = y + 120 + leg_h - 26 - k * 24
                g += f'<path d="M{lx},{yy} q60,16 120,0" stroke="#3F638F" stroke-width="5" fill="none"/>'
    return g


def u06_trousers():
    b = f"""
<!-- ① 內褲套進外褲 -->
<rect x="40" y="110" width="560" height="520" rx="22" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
{_badge(90, 160, 1)}<text x="130" y="172" class="lab">內、外褲先套好</text>
{_pants(190, 260, gathered=False)}
{label(330, 330, "內褲（在裡層）", 320, 236, "start", "sm")}
{label(450, 520, "外褲", 520, 600, "start", "sm")}
<!-- ② 左右褲腳分別套好 -->
<rect x="680" y="110" width="560" height="520" rx="22" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
{_badge(730, 160, 2)}<text x="770" y="172" class="lab">左、右褲腳分別套好</text>
{_pants(830, 260, gathered=True)}
{label(880, 482, "", 960, 560)}
{label(1040, 482, "", 960, 560)}
<text x="960" y="600" class="sm" text-anchor="middle">兩邊褲腳各自收攏、套好</text>
<text x="960" y="250" class="sm" text-anchor="middle" style="opacity:0">.</text>
<text x="640" y="680" class="lab" text-anchor="middle">穿褲子前：內、外褲，左、右褲腳先分別套好</text>
"""
    return page("更換衣服　穿褲前準備", b, "稽核題號 10")


def u06_legs():
    # 俯視：病人下半身，頭在上方（畫面外）；畫面左＝近側（健側），右＝遠側（患側）
    b = f"""
<rect x="360" y="96" width="560" height="620" rx="26" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="5"/>
<!-- 上衣下緣＋蓋住臀部的大單 -->
<rect x="500" y="96" width="280" height="70" fill="url(#stripe)" stroke="{BLK_D}" stroke-width="3"/>
<rect x="440" y="150" width="400" height="170" rx="30" fill="{BLK}" stroke="{BLK_D}" stroke-width="4"/>
<text x="640" y="244" class="sm" text-anchor="middle" style="fill:#3F638F">大單遮蓋</text>
<!-- 腿 -->
<line x1="580" y1="320" x2="560" y2="640" stroke="{SKIN}" stroke-width="70" stroke-linecap="round"/>
<line x1="700" y1="320" x2="720" y2="640" stroke="{SKIN}" stroke-width="70" stroke-linecap="round"/>
<!-- 遠側（患側）褲管已拉到大腿 -->
<path d="M664,310 L736,310 L756,580 L682,580z" fill="url(#stripe)" stroke="#5E83B3" stroke-width="4"/>
<!-- 近側（健側）褲管：還套在腳踝 -->
<path d="M520,600 L600,600 L604,650 L516,650z" fill="url(#stripe)" stroke="#5E83B3" stroke-width="4"/>
<path d="M520,610 q42,12 84,0 M520,628 q42,12 84,0" stroke="#3F638F" stroke-width="4" fill="none"/>
<path d="M560,590 V420" stroke="{TEAL}" stroke-width="6" stroke-dasharray="10 8"/>
<path d="M546,430 L560,404 L574,430z" fill="{TEAL}"/>
<!-- 照服員在近側 -->
{_caregiver(270, 430)}
{_badge(720, 450, 1)}
{_badge(560, 540, 2)}
<rect x="940" y="200" width="320" height="200" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
{_badge(986, 250, 1, 24)}<text x="1022" y="262" class="lab">先穿</text>
<text x="960" y="318" class="sm">遠側或患側</text>
<text x="960" y="360" class="sm">的褲管</text>
<rect x="20" y="110" width="320" height="200" rx="20" fill="#fff" stroke="{TEAL_L}" stroke-width="3"/>
{_badge(66, 160, 2, 24)}<text x="102" y="172" class="lab">再穿</text>
<text x="40" y="228" class="sm">近側或健側</text>
<text x="40" y="270" class="sm">的褲管</text>
"""
    return page("更換衣服　穿褲順序", b, "稽核題號 11")
