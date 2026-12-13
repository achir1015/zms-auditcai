"""單元 14 保護性約束：時間規定教學圖（只照原稿：緊急時 1 小時內醫囑、24 小時內同意書；每 30 分鐘～1 小時觀察並記錄）。"""
from make_diagrams import *  # noqa: F401,F403


def _doc(x, y, title, color):
    """小文件圖示（醫囑單／同意書）"""
    return f"""
<g transform="translate({x},{y})">
 <path d="M-46,-60 L26,-60 L46,-40 L46,60 L-46,60z" fill="#FFFFFF" stroke="{color}" stroke-width="5"/>
 <path d="M26,-60 L26,-40 L46,-40" fill="none" stroke="{color}" stroke-width="4"/>
 <path d="M-30,-30 H24 M-30,-8 H30 M-30,14 H30 M-30,36 H6" stroke="#C5CED5" stroke-width="5" stroke-linecap="round"/>
 <text y="98" class="sm" text-anchor="middle" style="font-weight:800;fill:{color}">{title}</text>
</g>"""


def u14_emergency():
    y = 330
    b = f"""
<text x="640" y="140" class="lab" text-anchor="middle">情況緊急時：先保護病人，再於時限內補齊</text>
<!-- 時間軸 -->
<line x1="140" y1="{y}" x2="1150" y2="{y}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
<path d="M1150,{y - 18} L1182,{y} L1150,{y + 18}z" fill="{INK}"/>
<!-- 軸中斷記號（不按比例） -->
<path d="M720,{y - 26} l-16,52 M744,{y - 26} l-16,52" stroke="{BG}" stroke-width="14"/>
<path d="M720,{y - 26} l-16,52 M744,{y - 26} l-16,52" stroke="{INK}" stroke-width="4"/>
<!-- 0：開始約束 -->
<circle cx="170" cy="{y}" r="26" fill="{AMBER}" stroke="{INK}" stroke-width="4"/>
<text x="170" y="{y - 50}" class="lab" text-anchor="middle">緊急約束</text>
<!-- 1 小時 -->
<circle cx="470" cy="{y}" r="26" fill="{TEAL}" stroke="{INK}" stroke-width="4"/>
<text x="470" y="{y - 50}" class="lab" text-anchor="middle" style="fill:{TEAL}">1 小時內</text>
<text x="170" y="{y + 70}" class="sm" text-anchor="middle">從這裡起算</text>
{_doc(470, y + 170, "醫師口頭或書面醫囑", TEAL)}
<!-- 24 小時 -->
<circle cx="980" cy="{y}" r="26" fill="{RED}" stroke="{INK}" stroke-width="4"/>
<text x="980" y="{y - 50}" class="lab" text-anchor="middle" style="fill:{RED}">24 小時內</text>
{_doc(980, y + 170, "病人或家屬的同意書", RED)}
<text x="1240" y="700" class="sm" text-anchor="end" style="fill:#7A8792">時間軸不按比例</text>
"""
    return page("保護性約束　緊急時的時限", b, "稽核題號 04・05・06")


def u14_observe():
    y = 360
    xs = [150, 450, 750, 1050]
    icons = ""
    for i, x in enumerate(xs):
        icons += f"""
<circle cx="{x}" cy="{y}" r="24" fill="{TEAL}" stroke="{INK}" stroke-width="4"/>
<g transform="translate({x},{y - 110})">
 <rect x="-62" y="-50" width="124" height="96" rx="18" fill="#FFFFFF" stroke="{TEAL}" stroke-width="4"/>
 <path d="M-46,-12 Q-22,-38 0,-38 Q22,-38 46,-12 Q22,14 0,14 Q-22,14 -46,-12z" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>
 <circle cx="0" cy="-12" r="12" fill="{INK}"/>
 <text y="34" class="sm" text-anchor="middle" style="font-size:20px">觀察＋記錄</text>
</g>"""
    brackets = ""
    for a, c in zip(xs, xs[1:]):
        brackets += (f'<path d="M{a + 30},{y + 40} Q{(a + c) / 2},{y + 96} {c - 30},{y + 40}" fill="none" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>'
                     f'<text x="{(a + c) / 2}" y="{y + 130}" class="sm" text-anchor="middle" style="fill:{RED};font-weight:800">30 分鐘～1 小時</text>')
    b = f"""
<line x1="100" y1="{y}" x2="1170" y2="{y}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
<path d="M1170,{y - 18} L1202,{y} L1170,{y + 18}z" fill="{INK}"/>
{icons}
{brackets}
<text x="640" y="610" class="lab" text-anchor="middle">每 30 分鐘～1 小時需密切觀察約束病人並記錄</text>
<text x="640" y="660" class="sm" text-anchor="middle">發現約束部位血循異常（或無人陪伴時），即時向護理人員報告，並列入交班</text>
"""
    return page("保護性約束　定時觀察並記錄", b, "稽核題號 08・09")
