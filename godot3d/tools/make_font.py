"""把 tools/fonts/NotoSansTC-VF.ttf 依「全部單元劇本＋播放器程式裡用到的字」做子集，縮小網頁版 .pck。

單元內容改了或新增單元後重跑一次：  python godot3d/tools/make_font.py
需要 fontTools（pip install fonttools）。
"""
import glob
import os
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
APP = os.path.dirname(PROJ)
SRC = os.path.join(APP, "tools", "fonts", "NotoSansTC-VF.ttf")
OUT = os.path.join(PROJ, "fonts", "NotoSansTC-sub.ttf")

chars = set()
for f in glob.glob(os.path.join(APP, "assets", "units", "*.json")):
    chars.update(open(f, encoding="utf-8").read())
for f in glob.glob(os.path.join(PROJ, "scripts", "*.gd")):
    chars.update(open(f, encoding="utf-8").read())
chars.update(chr(c) for c in range(0x20, 0x7F))
chars.update("，。、！？；：「」『』（）—…・／　○×✓✗▶■●◆★☆←→↑↓％＋－０１２３４５６７８９")
chars = {c for c in chars if ord(c) >= 0x20}

font = TTFont(SRC)
cmap = font.getBestCmap()
missing = sorted(c for c in chars if ord(c) not in cmap and ord(c) > 0x7F)
if missing:
    print("字型裡沒有的字：", "".join(missing))

opts = subset.Options()
opts.layout_features = ["*"]
opts.name_IDs = ["*"]
opts.notdef_outline = True
opts.drop_tables += ["DSIG"]
sub = subset.Subsetter(opts)
sub.populate(text="".join(chars))
sub.subset(font)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
font.save(OUT)
print("字數", len(chars), "→", OUT, os.path.getsize(OUT) // 1024, "KB")
