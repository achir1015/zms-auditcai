"""單元 03 床上洗頭技術 教學圖。函式名稱＝圖名（uNN_xxx），回傳完整 SVG 字串。"""
from make_diagrams import *  # noqa: F401,F403

RUBBER = "#5E6E7A"; TOWEL = "#F6E7C8"; TOWEL_D = "#D2B98A"; TRAY = "#9AA5AE"; TRAY_D = "#5F6B74"; BLANKET = "#A9CBEA"; BLANKET_D = "#7FA3CF"


def u03_layers():
    # 剖面分解圖：床墊 → 橡皮中單 → 大毛巾 → 頭
    b = f"""
<!-- 床墊（床單） -->
<rect x="140" y="540" width="760" height="90" rx="14" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<text x="520" y="597" class="sm" text-anchor="middle" style="fill:{STEEL_D}">床單／床墊</text>
<!-- 第一層：橡皮中單（略為抬起，表示鋪的順序） -->
<rect x="170" y="470" width="700" height="18" rx="6" fill="{RUBBER}"/>
<!-- 第二層：大毛巾 -->
<rect x="190" y="388" width="660" height="34" rx="12" fill="{TOWEL}" stroke="{TOWEL_D}" stroke-width="3"/>
<path d="M200,405 H840" stroke="{TOWEL_D}" stroke-width="2" stroke-dasharray="4 8"/>
<!-- 頭（側面，灰髮，臉朝上） -->
<ellipse cx="520" cy="320" rx="110" ry="66" fill="{SKIN}"/>
<path d="M430,290 Q470,248 560,254 Q630,262 630,320 Q600,286 540,284 Q470,284 430,290z" fill="{HAIR}"/>
<path d="M630,320 Q634,372 560,384 Q600,350 630,320z" fill="{HAIR}"/>
<path d="M430,330 q-14,-14 -6,-30" stroke="{SKIN_D}" stroke-width="4" fill="none"/>
<!-- 疊放箭頭 -->
<path d="M900,430 V478" stroke="{TEAL}" stroke-width="4" stroke-dasharray="6 6"/>
<path d="M900,500 V540" stroke="{TEAL}" stroke-width="4" stroke-dasharray="6 6"/>
<!-- 右側標示 -->
<rect x="930" y="372" width="56" height="56" rx="28" fill="{TEAL}"/><text x="958" y="411" class="lab" text-anchor="middle" style="fill:#fff">2</text>
<text x="1000" y="398" class="lab">上層：大毛巾</text>
<text x="1000" y="432" class="sm">之後用來擦乾頭髮</text>
<rect x="930" y="452" width="56" height="56" rx="28" fill="{TEAL}"/><text x="958" y="491" class="lab" text-anchor="middle" style="fill:#fff">1</text>
<text x="1000" y="478" class="lab">下層：橡皮中單</text>
<text x="1000" y="512" class="sm">防水，先鋪</text>
<text x="140" y="150" class="lab">頭下鋪橡皮中單及大毛巾</text>
<text x="140" y="196" class="sm">以免弄濕病人衣服和床單</text>
<text x="140" y="680" class="sm">（側面剖面示意；兩層之間拉開是為了看清楚，實際平鋪在床上）</text>
"""
    return page("床上洗頭　頭下鋪兩層", b, "稽核題號 06")


def u03_slant():
    # 俯視圖：床頭在左；病人斜躺，頭移近床緣（上方那條床緣），洗頭槽置於頭下並伸出床緣
    b = f"""
<!-- 床（俯視） -->
<rect x="100" y="320" width="960" height="330" rx="24" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="5"/>
<text x="120" y="630" class="sm" style="fill:{STEEL_D}">床頭（搖平、移去枕頭）</text>
<text x="1040" y="630" class="sm" style="fill:{STEEL_D}" text-anchor="end">床尾</text>
<!-- 床緣 -->
<line x1="100" y1="320" x2="1060" y2="320" stroke="{RED}" stroke-width="4" stroke-dasharray="12 10"/>
<text x="1040" y="306" class="sm" text-anchor="end" style="fill:{RED}">床緣</text>
<!-- 身體斜躺：被子蓋好 -->
<path d="M345,420 L900,575" stroke="{BLANKET_D}" stroke-width="150" stroke-linecap="round"/>
<path d="M345,420 L900,575" stroke="{BLANKET}" stroke-width="142" stroke-linecap="round"/>
<path d="M345,420 L470,455" stroke="url(#stripe)" stroke-width="142" stroke-linecap="round"/>
<path d="M470,455 L900,575" stroke="{BLANKET}" stroke-width="142"/>
<line x1="490" y1="388" x2="452" y2="522" stroke="{BLANKET_D}" stroke-width="6"/>
<!-- 斜躺方向 -->

<!-- 洗頭槽：放在頭下，一端伸出床緣 -->
<path d="M230,380 L230,190 Q230,160 260,160 L420,160 Q450,160 450,190 L450,380 L370,380 Q340,346 310,380z" fill="{TRAY}" stroke="{TRAY_D}" stroke-width="4"/>
<path d="M250,362 L250,200 Q250,180 270,180 L410,180 Q430,180 430,200 L430,362" fill="none" stroke="#C4CCD2" stroke-width="3"/>
<!-- 排水口與污水桶（在床外地上） -->
<rect x="322" y="132" width="36" height="34" rx="6" fill="{TRAY_D}"/>
<path d="M340,134 C340,110 250,100 196,120" stroke="{TRAY_D}" stroke-width="12" fill="none" stroke-linecap="round"/>
<circle cx="160" cy="150" r="56" fill="#3E7CC0" stroke="#255A93" stroke-width="4"/>
<circle cx="160" cy="150" r="42" fill="#2C639F"/>
<!-- 頭（頂部朝床緣）與頸部 -->
<ellipse cx="340" cy="290" rx="66" ry="74" fill="{SKIN}"/>
<path d="M276,280 Q280,216 340,214 Q400,216 404,280 Q384,246 340,244 Q296,246 276,280z" fill="{HAIR}"/>
<rect x="318" y="350" width="44" height="40" fill="{SKIN}"/>
<rect x="306" y="366" width="68" height="20" rx="8" fill="#F2A7B5"/>
{label(345, 372, "頸部靠放洗頭槽凹處", 620, 240, "start")}
{label(398, 250, "頭盡量移近床緣", 620, 150, "start")}
{label(160, 196, "污水桶", 60, 270, "start", "sm")}
<text x="690" y="522" class="lab" text-anchor="middle" transform="rotate(15.6 690 512)">協助病人斜躺</text>
<text x="100" y="700" class="sm">從上往下看：洗頭槽置於頭下，排水口伸出床緣，下接污水桶</text>
"""
    return page("床上洗頭　斜躺與洗頭槽位置", b, "稽核題號 07")


def u03_tray():
    # 側面示意：床緣以紅色虛線標出；洗頭槽在頭下、伸出床緣；排水口在床外，排水管接地上污水桶
    b = f"""
<!-- 地板 -->
<rect x="0" y="650" width="1280" height="70" fill="#E7DDCB"/>
<!-- 病床（側面） -->
<rect x="50" y="400" width="770" height="70" rx="14" fill="#F4F7F9" stroke="{STEEL_D}" stroke-width="4"/>
<rect x="50" y="470" width="770" height="24" fill="{STEEL}"/>
<rect x="100" y="494" width="18" height="140" fill="{STEEL_D}"/><rect x="760" y="494" width="18" height="140" fill="{STEEL_D}"/>
<circle cx="109" cy="638" r="15" fill="{INK}"/><circle cx="769" cy="638" r="15" fill="{INK}"/>
<!-- 頭下兩層：橡皮中單＋大毛巾 -->
<rect x="520" y="388" width="300" height="12" fill="{RUBBER}"/>
<rect x="520" y="376" width="300" height="12" fill="{TOWEL}" stroke="{TOWEL_D}" stroke-width="2"/>
<!-- 病人平躺（被子蓋好），身體 -->
<path d="M80,400 Q76,300 190,288 L600,290 Q640,292 640,330 L640,376 L80,376z" fill="{BLANKET}" stroke="{BLANKET_D}" stroke-width="3"/>
<path d="M540,290 L620,292 Q644,296 644,330 L644,376 L540,376z" fill="url(#stripe)" stroke="{BLANKET_D}" stroke-width="3"/>
<path d="M540,286 Q520,330 540,376" stroke="{BLANKET_D}" stroke-width="6" fill="none"/>
<!-- 洗頭槽：底部放在床上，右半段伸出床沿 -->
<path d="M650,376 L650,316 Q650,300 664,300 L676,300 Q690,336 716,336 Q742,336 752,300 L1010,300 Q1030,300 1030,318 L1030,376z"
      fill="{TRAY}" stroke="{TRAY_D}" stroke-width="4"/>
<path d="M770,312 L1012,312 L1012,364 L770,364z" fill="#B7C0C7"/>
<!-- 排水口：在床沿外側，往下 -->
<rect x="984" y="376" width="34" height="30" fill="{TRAY_D}"/>
<!-- 頸部（小毛巾）＋頭 -->
<rect x="640" y="306" width="110" height="34" rx="14" fill="{SKIN}"/>
<rect x="660" y="300" width="34" height="42" rx="10" fill="#F2A7B5"/>
<g transform="translate(34 0)"><ellipse cx="800" cy="296" rx="92" ry="64" fill="{SKIN}"/>
<path d="M800,232 Q890,236 892,300 Q888,346 830,356 Q870,320 862,290 Q850,252 800,232z" fill="{HAIR}"/></g>
<path d="M786,236 q-10,-20 6,-28" stroke="{SKIN_D}" stroke-width="5" fill="none" stroke-linecap="round"/>
<!-- 排水管 → 地上的污水桶 -->
<path d="M1001,404 C1004,470 1060,500 1066,560" fill="none" stroke="{TRAY_D}" stroke-width="14" stroke-linecap="round"/>
<path d="M990,560 L1140,560 L1124,690 L1006,690z" fill="#3E7CC0" stroke="#255A93" stroke-width="4"/>
<ellipse cx="1065" cy="560" rx="75" ry="14" fill="#2C639F"/>
<!-- 床沿虛線 -->
<line x1="820" y1="380" x2="820" y2="660" stroke="{RED}" stroke-width="4" stroke-dasharray="12 10"/>
<text x="834" y="560" class="lab" style="fill:{RED}">床沿</text>
{label(1001, 404, "排水口超出床沿", 1250, 210, "end")}
{label(1070, 610, "下接污水桶", 1250, 500, "end")}
{label(686, 326, "頸部靠在洗頭槽凹處", 360, 210, "start")}
{label(600, 394, "頭下：橡皮中單＋大毛巾", 260, 570, "start")}
<text x="50" y="125" class="sm">病人斜躺，頭盡量移近床緣；床頭搖平、移去枕頭（側面示意）</text>
"""
    return page("床上洗頭　洗頭槽與污水桶", b, "稽核題號 07・08")
