"""單元 12 餵食：教學圖。函式名稱＝圖名（uNN_xxx），回傳完整 SVG 字串。"""
from make_diagrams import *  # noqa: F401,F403

HX, HY = 600, 430   # 床頭折點（背板轉軸）


def _bed(angle, towel=False, legs_to=980, back=420, floor=True):
    """側面病床：床頭在左，背板以 angle 度抬起；病人（條紋睡衣、灰髮）靠在背板上，腿伸向床尾。"""
    # 床架
    s = ('<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>' if floor else '') + f"""
<rect x="{HX - 20}" y="{HY}" width="{legs_to - HX + 60}" height="60" rx="12" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="160" y="{HY + 60}" width="{legs_to - 120}" height="24" fill="{STEEL}"/>
<rect x="200" y="{HY + 84}" width="18" height="150" fill="{STEEL_D}"/><rect x="{legs_to - 20}" y="{HY + 84}" width="18" height="150" fill="{STEEL_D}"/>
<circle cx="209" cy="{HY + 234}" r="16" fill="{INK}"/><circle cx="{legs_to - 11}" cy="{HY + 234}" r="16" fill="{INK}"/>
<!-- 腿＋被子 -->
<path d="M{HX},{HY} L{HX},{HY - 70} Q{HX + 120},{HY - 80} {legs_to - 60},{HY - 52} Q{legs_to},{HY - 50} {legs_to},{HY} z" fill="#A9CBEA" stroke="#7FA3CF" stroke-width="3"/>
<!-- 背板（可抬起），病人靠在上面 -->
<g transform="translate({HX},{HY + 60}) rotate({angle}) translate(0,-60)">
 <rect x="-{back}" y="0" width="{back}" height="60" rx="12" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
 <rect x="-330" y="-40" width="300" height="42" rx="20" fill="#FFFFFF" stroke="#AFC0CC" stroke-width="4"/>
 <g transform="translate(0,-34)">
 <path d="M0,0 L-40,-6 L-300,-12 Q-312,-50 -300,-96 L-40,-104 Q10,-96 30,-70 z" fill="url(#stripe)" stroke="#5F82AE" stroke-width="3"/>
 <rect x="-330" y="-82" width="40" height="44" rx="14" fill="{SKIN}"/>
 <circle cx="-372" cy="-62" r="52" fill="{SKIN}"/>
 <path d="M-372,-10 A52,52 0 0 1 -424,-62 A52,52 0 0 1 -380,-114 Q-410,-80 -372,-10 z" fill="{HAIR}"/>
 <path d="M-424,-62 A52,52 0 0 1 -330,-104 Q-380,-90 -424,-62z" fill="{HAIR}"/>
 <circle cx="-372" cy="-100" r="5" fill="{INK}"/>
 <path d="M-352,-112 q6,14 -2,18" stroke="{SKIN_D}" stroke-width="4" fill="none"/>
 <path d="M-262,-100 Q-180,-128 -90,-112 Q-60,-108 -56,-92 Q-60,-80 -90,-86 Q-170,-96 -250,-78 z" fill="#B7CBE6" stroke="#5F82AE" stroke-width="3"/>
 <ellipse cx="-50" cy="-94" rx="16" ry="12" fill="{SKIN}"/>
 {'<path d="M-326,-86 L-180,-98 Q-158,-112 -174,-126 L-300,-120 Q-332,-106 -326,-86z" fill="#FFFFFF" stroke="#8FA6B6" stroke-width="5"/>' if towel else ''}
 </g>
</g>"""
    return s


def u12_sit_towel():
    b = ('<rect x="0" y="655" width="1280" height="65" fill="#E7DDCB"/><g transform="translate(60,190) scale(.72)">'
         + _bed(80, towel=True, back=360, floor=False) + f"""</g>
{label(522, 405, "背後墊好枕頭，坐穩", 110, 330, "start")}
{label(605, 345, "毛巾（餐巾）圍在胸前", 780, 250, "start")}
<text x="1240" y="610" class="sm" text-anchor="end">先調整成坐姿，再圍上毛巾，才開始餵食</text>
""")
    return page("餵食前　坐姿與胸前毛巾", b, "稽核題號 05・06")


def u12_temp():
    lo_y, hi_y = 470, 300          # 37.8 與 40.5 在溫度條上的位置
    b = f"""
<!-- 碗與粥 -->
<path d="M140,380 L560,380 Q550,560 350,580 Q150,560 140,380z" fill="#FFFFFF" stroke="#B9C7D1" stroke-width="5"/>
<ellipse cx="350" cy="380" rx="210" ry="34" fill="#F3E3C3" stroke="#B9C7D1" stroke-width="5"/>
<rect x="300" y="580" width="100" height="22" rx="8" fill="#E5ECF0"/>
<path d="M250,330 q-14,-26 0,-50 M330,320 q-14,-26 0,-50" stroke="#C9D2D8" stroke-width="5" fill="none" stroke-linecap="round"/>
<!-- 食物溫度計：插在粥裡 -->
<rect x="398" y="170" width="14" height="230" rx="6" fill="{STEEL}" stroke="{STEEL_D}" stroke-width="2" transform="rotate(14 405 400)"/>
<circle cx="440" cy="170" r="70" fill="#FFFFFF" stroke="{TEAL}" stroke-width="8"/>
<text x="440" y="186" text-anchor="middle" style="font-size:46px;font-weight:800;fill:{TEAL}">39℃</text>
<!-- 溫度條 -->
<g>
 <clipPath id="bar"><rect x="760" y="150" width="70" height="440" rx="35"/></clipPath>
 <g clip-path="url(#bar)">
 <rect x="760" y="150" width="70" height="{hi_y - 150}" fill="#F2B8A8"/>
 <rect x="760" y="{hi_y}" width="70" height="{lo_y - hi_y}" fill="#9ED6B8"/>
 <rect x="760" y="{lo_y}" width="70" height="{590 - lo_y}" fill="#B8D4EE"/>
 </g>
 <rect x="760" y="150" width="70" height="440" rx="35" fill="none" stroke="{STEEL_D}" stroke-width="3"/>
 <line x1="740" y1="{hi_y}" x2="850" y2="{hi_y}" stroke="{INK}" stroke-width="4"/>
 <line x1="740" y1="{lo_y}" x2="850" y2="{lo_y}" stroke="{INK}" stroke-width="4"/>
 <text x="730" y="{hi_y + 10}" class="lab" text-anchor="end">40.5℃</text>
 <text x="730" y="{lo_y + 10}" class="lab" text-anchor="end">37.8℃</text>
 <text x="870" y="{(hi_y + lo_y) // 2 - 6}" class="lab" style="fill:#2E7D57">適口溫度</text>
 <text x="870" y="{(hi_y + lo_y) // 2 + 30}" class="sm">37.8–40.5℃</text>
 <text x="870" y="215" class="sm" style="fill:{RED}">太燙：燙傷口腔</text>
 <text x="870" y="545" class="sm" style="fill:#3E6FA8">太冷：病人沒胃口</text>
</g>
<text x="140" y="660" class="sm">餵食前一定要測試食物溫度，不能憑感覺</text>
"""
    return page("餵食前　測試食物溫度", b, "稽核題號 07")


def u12_after30():
    import math
    a = 30
    ex, ey = HX - 300 * math.cos(math.radians(a)), HY - 300 * math.sin(math.radians(a))
    r = 150
    ax, ay = HX - r * math.cos(math.radians(a)), HY - r * math.sin(math.radians(a))
    b = _bed(a) + f"""
<!-- 角度：背板與水平線 -->
<line x1="{HX}" y1="{HY + 60}" x2="{HX - 470}" y2="{HY + 60}" stroke="{RED}" stroke-width="4" stroke-dasharray="12 10"/>
<path d="M{HX - r},{HY + 60} A{r},{r} 0 0 1 {ax:.1f},{ay + 60:.1f}" fill="none" stroke="{RED}" stroke-width="5"/>
<text x="{HX - r - 76}" y="{HY + 46}" style="font-size:44px;font-weight:800;fill:{RED}">30°</text>

<!-- 時鐘 20–30 分鐘 -->
<g transform="translate(1080,200)">
 <circle r="78" fill="#FFFFFF" stroke="{TEAL}" stroke-width="8"/>
 <path d="M0,0 L0,-78 A78,78 0 0 1 78,0 z" fill="{TEAL_L}"/>
 <path d="M0,0 L0,-78 A78,78 0 0 1 0,78 z" fill="{TEAL_L}" opacity=".55"/>
 <line x1="0" y1="0" x2="0" y2="-58" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
 <line x1="0" y1="0" x2="46" y2="24" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
 <circle r="7" fill="{INK}"/>
 <text y="130" class="lab" text-anchor="middle">20–30 分鐘</text>
</g>
<text x="760" y="140" class="sm" text-anchor="middle">餵食後維持坐姿</text>
<text x="760" y="174" class="sm" text-anchor="middle">或至少抬高床頭 30 度</text>
<text x="1240" y="620" class="lab" text-anchor="end" style="fill:{RED}">避免立刻平躺</text>
"""
    return page("餵食後　床頭至少抬高 30 度", b, "稽核題號 12")
