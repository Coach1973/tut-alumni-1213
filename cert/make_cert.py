#!/usr/bin/env python3
"""南應大校友會 12/13 感謝狀公版：底圖由 LK888 出（cert-bg-<版型>.png），文字由本程式疊上（中文不讓 AI 畫，避免錯字）。
用法: python3 make_cert.py --theme A --name "吳大樹" --title 先生 --kind web --out out.jpg
theme: A=皇家藍緞帶聖誕球 / B=藍色雪夜星空 / C=現代雪地松樹插畫
kind: web=協助製作大會專用網頁 / sponsor=贊助會員 / honor=榮譽會員 / vendor=贊助廠商
"""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).parent
S = 2  # 版面座標以 1024x1536 計，輸出 2048x3072
SONG = "/System/Library/Fonts/Supplemental/Songti.ttc"
SNELL = "/System/Library/Fonts/Supplemental/SnellRoundhand.ttc"
BODY = {
    "web":     ["感謝您熱心協助本會", "製作大會專用網頁", "特頒此狀　以表謝忱"],
    "sponsor": ["感謝您熱心支持本會", "成為本會贊助會員", "特頒此狀　以表謝忱"],
    "honor":   ["感謝您大力支持本會", "成為本會榮譽會員", "特頒此狀　以表謝忱"],
    "vendor":  ["感謝您熱心支持本會", "成為本次活動贊助廠商", "特頒此狀　以表謝忱"],
}
# 各版型：顏色＋每行 y（org, eng, title, line, name, body0, bodystep, org2, signer, date）＋標題大小
THEMES = {
    "A": dict(main=(11, 44, 120), deep=(6, 26, 80), accent=(30, 79, 191), line=(120, 160, 225), glow=None,
              y=[540, 578, 602, 722, 748, 862, 62, 1062, 1104, 1164], title=96, cx=512, cx2=448),
    "B": dict(main=(255, 255, 255), deep=(255, 255, 255), accent=(190, 225, 255), line=(190, 220, 255), glow=(4, 20, 70),
              y=[190, 236, 280, 432, 480, 600, 76, 900, 950, 1024], title=118, cx=512),
    "C": dict(main=(10, 42, 94), deep=(8, 34, 84), accent=(33, 86, 201), line=(120, 165, 230), glow=None,
              y=[330, 370, 400, 532, 560, 664, 72, 930, 976, 1046], title=110, cx=512),
}
def font(sz, idx=2, path=SONG): return ImageFont.truetype(path, int(sz * S), index=idx)
def spaced(d, cx, y, text, f, fill, sp=0.0):
    sp = int(sp * S); w = sum(d.textlength(c, font=f) for c in text) + sp * (len(text) - 1)
    x = cx - w / 2
    for c in text:
        d.text((x, y * S), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp
    return w
def main():
    a = argparse.ArgumentParser()
    a.add_argument("--theme", default="A", choices=THEMES)
    a.add_argument("--name", default="　　　　"); a.add_argument("--title", default="")
    a.add_argument("--kind", default="web", choices=BODY); a.add_argument("--out", required=True)
    o = a.parse_args(); t = THEMES[o.theme]
    im = Image.open(HERE / f"cert-bg-{o.theme}.png").convert("RGB").resize((1024 * S, 1536 * S), Image.LANCZOS)
    txt = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    cx = t["cx"] * S; Y = t["y"]
    spaced(d, cx, Y[0], "臺南市台南應用科技大學校友會", font(29), t["main"], 4)
    spaced(d, cx, Y[1], "Certificate of Appreciation", font(30, 0, SNELL), t["accent"])
    spaced(d, cx, Y[2], "感謝狀", font(t["title"], 1 if False else 2), t["deep"], 34)
    y = Y[3] * S
    d.line([(cx - 190 * S, y), (cx - 16 * S, y)], fill=t["line"], width=2 * S)
    d.line([(cx + 16 * S, y), (cx + 190 * S, y)], fill=t["line"], width=2 * S)
    r = 7 * S; d.polygon([(cx, y - r), (cx + r, y), (cx, y + r), (cx - r, y)], fill=t["accent"])
    name = o.name + (" " + o.title if o.title else "")
    nw = spaced(d, cx, Y[4], name, font(58), t["deep"], 10)
    d.line([(cx - nw / 2 - 30 * S, (Y[4] + 80) * S), (cx + nw / 2 + 30 * S, (Y[4] + 80) * S)], fill=t["line"], width=S)
    for i, line in enumerate(BODY[o.kind]):
        spaced(d, cx, Y[5] + i * Y[6], line, font(40, 7), t["main"], 6)
    cx = t.get("cx2", t["cx"]) * S  # 落款區（A 版避開右下獎章）
    spaced(d, cx, Y[7], "臺南市台南應用科技大學校友會", font(27, 7), t["main"], 4)
    spaced(d, cx, Y[8], "理事長候選人　陳佩君　敬贈", font(33), t["deep"], 5)
    spaced(d, cx, Y[9], "中華民國 115 年 12 月 13 日", font(27, 7), t["main"], 4)
    if t["glow"]:  # 深底版：字後面加柔和暗光暈，確保好讀
        sh = Image.new("RGBA", im.size, t["glow"] + (0,)); a_ = txt.split()[3].filter(ImageFilter.GaussianBlur(10 * S))
        sh.putalpha(a_.point(lambda v: min(255, v * 2)))
        im = Image.alpha_composite(im.convert("RGBA"), sh)
    im = Image.alpha_composite(im.convert("RGBA"), txt).convert("RGB")
    im.save(o.out, quality=92); print("OK", o.out, im.size)
if __name__ == "__main__": main()
