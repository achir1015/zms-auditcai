"""單元 17 協助病人下床：教學圖。病人＝張阿嬤（灰髮低髻、白底藍點病人服＋薰衣草色毛衣），健側在右、患側在左。"""
from make_diagrams import *  # noqa: F401,F403

LAV = "#B9A7D6"; LAV_D = "#8C78B0"; NAVY = "#2E3E5C"; ORANGE = "#E8893A"
HX, HY = 600, 430


def u17_headup():
    ang = 72
    b = f"""
<rect x="0" y="660" width="1280" height="60" fill="#E7DDCB"/>
<g transform="translate(60,110) scale(.84)">
<rect x="{HX - 20}" y="{HY}" width="440" height="60" rx="12" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="160" y="{HY + 60}" width="860" height="24" fill="{STEEL}"/>
<rect x="200" y="{HY + 84}" width="18" height="150" fill="{STEEL_D}"/><rect x="960" y="{HY + 84}" width="18" height="150" fill="{STEEL_D}"/>
<circle cx="209" cy="{HY + 234}" r="16" fill="{INK}"/><circle cx="969" cy="{HY + 234}" r="16" fill="{INK}"/>
<!-- 原本平放的背板（虛線） -->
<rect x="{HX - 400}" y="{HY}" width="400" height="60" rx="12" fill="none" stroke="{STEEL_D}" stroke-width="3" stroke-dasharray="12 8"/>
<!-- 腿＋被子 -->
<path d="M{HX},{HY} L{HX},{HY - 70} Q{HX + 120},{HY - 80} 920,{HY - 52} Q980,{HY - 50} 980,{HY} z" fill="#A9CBEA" stroke="#7FA3CF" stroke-width="3"/>
<g transform="translate({HX},{HY + 60}) rotate({ang}) translate(0,-60)">
 <rect x="-400" y="0" width="400" height="60" rx="12" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
 <rect x="-330" y="-40" width="300" height="42" rx="20" fill="#FFFFFF" stroke="#AFC0CC" stroke-width="4"/>
 <g transform="translate(0,-34)">
  <path d="M0,0 L-40,-6 L-300,-12 Q-312,-50 -300,-96 L-40,-104 Q10,-96 30,-70 z" fill="{LAV}" stroke="{LAV_D}" stroke-width="3"/>
  <path d="M-300,-60 L-60,-66 L-40,-104 L-300,-96z" fill="url(#gown)" opacity=".9"/>
  <rect x="-330" y="-82" width="40" height="44" rx="14" fill="{SKIN}"/>
  <circle cx="-372" cy="-62" r="52" fill="{SKIN}"/>
  <path d="M-372,-10 A52,52 0 0 1 -424,-62 A52,52 0 0 1 -380,-114 Q-410,-80 -372,-10 z" fill="{HAIR}"/>
  <circle cx="-372" cy="-2" r="20" fill="{HAIR}"/>
  <circle cx="-372" cy="-100" r="5" fill="{INK}"/>
  <path d="M-262,-100 Q-180,-128 -90,-112 Q-60,-108 -56,-92 Q-60,-80 -90,-86 Q-170,-96 -250,-78 z" fill="{LAV}" stroke="{LAV_D}" stroke-width="3"/>
  <ellipse cx="-50" cy="-94" rx="16" ry="12" fill="{SKIN}"/>
 </g>
</g>
<!-- 抬高方向 -->
<path d="M260,420 A340,340 0 0 1 470,150" fill="none" stroke="{RED}" stroke-width="6" marker-end="url(#ar)"/>
</g>
<text x="80" y="300" class="lab" style="fill:{RED}">床頭抬高</text>
<text x="1240" y="170" class="lab" text-anchor="end">使病人呈坐姿</text>
<text x="1240" y="215" class="sm" text-anchor="end">慢慢搖高，讓身體適應</text>
<text x="1240" y="250" class="sm" text-anchor="end">觀察是否有頭暈，若無才可下床</text>
"""
    return page("下床前　先將床頭抬高", b, "稽核題號 05・06")


def _bag(x, y, s=1.0):
    return f"""
<g transform="translate({x},{y}) scale({s})">
 <path d="M-10,0 Q0,-14 10,0" fill="none" stroke="{STEEL_D}" stroke-width="5"/>
 <path d="M-70,10 L70,10 Q80,10 80,22 L80,170 Q80,190 60,190 L-60,190 Q-80,190 -80,170 L-80,22 Q-80,10 -70,10z" fill="#F4FAFD" stroke="#9FB7C8" stroke-width="4"/>
 <path d="M-76,110 L76,110 L76,170 Q76,186 58,186 L-58,186 Q-76,186 -76,170z" fill="#F3D36B" opacity=".85"/>
 <path d="M50,40 H70 M56,70 H70 M50,100 H70 M56,130 H70 M50,160 H70" stroke="#7F98AA" stroke-width="3"/>
</g>"""


def u17_bag_waist():
    """從床尾看過去：病人坐在下床側床緣，雙腳著地；尿袋掛在床邊、低於腰部"""
    waist = 330
    b = f"""
<rect x="0" y="640" width="1280" height="80" fill="#E7DDCB"/>
<!-- 床（床尾方向看的斷面） -->
<rect x="150" y="430" width="520" height="70" rx="14" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="170" y="500" width="480" height="24" fill="{STEEL}"/>
<rect x="190" y="524" width="18" height="100" fill="{STEEL_D}"/><rect x="612" y="524" width="18" height="100" fill="{STEEL_D}"/>
<circle cx="199" cy="628" r="14" fill="{INK}"/><circle cx="621" cy="628" r="14" fill="{INK}"/>
<!-- 病人側坐在右側床緣（側面），雙腳著地 -->
<path d="M520,430 L520,260 Q520,220 560,220 L600,220 Q640,220 640,260 L640,430z" fill="{LAV}" stroke="{LAV_D}" stroke-width="3"/>
<path d="M560,222 L600,222 L600,430 L560,430z" fill="url(#gown)"/>
<rect x="520" y="400" width="210" height="50" rx="22" fill="url(#gown)" stroke="#8DB6D9" stroke-width="3"/>
<rect x="690" y="420" width="44" height="200" rx="18" fill="url(#gown)" stroke="#8DB6D9" stroke-width="3"/>
<path d="M684,616 L770,616 Q780,640 770,640 L684,640z" fill="#7A8792"/>
<rect x="566" y="170" width="34" height="56" rx="12" fill="{SKIN}"/>
<circle cx="584" cy="140" r="50" fill="{SKIN}"/>
<path d="M534,140 A50,50 0 0 1 626,116 Q590,104 566,128 Q552,150 560,184 Q536,168 534,140z" fill="{HAIR}"/>
<circle cx="536" cy="150" r="18" fill="{HAIR}"/>
<circle cx="616" cy="132" r="5" fill="{INK}"/>
<path d="M600,250 Q640,330 690,390" fill="none" stroke="{LAV_D}" stroke-width="34" stroke-linecap="round"/>
<path d="M600,250 Q640,330 690,390" fill="none" stroke="{LAV}" stroke-width="28" stroke-linecap="round"/>
<circle cx="694" cy="398" r="16" fill="{SKIN}"/>
<!-- 腰部高度線 -->
<line x1="80" y1="{waist}" x2="1240" y2="{waist}" stroke="{TEAL}" stroke-width="4" stroke-dasharray="14 10"/>
<text x="1240" y="{waist - 14}" class="sm" text-anchor="end" style="fill:{TEAL};font-weight:800">腰部高度</text>
<!-- 尿管：順順往下，留一點活動長度，不打結 -->
<path d="M612,440 C640,470 660,500 640,520 C620,540 580,520 560,528" fill="none" stroke="#E9DFA8" stroke-width="12" stroke-linecap="round"/>
<path d="M612,440 C640,470 660,500 640,520 C620,540 580,520 560,528" fill="none" stroke="#C9B85E" stroke-width="3"/>
<!-- 尿袋：低於腰部（掛在膝蓋高度的床邊／點滴架掛鉤） -->
{_bag(520, 524, 0.55)}
<line x1="440" y1="{waist + 8}" x2="440" y2="560" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>
<text x="160" y="390" class="lab" style="fill:{RED}">尿袋置於腰部以下</text>
<text x="860" y="470" class="sm">管路固定、保持通暢</text>
<text x="860" y="505" class="sm">不扭曲，留適當活動長度</text>
<text x="60" y="140" class="sm">先將身體挪向下床側的床緣，再坐起</text>
"""
    return page("下床時　尿袋置於腰部以下", b, "稽核題號 08・09")


def _fig(cx, top, shirt, pants, bun=False, vest=False):
    """正面站姿（不含手臂），回傳 (身體, 頭)，頭另外畫以便壓住繞肩的手臂"""
    body = f"""
<path d="M{cx - 80},{top + 125} Q{cx},{top + 108} {cx + 80},{top + 125} L{cx + 84},{top + 310} L{cx - 84},{top + 310}z" fill="{shirt}" stroke="#55657A" stroke-width="3"/>
{f'<path d="M{cx - 80},{top + 125} L{cx - 30},{top + 122} L{cx - 22},{top + 310} L{cx - 84},{top + 310}z M{cx + 80},{top + 125} L{cx + 30},{top + 122} L{cx + 22},{top + 310} L{cx + 84},{top + 310}z" fill="{ORANGE}" stroke="#B9652A" stroke-width="3"/>' if vest else ''}
<path d="M{cx - 82},{top + 306} L{cx + 82},{top + 306} L{cx + 76},{top + 560} L{cx + 12},{top + 560} L{cx},{top + 340} L{cx - 12},{top + 560} L{cx - 76},{top + 560}z" fill="{pants}" stroke="#55657A" stroke-width="3"/>
<rect x="{cx - 82}" y="{top + 556}" width="70" height="22" rx="10" fill="#6E7C88"/><rect x="{cx + 12}" y="{top + 556}" width="70" height="22" rx="10" fill="#6E7C88"/>"""
    hair = (f'<circle cx="{cx}" cy="{top + 6}" r="22" fill="{HAIR}"/>' if bun else '')
    hcol = HAIR if bun else "#3B3530"
    head = f"""
{hair}
<rect x="{cx - 18}" y="{top + 90}" width="36" height="34" fill="{SKIN}"/>
<circle cx="{cx}" cy="{top + 54}" r="46" fill="{SKIN}"/>
<path d="M{cx - 46},{top + 50} Q{cx - 40},{top + 4} {cx},{top + 4} Q{cx + 40},{top + 4} {cx + 46},{top + 50} Q{cx + 30},{top + 24} {cx},{top + 26} Q{cx - 30},{top + 24} {cx - 46},{top + 50}z" fill="{hcol}"/>
<path d="M{cx - 20},{top + 58} q6,5 12,0 M{cx + 8},{top + 58} q6,5 12,0" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M{cx - 12},{top + 78} q12,8 24,0" stroke="#B55A4C" stroke-width="3" fill="none" stroke-linecap="round"/>"""
    return body, head


def u17_walk():
    """正面看：照服員在病人健側（病人的右側＝畫面左邊）"""
    C, P, top = 520, 790, 110
    cb, ch = _fig(C, top, NAVY, NAVY, vest=True)
    pb, ph = _fig(P, top, LAV, "url(#gown)", bun=True)
    sy = top + 132          # 肩膀高度
    wy = top + 290          # 腰部高度
    b = f"""
<rect x="0" y="690" width="1280" height="30" fill="#E7DDCB"/>
<!-- 照服員靠近病人的那隻手：繞到病人背後（先畫，被病人身體擋住） -->
<path d="M{C + 76},{sy + 6} Q{C + 120},{sy + 110} {P - 40},{wy - 10}" fill="none" stroke="{NAVY}" stroke-width="30" stroke-linecap="round"/>
{pb}
<!-- 病人胸前的病人服（毛衣敞開） -->
<path d="M{P - 30},{top + 122} L{P + 30},{top + 122} L{P + 24},{top + 306} L{P - 24},{top + 306}z" fill="url(#gown)"/>
{cb}
<!-- 病人患側（左手，畫面右邊）自然下垂 -->
<path d="M{P + 78},{sy} Q{P + 104},{sy + 100} {P + 104},{sy + 190}" fill="none" stroke="{LAV_D}" stroke-width="34" stroke-linecap="round"/>
<path d="M{P + 78},{sy} Q{P + 104},{sy + 100} {P + 104},{sy + 190}" fill="none" stroke="{LAV}" stroke-width="28" stroke-linecap="round"/>
<circle cx="{P + 104}" cy="{sy + 208}" r="16" fill="{SKIN}"/>
<!-- 照服員的手從背後繞到病人腰的另一側 -->
<path d="M{P - 40},{wy - 4} L{P + 60},{wy - 4}" stroke="{NAVY}" stroke-width="4" stroke-dasharray="8 8" opacity=".6"/>
<ellipse cx="{P + 70}" cy="{wy - 6}" rx="20" ry="16" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>
<!-- 病人健側（右手）圍住照服員的肩：從病人右肩越過照服員肩後，到照服員另一側肩膀 -->
<path d="M{P - 78},{sy} Q{(P + C) / 2},{sy - 40} {C - 40},{sy - 22} Q{C - 80},{sy - 14} {C - 92},{sy + 24}" fill="none" stroke="{LAV_D}" stroke-width="34" stroke-linecap="round"/>
<path d="M{P - 78},{sy} Q{(P + C) / 2},{sy - 40} {C - 40},{sy - 22} Q{C - 80},{sy - 14} {C - 92},{sy + 24}" fill="none" stroke="{LAV}" stroke-width="28" stroke-linecap="round"/>
{ch}
{ph}
<!-- 照服員遠側的手往上握住病人的手（在照服員肩前） -->
<path d="M{C - 78},{sy + 6} Q{C - 120},{sy + 110} {C - 100},{sy + 120} Q{C - 96},{sy + 80} {C - 94},{sy + 48}" fill="none" stroke="{NAVY}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="{C - 94}" cy="{sy + 40}" r="17" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>
<circle cx="{C - 90}" cy="{sy + 50}" r="17" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>
<!-- 標示 -->
<text x="{C - 130}" y="{top + 540}" class="lab" text-anchor="end">照服員</text>
<text x="{P + 130}" y="{top + 540}" class="lab">病人</text>
<text x="{P - 46}" y="{top + 470}" class="sm" text-anchor="middle" style="fill:{TEAL};font-weight:800">健側</text>
<text x="{P + 46}" y="{top + 470}" class="sm" text-anchor="middle" style="fill:#7A8792;font-weight:800">患側</text>
{label((P + C) / 2 + 20, sy - 24, "健側手臂圍住照服員的肩", 1240, 150, "end")}
{label(C - 104, sy + 56, "握住照服員的手", 360, 470, "end")}
{label(P + 74, wy - 6, "照服員另一手圍住病人的腰", 1240, 330, "end")}
<text x="40" y="150" class="lab" style="fill:{TEAL}">照服員站在</text>
<text x="40" y="192" class="lab" style="fill:{TEAL}">病人健側</text>
"""
    return page("協助走動　站在健側的姿勢", b, "稽核題號 10")
