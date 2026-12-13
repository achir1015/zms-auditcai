"""單元 11 教學圖：鼻胃管灌食。函式名稱＝圖名，回傳完整 SVG 字串。"""
import math

from make_diagrams import *  # noqa: F401,F403

PANTS = "#B9D3EE"; PANTS_D = "#7FA3CF"; FORMULA = "#E9D3A6"; TUBE = "#9AD0C8"
A = 30                                  # 床頭抬高角度
D = (-math.cos(math.radians(A)), -math.sin(math.radians(A)))   # 床頭段方向（往左上）
N = (-D[1], D[0])                                               # 垂直床頭段、朝右上
N = (math.sin(math.radians(A)), -math.cos(math.radians(A)))


def _p(hx, hy, along, up):
    return hx + along * D[0] + up * N[0], hy + along * D[1] + up * N[1]


def _bed(hx, hy, show_angle=True):
    """側視病床：鉸點 (hx,hy)，床頭段往左上抬高 30 度；病人半坐臥（蓋被）"""
    e = _p(hx, hy, 400, 0)
    e2 = _p(hx, hy, 400, -40)
    hip = _p(hx, hy, 0, 52)
    sh = _p(hx, hy, 250, 52)
    head = _p(hx, hy, 330, 66)
    nose = _p(hx, hy, 330, 122)
    s = f"""
<!-- 床墊：床頭段＋床尾段 -->
<path d="M{hx},{hy} L{e[0]:.0f},{e[1]:.0f} L{e2[0]:.0f},{e2[1]:.0f} L{hx + 10},{hy + 40} L1160,{hy + 40} L1160,{hy}z"
      fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4" stroke-linejoin="round"/>
<rect x="{e[0] - 30:.0f}" y="{hy + 40}" width="{1190 - e[0]:.0f}" height="20" fill="{STEEL}"/>
<rect x="{e[0] - 10:.0f}" y="{hy + 60}" width="16" height="{640 - hy - 60}" fill="{STEEL_D}"/>
<rect x="1130" y="{hy + 60}" width="16" height="{640 - hy - 60}" fill="{STEEL_D}"/>
<!-- 腿（蓋被）＋軀幹＋頭 -->
<path d="M{hip[0]:.0f},{hip[1]:.0f} L1060,{hy - 40}" stroke="#A9CBEA" stroke-width="84" stroke-linecap="round"/>
<path d="M{hip[0]:.0f},{hip[1]:.0f} L{sh[0]:.0f},{sh[1]:.0f}" stroke="{STEEL_D}" stroke-width="112" stroke-linecap="round"/>
<path d="M{hip[0]:.0f},{hip[1]:.0f} L{sh[0]:.0f},{sh[1]:.0f}" stroke="url(#gown)" stroke-width="106" stroke-linecap="round"/>
<circle cx="{head[0]:.0f}" cy="{head[1]:.0f}" r="54" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>
<path d="M{head[0] - 54:.0f},{head[1]:.0f} Q{head[0] - 50:.0f},{head[1] - 56:.0f} {head[0] + 4:.0f},{head[1] - 56:.0f} Q{head[0] - 20:.0f},{head[1] - 20:.0f} {head[0] - 24:.0f},{head[1] + 30:.0f} Q{head[0] - 46:.0f},{head[1] + 30:.0f} {head[0] - 54:.0f},{head[1]:.0f}z" fill="{HAIR}"/>
<circle cx="{nose[0] - 4:.0f}" cy="{nose[1] + 2:.0f}" r="9" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>
"""
    if show_angle:
        a1 = _p(hx, hy, 220, 0)
        s += f"""
<line x1="{hx}" y1="{hy}" x2="{hx - 300}" y2="{hy}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 8"/>
<path d="M{hx - 220},{hy} A220,220 0 0,1 {a1[0]:.0f},{a1[1]:.0f}" fill="none" stroke="{RED}" stroke-width="5"/>
<text x="{hx - 300}" y="{hy - 30}" class="lab" style="fill:{RED};font-size:40px">30°</text>
"""
    return s, nose


def u11_bed30():
    body, _ = _bed(560, 520)
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
{body}
<text x="700" y="160" class="lab">坐姿，或至少抬高床頭 30 度</text>
<text x="700" y="204" class="sm">灌食前先調整臥位</text>
<text x="40" y="694" class="sm">側視圖：床頭段與水平面的夾角至少 30 度</text>
"""
    return page("灌食臥位：床頭至少抬高 30 度", b, "稽核題號 06")


def u11_after():
    body, _ = _bed(560, 520)
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
{body}
<text x="700" y="150" class="lab">灌食後維持坐姿，或至少抬高床頭 30 度</text>
<text x="700" y="200" class="lab" style="fill:{RED}">20–30 分鐘</text>
<text x="700" y="246" class="sm">避免立刻平躺</text>
"""
    return page("灌食後：維持 20–30 分鐘", b, "稽核題號 15")


def u11_height():
    hx, hy = 520, 560
    body, nose = _bed(hx, hy, show_angle=False)
    st = _p(hx, hy, 70, 60)                 # 胃的位置（示意）
    PX_CM = 6
    lvl = st[1] - 37 * PX_CM                 # 液面畫在 37 公分處（30～45 之間）
    y30, y45 = st[1] - 30 * PX_CM, st[1] - 45 * PX_CM
    sx = 800                                 # 空針中心
    top, bot = lvl - 50, lvl + 110
    ticks = "".join(f'<line x1="1010" y1="{st[1] - c * PX_CM:.0f}" x2="{1030 if c % 10 == 0 else 1022}" y2="{st[1] - c * PX_CM:.0f}" stroke="{INK}" stroke-width="2"/>'
                    + (f'<text x="1040" y="{st[1] - c * PX_CM + 8:.0f}" class="sm" style="font-size:20px">{c}</text>' if c % 10 == 0 else "")
                    for c in range(0, 51, 5))
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
{body}
<!-- 胃（示意） -->
<ellipse cx="{st[0]:.0f}" cy="{st[1]:.0f}" rx="30" ry="22" fill="#F5C9B8" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>
<text x="{st[0]:.0f}" y="{st[1] + 8:.0f}" class="sm" text-anchor="middle" style="font-size:20px;font-weight:700">胃</text>
<!-- 鼻胃管：鼻→胃（體內虛線）；鼻→空針 -->
<path d="M{nose[0]:.0f},{nose[1]:.0f} Q{nose[0] + 30:.0f},{nose[1] + 120:.0f} {st[0] + 10:.0f},{st[1] - 20:.0f}" fill="none" stroke="{TUBE}" stroke-width="6" stroke-dasharray="10 7"/>
<path d="M{nose[0] + 2:.0f},{nose[1]:.0f} C{nose[0] + 120:.0f},{nose[1] - 10:.0f} {sx - 40},{bot + 140} {sx},{bot + 28}" fill="none" stroke="{TUBE}" stroke-width="8"/>
<!-- 灌食空針（無活塞，食物由上倒入） -->
<path d="M{sx - 34},{top} L{sx + 34},{top} L{sx + 34},{bot} L{sx + 8},{bot + 16} L{sx + 8},{bot + 30} L{sx - 8},{bot + 30} L{sx - 8},{bot + 16} L{sx - 34},{bot}z"
      fill="#FFFFFF" stroke="{STEEL_D}" stroke-width="4"/>
<path d="M{sx - 31},{lvl} L{sx + 31},{lvl} L{sx + 31},{bot - 2} L{sx + 6},{bot + 14} L{sx + 6},{bot + 28} L{sx - 6},{bot + 28} L{sx - 6},{bot + 14} L{sx - 31},{bot - 2}z" fill="{FORMULA}"/>
<!-- 高度線與尺 -->
<line x1="{st[0] + 34:.0f}" y1="{st[1]:.0f}" x2="1010" y2="{st[1]:.0f}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="10 7"/>
<line x1="{sx + 36}" y1="{lvl}" x2="1010" y2="{lvl}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="10 7"/>
<rect x="990" y="{y45:.0f}" width="20" height="{y30 - y45:.0f}" fill="{AMBER}" opacity=".8"/>
<line x1="1010" y1="{st[1] - 50 * PX_CM:.0f}" x2="1010" y2="{st[1]:.0f}" stroke="{INK}" stroke-width="3"/>
{ticks}
<text x="1090" y="{(y30 + y45) / 2 - 10:.0f}" class="lab" style="fill:{RED}">30–45</text>
<text x="1090" y="{(y30 + y45) / 2 + 26:.0f}" class="lab" style="fill:{RED}">公分</text>
{label(sx - 36, lvl, "灌食空針液面", 560, 120, "end")}
<text x="40" y="694" class="sm">調整灌食空針高度：液面至胃距離約 30–45 公分，使食物緩緩流入胃內</text>
"""
    return page("灌食空針的高度", b, "稽核題號 10")


def _syringe(x, top, bot, level_frac, neck=False):
    lv = bot - (bot - top) * level_frac
    s = (f'<path d="M{x - 40},{top} L{x + 40},{top} L{x + 40},{bot} L{x + 10},{bot + 20} L{x + 10},{bot + 40} L{x - 10},{bot + 40} '
         f'L{x - 10},{bot + 20} L{x - 40},{bot}z" fill="#FFFFFF" stroke="{STEEL_D}" stroke-width="4"/>')
    if neck:
        s += f'<path d="M{x + 7},{bot + 16} L{x + 7},{bot + 38} L{x - 7},{bot + 38} L{x - 7},{bot + 16}z" fill="{FORMULA}"/>'
    else:
        s += (f'<path d="M{x - 37},{lv} L{x + 37},{lv} L{x + 37},{bot - 2} L{x + 7},{bot + 18} L{x + 7},{bot + 38} L{x - 7},{bot + 38} '
              f'L{x - 7},{bot + 18} L{x - 37},{bot - 2}z" fill="{FORMULA}"/>')
    return s


def u11_fold():
    b = f"""
<!-- 1 食物降到空針頸部 -->
<rect x="40" y="100" width="380" height="500" rx="22" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="230" y="146" class="lab" text-anchor="middle">① 食物至空針頸部</text>
{_syringe(230, 190, 400, 0, neck=True)}
<path d="M230,440 L230,560" stroke="{TUBE}" stroke-width="12"/>
{label(244, 420, "頸部", 290, 530, "start")}
<!-- 2 迅速反折 -->
<rect x="450" y="100" width="380" height="500" rx="22" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="640" y="146" class="lab" text-anchor="middle">② 迅速將鼻胃管反折</text>
{_syringe(640, 190, 400, 0, neck=True)}
<path d="M640,440 L640,532 Q640,546 626,546 Q612,546 612,532 L612,470 Q612,440 586,450 Q560,462 560,500 L560,552" fill="none" stroke="{TUBE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
<ellipse cx="664" cy="508" rx="16" ry="30" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="3"/>
<ellipse cx="590" cy="508" rx="16" ry="30" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="3"/>
<path d="M684,508 L700,508 M570,508 L554,508" stroke="{RED}" stroke-width="5"/>
<text x="720" y="516" class="sm" style="fill:{RED}">捏緊</text>
<text x="640" y="590" class="sm" text-anchor="middle">不要讓空氣流入</text>
<!-- 3 栓子塞上或反折 -->
<rect x="860" y="100" width="380" height="500" rx="22" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="1050" y="146" class="lab" text-anchor="middle">③ 栓子塞上或反折</text>
<path d="M1050,560 L1050,330" stroke="{TUBE}" stroke-width="14"/>
<rect x="1034" y="300" width="32" height="40" rx="8" fill="{TUBE}" stroke="#5FA79C" stroke-width="3"/>
<path d="M1066,310 Q1110,290 1100,250 Q1090,220 1050,226" fill="none" stroke="#5FA79C" stroke-width="6"/>
<rect x="1036" y="212" width="28" height="28" rx="6" fill="#5FA79C"/>
{label(1066, 330, "栓子塞上", 1090, 430, "start")}
<text x="640" y="660" class="sm" text-anchor="middle">灌食後灌入 20–30cc 溫水，再迅速將鼻胃管反折；最後將栓子塞上或反折</text>
"""
    return page("鼻胃管反折與栓子", b, "稽核題號 12・13・14")


def u11_residual():
    b = f"""
<!-- 左：反抽少量 → 繼續 -->
<rect x="40" y="100" width="580" height="520" rx="22" fill="#FFFFFF" stroke="{TEAL_L}" stroke-width="4"/>
<text x="330" y="150" class="lab" text-anchor="middle">反抽胃剩餘物 &lt; 100cc</text>
{_syringe(200, 200, 470, 0.2)}<line x1="140" y1="290" x2="260" y2="290" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/><text x="134" y="298" class="sm" text-anchor="end" style="font-size:22px;fill:{RED}">100cc</text><text x="134" y="428" class="sm" text-anchor="end" style="font-size:22px">30cc</text>
<path d="M200,510 L200,580" stroke="{TUBE}" stroke-width="10"/>
<text x="290" y="300" class="lab" style="fill:{TEAL}">可以繼續灌食</text>

<!-- 右：≧100cc → 暫停並報告 -->
<rect x="660" y="100" width="580" height="520" rx="22" fill="#FFF4F0" stroke="{RED}" stroke-width="4"/>
<text x="950" y="150" class="lab" text-anchor="middle">未消化食物 ≧ 100cc</text>
{_syringe(820, 200, 470, 0.72)}<line x1="760" y1="290" x2="880" y2="290" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/><text x="754" y="298" class="sm" text-anchor="end" style="font-size:22px;fill:{RED}">100cc</text>
<path d="M820,510 L820,580" stroke="{TUBE}" stroke-width="10"/>
<text x="900" y="300" class="lab" style="fill:{RED}">暫停本次灌食</text>
<text x="900" y="346" class="lab" style="fill:{RED}">報告護理人員</text>
<text x="640" y="676" class="sm" text-anchor="middle">灌食前一定要先反抽檢查胃剩餘物</text>
"""
    return page("反抽胃剩餘物：≧100cc 要暫停", b, "稽核題號 08")
