#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""解码 PoB RLE-TGA，按 tgf 的 GLYPH 索引提取字形，渲染成 PNG 供目视校验。"""
import argparse
import os
import struct

from PIL import Image, ImageDraw


def decode_rle_tga(path):
    with open(path, "rb") as fh:
        data = fh.read()
    assert data[2] == 10 and data[16] == 32, "需为 RLE 32bpp TGA"
    w, h = struct.unpack("<HH", data[12:16])
    px = [[(255, 255, 255, 0) for _ in range(w)] for _ in range(h)]  # BGRA
    pos = 18
    y = h - 1
    x = 0
    while pos < len(data) and y >= 0:
        hdr = data[pos]
        pos += 1
        count = (hdr & 0x7F) + 1
        if hdr & 0x80:
            b, g, r, a = data[pos:pos + 4]
            pos += 4
            for _ in range(count):
                px[y][x] = (b, g, r, a)
                x += 1
                if x >= w:
                    x, y = 0, y - 1
        else:
            for _ in range(count):
                b, g, r, a = data[pos:pos + 4]
                pos += 4
                px[y][x] = (b, g, r, a)
                x += 1
                if x >= w:
                    x, y = 0, y - 1
    return w, h, px


def parse_tgf(path, size):
    """返回 {codepoint: (x,y,w,spleft,spright)}，取指定 HEIGHT 段。"""
    cur = None
    glyphs = {}
    idx = 0
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("HEIGHT "):
                h = int(line.split()[1].rstrip(";"))
                cur = (h == size)
                idx = 0
            elif line.startswith("GLYPH") and cur:
                parts = line.split(";")[0].split()[1:]
                x, y, w, sl, sr = map(int, parts)
                glyphs[idx] = (x, y, w, sl, sr)
                idx += 1
    return glyphs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tga", required=True)
    ap.add_argument("--tgf", required=True)
    ap.add_argument("--size", type=int, default=24)
    ap.add_argument("--font-dir", required=True)
    ap.add_argument("--text", default="中文测试Path of Building")
    args = ap.parse_args()

    fam = os.path.basename(args.tgf)[:-4]
    tga = args.tga if os.path.isabs(args.tga) else os.path.join(args.font_dir, args.tga)
    w, h, px = decode_rle_tga(tga)
    glyphs = parse_tgf(args.tgf, args.size)
    print("TGA %dx%d, HEIGHT %d 段 GLYPH 数 %d" % (w, h, args.size, len(glyphs)))

    # 先确认图集 alpha 非零像素数
    nonblank = sum(1 for row in px for p in row if p[3])
    print("非空像素:", nonblank)

    # 渲染文本
    cell_h = args.size + (args.size >> 2)
    scale = 3
    out = Image.new("RGB", (len(args.text) * (args.size + 4) * scale, cell_h * scale), (30, 30, 30))
    draw = ImageDraw.Draw(out)
    pen = 2
    for ch in args.text:
        cp = ord(ch)
        g = glyphs.get(cp)
        if g:
            gx, gy, gw, sl, sr = g
            pen += sl
            for yy in range(args.size):
                for xx in range(gw):
                    a = px[gy + yy][gx + xx][3] if (gy + yy < h and gx + xx < w) else 0
                    if a:
                        draw.rectangle([(pen + xx) * scale, yy * scale,
                                        (pen + xx + 1) * scale - 1, (yy + 1) * scale - 1],
                                       fill=(a, a, a))
            pen += gw + sr
        else:
            draw.rectangle([pen * scale, 2 * scale, (pen + args.size) * scale, (args.size - 2) * scale],
                           outline=(200, 60, 60))
            pen += args.size
        pen += 2
    out.save(os.path.join(os.path.dirname(tga), "verify_%s_%d.png" % (fam, args.size)))
    print("已保存校验图")


if __name__ == "__main__":
    main()
