#!/usr/bin/env python3
"""把受贈人名字補進 LK888 整張設計好的感謝狀（cert-full-<版>.png），其他字都是 LK888 畫的。
用法: python3 name_on_full.py --v 2 --name 吳大樹 --title 先生 --out x.jpg"""
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SONG = "/System/Library/Fonts/Supplemental/Songti.ttc"
# 版: (名字中心 y [1024x1536 座標], 字級, 字色, 光暈色或 None)
V = {"1": (596, 60, (240, 246, 255), (6, 30, 90)),
     "2": (588, 36, (16, 52, 150), (255, 255, 255)),
     "3": (520, 56, (255, 255, 255), (20, 60, 150))}
a = argparse.ArgumentParser(); a.add_argument("--v", required=True, choices=V)
a.add_argument("--name", required=True); a.add_argument("--title", default=""); a.add_argument("--out", required=True)
o = a.parse_args(); y, sz, col, glow = V[o.v]; S = 2
im = Image.open(f"cert-full-{o.v}.png").convert("RGBA").resize((2048, 3072), Image.LANCZOS)
t = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(t)
f = ImageFont.truetype(SONG, sz * S, index=2); sp = 12 * S
text = o.name + (" " + o.title if o.title else "")
w = sum(d.textlength(c, font=f) for c in text) + sp * (len(text) - 1); x = 1024 - w / 2
top = y * S - sz * S * 0.62
for c in text:
    d.text((x, top), c, font=f, fill=col + (255,), stroke_width=int(1.6 * S), stroke_fill=col + (255,)); x += d.textlength(c, font=f) + sp
if glow:
    g = Image.new("RGBA", im.size, glow + (0,)); g.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(9 * S)))
    im = Image.alpha_composite(im, g)
im = Image.alpha_composite(im, t).convert("RGB"); im.save(o.out, quality=93); print("OK", o.out)
