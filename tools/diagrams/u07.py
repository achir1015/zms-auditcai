"""單元 07 教學圖：病人輪椅、病床間移位。函式名稱＝圖名，回傳完整 SVG 字串。"""
import math

from make_diagrams import *  # noqa: F401,F403


def _rot(cx, cy, deg, x, y):
    """區域座標 (x, y) 經 translate(cx,cy) rotate(deg) 後的全域座標"""
    a = math.radians(deg)
    return round(cx + x * math.cos(a) - y * math.sin(a)), round(cy + x * math.sin(a) + y * math.cos(a))


def u07_wheelchair():
    # 俯視圖：床頭在上、床尾在下；病人從右側床緣下床
    BX0, BX1, BY0, BY1 = 380, 660, 120, 560      # 床
    ANG = -45                                   # 輪椅正面朝左上，和床緣成 45 度
    # 椅背後緣角（區域 (-70,72)，旋轉後 y +100）剛好齊床尾線
    cx, cy = 820, BY1 - 100
    fx, fy = _rot(cx, cy, ANG, 0, -118)         # 正面（踏板前緣）
    ax0, ay0 = cx, cy - 150                      # 45 度弧（從床緣方向到輪椅正面）
    ax1, ay1 = _rot(cx, cy, ANG, 0, -150)
    back_l = _rot(cx, cy, ANG, -60, 70); back_r = _rot(cx, cy, ANG, 66, 64)
    brake = _rot(cx, cy, ANG, 77, -30)
    foot = _rot(cx, cy, ANG, -38, -112)
    b = f"""
<!-- 地板 -->
<rect x="0" y="76" width="1280" height="644" fill="#EFE6D6"/>
<!-- 床頭板 -->
<rect x="{BX0 - 10}" y="{BY0 - 26}" width="{BX1 - BX0 + 20}" height="26" rx="8" fill="{STEEL_D}"/>
<text x="{(BX0 + BX1) // 2}" y="{BY0 - 34}" class="sm" text-anchor="middle">床頭</text>
<!-- 床 -->
<rect x="{BX0}" y="{BY0}" width="{BX1 - BX0}" height="{BY1 - BY0}" rx="16" fill="#F7FAFC" stroke="{STEEL_D}" stroke-width="5"/>
<rect x="{BX0 + 60}" y="{BY0 + 22}" width="{BX1 - BX0 - 120}" height="70" rx="26" fill="#FFFFFF" stroke="{STEEL}" stroke-width="3"/>
<!-- 被蓋扇形疊在床尾 -->
<g fill="#A9CBEA" stroke="#7FA3CF" stroke-width="3">
 <rect x="{BX0 + 14}" y="{BY1 - 110}" width="{BX1 - BX0 - 28}" height="30" rx="10"/>
 <rect x="{BX0 + 14}" y="{BY1 - 80}" width="{BX1 - BX0 - 28}" height="30" rx="10"/>
 <rect x="{BX0 + 14}" y="{BY1 - 50}" width="{BX1 - BX0 - 28}" height="30" rx="10"/>
</g>
<text x="{(BX0 + BX1) // 2}" y="{BY1 + 40}" class="sm" text-anchor="middle">床尾</text>
<!-- 床旁桌（床頭右側） -->
<rect x="{BX1 + 30}" y="{BY0}" width="130" height="110" rx="10" fill="#D8B98A" stroke="#A8865A" stroke-width="4"/>
<text x="{BX1 + 95}" y="{BY0 + 64}" class="sm" text-anchor="middle">床旁桌</text>
<!-- 床尾線、床緣線 -->
<line x1="{BX0 - 60}" y1="{BY1}" x2="1000" y2="{BY1}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="12 9"/>
<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 190}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="12 9"/>
<!-- 輪椅（俯視，正面朝左上） -->
<g transform="translate({cx},{cy}) rotate({ANG})">
 <line x1="0" y1="-60" x2="0" y2="-230" stroke="{AMBER}" stroke-width="5" stroke-dasharray="14 10"/>
 <rect x="-88" y="-52" width="20" height="124" rx="9" fill="{INK}"/>
 <rect x="68" y="-52" width="20" height="124" rx="9" fill="{INK}"/>
 <rect x="-62" y="-60" width="124" height="124" rx="12" fill="{TEAL_L}" stroke="{TEAL}" stroke-width="4"/>
 <rect x="-68" y="-44" width="12" height="96" rx="5" fill="{STEEL_D}"/>
 <rect x="56" y="-44" width="12" height="96" rx="5" fill="{STEEL_D}"/>
 <rect x="-70" y="56" width="140" height="16" rx="6" fill="{TEAL}"/>
 <circle cx="-62" cy="80" r="9" fill="{INK}"/><circle cx="62" cy="80" r="9" fill="{INK}"/>
 <rect x="-66" y="-90" width="12" height="22" rx="5" fill="{INK}"/><rect x="54" y="-90" width="12" height="22" rx="5" fill="{INK}"/>
 <line x1="-38" y1="-60" x2="-38" y2="-104" stroke="{STEEL_D}" stroke-width="6"/>
 <line x1="38" y1="-60" x2="38" y2="-104" stroke="{STEEL_D}" stroke-width="6"/>
 <rect x="-56" y="-116" width="40" height="9" rx="3" fill="{INK}"/><rect x="16" y="-116" width="40" height="9" rx="3" fill="{INK}"/>
 <rect x="70" y="-40" width="18" height="22" rx="4" fill="{RED}"/><rect x="-88" y="-40" width="18" height="22" rx="4" fill="{RED}"/>
</g>
<!-- 45 度角 -->
<path d="M{ax0},{ay0} A150,150 0 0,0 {ax1},{ay1}" fill="none" stroke="{RED}" stroke-width="5"/>
<text x="{cx - 112}" y="{cy - 150}" class="lab" style="fill:{RED};font-size:40px">45°</text>
{label(back_l[0] - 4, back_l[1] + 4, "椅背與床尾齊", 1240, 640, "end")}
{label(fx - 6, fy - 4, "正面向著床旁桌（床頭）", 1240, 140, "end")}
{label(brake[0] + 10, brake[1], "固定輪椅輪子", 1240, 450, "end")}
{label(foot[0] - 6, foot[1] + 8, "或拉起踏板", 690, 650, "start")}
<text x="{cx}" y="{cy - 200}" class="sm" text-anchor="middle" style="fill:{TEAL}">平行床緣</text>
<text x="40" y="700" class="sm">俯視圖：輪椅置於床尾，椅背與床尾齊，正面向著床旁桌，與床呈 45 度角</text>
"""
    return page("輪椅擺位（俯視）", b, "稽核題號 07")


def u07_brake():
    # 側視輪椅：面向左；煞車固定、踏板拉起
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
<g transform="translate(560,0)">
 <!-- 椅背、推把 -->
 <path d="M150,230 L170,470" stroke="{STEEL_D}" stroke-width="14" stroke-linecap="round"/>
 <path d="M150,230 L215,222" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>
 <rect x="80" y="250" width="70" height="210" rx="14" fill="{TEAL}"/>
 <!-- 座墊、扶手 -->
 <rect x="-60" y="450" width="230" height="40" rx="12" fill="{TEAL}"/>
 <path d="M-40,380 L150,380" stroke="{STEEL_D}" stroke-width="14" stroke-linecap="round"/>
 <path d="M-30,380 L-30,450" stroke="{STEEL_D}" stroke-width="10"/>
 <!-- 大輪 -->
 <circle cx="110" cy="530" r="110" fill="none" stroke="{INK}" stroke-width="16"/>
 <circle cx="110" cy="530" r="92" fill="none" stroke="{STEEL}" stroke-width="5"/>
 <circle cx="110" cy="530" r="12" fill="{INK}"/>
 <!-- 前腳架、小前輪 -->
 <path d="M-50,490 L-80,600" stroke="{STEEL_D}" stroke-width="12" stroke-linecap="round"/>
 <circle cx="-80" cy="616" r="24" fill="{INK}"/>
 <!-- 踏板拉起（立起來） -->
 <path d="M-58,500 L-110,560" stroke="{STEEL_D}" stroke-width="10" stroke-linecap="round"/>
 <rect x="-122" y="482" width="14" height="80" rx="4" fill="{INK}"/>
 <!-- 煞車桿：扳到固定位置，壓住大輪 -->
 <path d="M10,470 L-10,412" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>
 <circle cx="-10" cy="410" r="12" fill="{RED}"/>
 <rect x="2" y="452" width="16" height="30" rx="4" fill="{RED}"/>
</g>
{label(553, 412, "煞車扳下：固定輪子", 160, 300, "start")}
{label(436, 515, "踏板拉起", 160, 470, "start")}
<text x="830" y="160" class="sm">移位前先固定，</text>
<text x="830" y="196" class="sm">踏板拉起，病人才不會絆到</text>
"""
    return page("輪椅固定輪子、拉起踏板", b, "稽核題號 06・07")


def u07_fanfold():
    # 側視病床：床頭在左、床尾在右；被蓋一折一折疊到床尾
    zig = []
    x0, top, bot = 900, 300, 376
    for i in range(5):
        y = top + i * 16
        zig.append(f'<path d="M{x0},{y} L1110,{y} Q1124,{y + 8} 1110,{y + 16} L{x0},{y + 16} Q{x0 - 14},{y + 8} {x0},{y}z" '
                   f'fill="{"#A9CBEA" if i % 2 == 0 else "#C3DAF0"}" stroke="#7FA3CF" stroke-width="3"/>')
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
<!-- 病床側面 -->
<rect x="90" y="380" width="1050" height="60" rx="14" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="90" y="440" width="1050" height="24" fill="{STEEL}"/>
<rect x="60" y="250" width="28" height="390" rx="8" fill="{STEEL_D}"/>
<rect x="1142" y="320" width="28" height="320" rx="8" fill="{STEEL_D}"/>
<rect x="140" y="464" width="18" height="160" fill="{STEEL_D}"/><rect x="1070" y="464" width="18" height="160" fill="{STEEL_D}"/>
<circle cx="149" cy="628" r="16" fill="{INK}"/><circle cx="1079" cy="628" r="16" fill="{INK}"/>
<text x="74" y="236" class="sm" text-anchor="middle">床頭</text>
<text x="1156" y="306" class="sm" text-anchor="middle">床尾</text>
<!-- 枕頭 -->
<rect x="110" y="344" width="170" height="36" rx="16" fill="#FFFFFF" stroke="{STEEL}" stroke-width="3"/>
<!-- 疊好的被蓋 -->
{''.join(zig)}
<!-- 疊的方向 -->
<path d="M330,300 C500,230 700,230 860,300" fill="none" stroke="{TEAL}" stroke-width="6" stroke-dasharray="16 10" marker-end="url(#ar)"/>
<text x="600" y="220" class="lab" text-anchor="middle" style="fill:{TEAL}">從床頭往床尾，一折一折疊</text>
{label(1000, 296, "被蓋扇形疊至床尾", 820, 160, "end")}
{label(700, 378, "床面空出來，方便下床", 640, 560, "end")}
<text x="40" y="690" class="sm">側視圖：被蓋像扇子一樣來回折疊，堆在床尾</text>
"""
    return page("被蓋扇形疊至床尾", b, "稽核題號 08")
