#!/usr/bin/env python3
"""南應大校友會 12/13 感謝狀公版：底圖由 LK888 出（cert-bg-v1.png），文字由本程式疊上（中文不讓 AI 畫，避免錯字）。
用法: python3 make_cert.py --name "吳大樹" --title 先生 --kind web --out out.jpg
kind: web=協助製作大會專用網頁 / sponsor=贊助會員 / honor=榮譽會員 / vendor=贊助廠商
"""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).parent
S = 2  # 輸出 2048x3072，印刷清楚
SONG = "/System/Library/Fonts/Supplemental/Songti.ttc"
SNELL = "/System/Library/Fonts/Supplemental/SnellRoundhand.ttc"
NAVY = (10, 42, 94); DEEP = (4, 18, 43); ICE = (62, 111, 168); SILVER = (150, 172, 198)
BODY = {
    "web":     ["感謝您熱心協助本會", "製作大會專用網頁", "特頒此狀　以表謝忱"],
    "sponsor": ["感謝您熱心支持本會", "成為本會贊助會員", "特頒此狀　以表謝忱"],
    "honor":   ["感謝您大力支持本會", "成為本會榮譽會員", "特頒此狀　以表謝忱"],
    "vendor":  ["感謝您熱心支持本會", "成為本次活動贊助廠商", "特頒此狀　以表謝忱"],
}
def font(sz, idx=2, path=SONG): return ImageFont.truetype(path, int(sz * S), index=idx)
def spaced(d, cx, y, text, f, fill, sp=0.0):
    sp = int(sp * S); w = sum(d.textlength(c, font=f) for c in text) + sp * (len(text) - 1)
    x = cx - w / 2
    for c in text:
        d.text((x, y * S), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp
def main():
    a = argparse.ArgumentParser()
    a.add_argument("--name", default="　　　　"); a.add_argument("--title", default="")
    a.add_argument("--kind", default="web", choices=BODY); a.add_argument("--out", required=True)
    o = a.parse_args()
    bg = Image.open(HERE / "cert-bg-v1.png").convert("RGB")
    im = bg.resize((bg.width * S, bg.height * S), Image.LANCZOS)
    d = ImageDraw.Draw(im); cx = im.width / 2
    spaced(d, cx, 190, "臺南市台南應用科技大學校友會", font(30), NAVY, 4)
    spaced(d, cx, 238, "Certificate of Appreciation", font(30, 0, SNELL), ICE, 0)
    spaced(d, cx, 300, "感謝狀", font(118), DEEP, 34)
    y = 452 * S  # 分隔線＋菱形
    d.line([(cx - 190 * S, y), (cx - 16 * S, y)], fill=SILVER, width=2 * S)
    d.line([(cx + 16 * S, y), (cx + 190 * S, y)], fill=SILVER, width=2 * S)
    r = 7 * S; d.polygon([(cx, y - r), (cx + r, y), (cx, y + r), (cx - r, y)], fill=ICE)
    name = o.name + (" " + o.title if o.title else "")
    spaced(d, cx, 510, name, font(60), DEEP, 10)
    nw = d.textlength(name, font=font(60)) + 10 * S * (len(name) - 1)
    d.line([(cx - nw / 2 - 30 * S, 592 * S), (cx + nw / 2 + 30 * S, 592 * S)], fill=SILVER, width=S)
    for i, line in enumerate(BODY[o.kind]):
        spaced(d, cx, 680 + i * 82, line, font(42, 7), NAVY, 6)
    spaced(d, cx, 1050, "臺南市台南應用科技大學校友會", font(28, 7), NAVY, 4)
    spaced(d, cx, 1104, "理事長候選人　陳佩君　敬贈", font(36), DEEP, 6)
    spaced(d, cx, 1182, "中華民國 115 年 12 月 13 日", font(28, 7), NAVY, 4)
    im.save(o.out, quality=92); print("OK", o.out, im.size)
if __name__ == "__main__": main()
