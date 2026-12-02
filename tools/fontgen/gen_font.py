#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PoB SimpleGraphic 简中位图字体生成器 —— 【已证实无法用于官方引擎，仅供参考】

重要结论（2026-11-19 通过引擎源码证实）：
  官方 PathOfBuildingCommunity/PathOfBuilding-SimpleGraphic 的 r_font.cpp 里，
  每个字号的字形表是硬编码的 f_glyph_s glyphs[128]，解析 tgf 时
  `if (fh->numGlyph >= 128) continue;` 会把第 128 行之后的全部丢弃；
  绘制时 `if (ch >= (unsigned)fh->numGlyph)` 的码位一律显示为 "[U+XXXX]"。
  也就是说官方引擎的 tgf 字体系统只支持 ASCII 0..127，无论图集里画了多少汉字，
  引擎都读不到，中文必然显示为 [U+4E2D] 这种占位符。
  => 本脚本生成的字体在官方 DLL 上无效，仅当你自行改引擎源码、放大 glyphs[]
     并用码位索引（而非顺序索引）重新编译 DLL 后才有意义。

生成的格式（在放宽限制的改版引擎上才有效）：
  - <Name>.<size>.tga : RLE 压缩的 32bpp BGRA，字形灰度写入 alpha 通道，行自下而上存储
  - <Name>.tgf        : HEIGHT n; + GLYPH x y width spleft spright;

兼容性设计（针对可能的改版引擎）：
  1) GLYPH 行号 == Unicode 码位（覆盖 0..maxcp，无字形的码位输出空 GLYPH）
  2) 每行注释同时写 "// <cp> [U+XXXX]"

用法：
  python gen_font.py --font "C:/Windows/Fonts/msyh.ttc" --index 0 \
      --out "<输出目录>" --sizes 10,12,14,16,18,20,22,24 \
      --families "Liberation Sans" --limit 80   # --limit 仅用于快速验证
"""
import argparse
import os
import re
import struct
import sys
import time

from PIL import ImageFont


def i18n_codepoints(path):
    """从 I18n 词典模块的所有译文 value 中提取非 ASCII 码位。

    path 可以是单个 .lua 文件，也可以是包含多个词典模块的目录
    （默认传 src/Modules/I18n/zh_CN）。这样新增翻译后重新生成字体即可自动覆盖，
    无需手工维护扩展字列表。"""
    if not path or not os.path.exists(path):
        return set()
    if os.path.isdir(path):
        files = sorted(os.path.join(path, f) for f in os.listdir(path) if f.endswith('.lua'))
    else:
        files = [path]
    cps = set()
    for fp in files:
        with open(fp, encoding='utf-8', errors='replace') as fh:
            lua = fh.read()
        for _, value in re.findall(r'\["((?:[^"\\]|\\.)*)"\] = "((?:[^"\\]|\\.)*)"', lua):
            for ch in value:
                if ord(ch) >= 0x80:
                    cps.add(ord(ch))
    return cps


def build_codepoints(with_gb2312=True, limit=0, extra_cps=()):
    """ASCII + CJK 标点 + 全角标点 + GB2312 + I18n 译文字符。返回排序后的码位列表。"""
    cps = set(range(0, 128))
    cps.update(range(0x3000, 0x3040))  # 中文标点 、。「」【】等
    cps.update(range(0xFF01, 0xFF65))  # 全角标点 ！（）：；， 等（I18n 译文用到）
    # GB2312 之外、但译文会用到的扩展字符（避免显示成 [U+XXXX]）
    cps.update(ord(c) for c in "沌浏酊亵娅孢渎漩癫祇篝蜍蝙蝠蟾阱霆骷髅·「」阈")
    cps.update(extra_cps)
    if with_gb2312:
        for b1 in range(0xB0, 0xD8):
            for b2 in range(0xA1, 0xFF):
                try:
                    ch = bytes((b1, b2)).decode("gb2312")
                except UnicodeDecodeError:
                    continue
                cps.add(ord(ch))
    cps = sorted(cps)
    if limit:
        # 只截断 GB2312 汉字，保留 ASCII/CJK 标点/全角标点
        hanzi = [c for c in cps if 0x4E00 <= c <= 0x9FA5]
        others = [c for c in cps if not (0x4E00 <= c <= 0x9FA5)]
        cps = sorted(others + hanzi[:limit])
    return cps


def find_font_for_height(path, index, target_height):
    """找到使 Pillow 的 ascent+descent 最接近 target_height 的 em 像素尺寸。
    GDI CreateFont(n) 的 n 是 cell 高度，Pillow truetype(size) 的 size 是 em，二者不同。"""
    best = None
    lo, hi = max(1, target_height // 2), target_height * 2
    for em in range(lo, hi + 1):
        f = ImageFont.truetype(path, em, index=index)
        ascent, descent = f.getmetrics()
        h = ascent + descent
        diff = abs(h - target_height)
        if best is None or diff < best[0]:
            best = (diff, em, f, ascent)
        if h > target_height:
            break
    return best[2], best[3]


def render_glyphs(font, ascent, height, cps):
    """渲染每个码位，返回 {cp: glyph}。glyph.data 为 height 行 * width 列的灰度字节。"""
    glyphs = {}
    for cp in cps:
        ch = chr(cp)
        try:
            bbox = font.getbbox(ch, anchor="ls")
        except Exception:
            bbox = None
        if bbox is None:
            glyphs[cp] = None
            continue
        mask = font.getmask(ch, mode="L", anchor="ls")
        width, ys = mask.size
        if width == 0 and ys == 0:
            glyphs[cp] = None
            continue
        x0, y0 = bbox[0], bbox[1]
        spleft = max(0, x0)
        advance = int(round(font.getlength(ch)))
        spright = advance - spleft - width
        yo = ascent + y0  # 墨迹顶部在 cell 内的 y 偏移
        # ys==0（如空格）时 data 全 0，但要保留宽度与 advance，否则空格会丢失
        data = bytearray(height * width)
        if ys:
            src = bytes(mask)
            for gy in range(ys):
                yy = yo + gy
                if 0 <= yy < height:
                    data[yy * width:(yy + 1) * width] = src[gy * width:(gy + 1) * width]
        glyphs[cp] = {
            "width": width, "spleft": spleft, "spright": spright,
            "data": data, "x": 0, "y": 0,
        }
    return glyphs


def pack_atlas(glyph_list, height, padding):
    """复刻 fontgen.cpp 的最佳图集尺寸搜索，返回 (imgW, imgH)。"""
    cell_h = height + padding
    best = None
    xmax = 32
    while xmax <= 2048:
        num_row, row_w = 1, 0
        too_wide = False
        for g in glyph_list:
            cw = g["width"] + padding
            if cw > xmax:
                too_wide = True
                break
            if row_w + cw <= xmax:
                row_w += cw
            else:
                row_w, num_row = 0, num_row + 1
        if too_wide:
            xmax <<= 1
            continue
        ymax = 1
        while ymax < num_row * cell_h:
            ymax <<= 1
        dim = max(xmax, ymax)
        if best is None or dim < best[0]:
            best = (dim, xmax, ymax)
        if ymax < xmax:
            break
        xmax <<= 1
    if best is None:
        raise RuntimeError("无法为字形分配图集尺寸")
    return best[1], best[2]


def place_and_build_image(glyph_list, img_w, img_h, height, padding):
    """复刻 fontgen.cpp 的行装箱，写出 BGRA 图集字节流。"""
    cell_h = height + padding
    image = bytearray(b"\xff\xff\xff\x00" * (img_w * img_h))
    ix = iy = 0
    for g in glyph_list:
        cw = g["width"] + padding
        if ix + cw > img_w:
            ix, iy = 0, iy + cell_h
        g["x"], g["y"] = ix, iy
        for gy in range(height):
            row = g["data"][gy * g["width"]:(gy + 1) * g["width"]]
            base = ((iy + gy) * img_w + ix) * 4 + 3  # alpha 通道起始
            for gx, a in enumerate(row):
                if a:
                    image[base + gx * 4] = a
        ix += cw
    return image


def write_rle_tga(path, image, img_w, img_h):
    """严格按 fontgen.cpp 状态机实现的 RLE 编码器。"""
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 10, 0, 0, 0, 0, 0, img_w, img_h, 32, 0)
    out = bytearray(header)

    def emit(hdr, pkt):
        out.append(hdr)
        if hdr & 0x80:
            out.extend(pkt[0].to_bytes(4, "little"))
        else:
            for i in range(hdr + 1):
                out.extend(pkt[i].to_bytes(4, "little"))

    for y in range(img_h - 1, -1, -1):
        hdr = 255
        last = None
        pkt = [0] * 129
        for x in range(img_w):
            off = ((y * img_w) + x) * 4
            pix = int.from_bytes(image[off:off + 4], "little")
            if hdr == 255:
                hdr = 0
                pkt[0] = pix
            elif hdr & 0x80:
                if pix == last:
                    hdr += 1
                    if hdr == 255:
                        emit(hdr, pkt)
                else:
                    emit(hdr, pkt)
                    hdr = 0
                    pkt[0] = pix
            elif hdr:
                if pix == last:
                    hdr -= 1
                    emit(hdr, pkt)
                    pkt[0] = pix
                    hdr = 129
                elif hdr == 127:
                    emit(hdr, pkt)
                    hdr = 0
                    pkt[0] = pix
                else:
                    hdr += 1
                    pkt[hdr] = pix
            else:
                if pix == last:
                    hdr = 129
                else:
                    hdr = 1
                    pkt[hdr] = pix
            last = pix
        if hdr < 255:
            emit(hdr, pkt)
    with open(path, "wb") as fh:
        fh.write(out)
    return len(out)


def build_tgf_sections(sections, cps, compact=False):
    """把多个 (size, glyphs) 段拼成一个 tgf 内容。
    紧凑模式（配合中文补丁引擎）：只输出有字形的行，靠 [U+XXXX] 注释定位码位。
    非紧凑模式（兼容原版引擎）：GLYPH 行号 == 码位，空位补空 GLYPH。
    """
    max_cp = max(cps)
    out = []
    for size, glyphs in sections:
        out.append("HEIGHT %d;" % size)
        if compact:
            for cp in sorted(glyphs):
                g = glyphs[cp]
                out.append("GLYPH %d %d %d %d %d;\t// %d [U+%04X]"
                           % (g["x"], g["y"], g["width"], g["spleft"], g["spright"], cp, cp))
        else:
            for cp in range(0, max_cp + 1):
                g = glyphs.get(cp)
                if g is None:
                    out.append("GLYPH 0 0 0 0 0;")
                else:
                    safe = chr(cp) if 0x20 <= cp < 0x7F else ""
                    out.append("GLYPH %3d %3d %2d %2d %2d;\t// %d [U+%04X] %s"
                               % (g["x"], g["y"], g["width"], g["spleft"], g["spright"], cp, cp, safe))
    return "\n".join(out) + "\n"


def verify_tga(path, expect_w, expect_h):
    with open(path, "rb") as fh:
        head = fh.read(18)
    it, pd = head[2], head[16]
    w, h = struct.unpack("<HH", head[12:16])
    assert it == 10 and pd == 32, (it, pd)
    assert (w, h) == (expect_w, expect_h), (w, h, expect_w, expect_h)
    return os.path.getsize(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--font", required=True)
    ap.add_argument("--index", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--families", required=True, help="逗号分隔的输出字族名")
    ap.add_argument("--sizes", default="10,12,14,16,18,20,22,24")
    ap.add_argument("--limit", type=int, default=0, help="仅生成前 N 个汉字，用于快速验证")
    ap.add_argument("--no-gb2312", action="store_true")
    ap.add_argument("--compact", action="store_true", help="精简 tgf：只写有字形的行（需 patched 引擎）")
    ap.add_argument("--i18n", default="", help="I18n 词典路径（文件目录均可）；默认是仓库内的 src/Modules/I18n/zh_CN 目录，传 none 可禁用")
    args = ap.parse_args()

    sizes = [int(x) for x in args.sizes.split(",") if x.strip()]
    families = [x.strip() for x in args.families.split(",") if x.strip()]
    os.makedirs(args.out, exist_ok=True)
    i18n_path = args.i18n
    if i18n_path.lower() == "none":
        i18n_path = ""
    elif not i18n_path:
        i18n_path = os.path.normpath(os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
            "src", "Modules", "I18n", "zh_CN"))
    extra_cps = i18n_codepoints(i18n_path)
    if extra_cps:
        print("从 I18n 词典模块提取译文字符: %d 个" % len(extra_cps), flush=True)
    cps = build_codepoints(not args.no_gb2312, args.limit, extra_cps)
    print("码位数: %d, 最大码位: U+%04X, 字号: %s" % (len(cps), max(cps), sizes), flush=True)

    t0 = time.time()
    for fam in families:
        sections = []
        for size in sizes:
            font, ascent = find_font_for_height(args.font, args.index, size)
            glyphs = render_glyphs(font, ascent, size, cps)
            present = [g for g in glyphs.values() if g is not None]
            padding = size >> 2
            img_w, img_h = pack_atlas(present, size, padding)
            image = place_and_build_image(present, img_w, img_h, size, padding)
            tga_path = os.path.join(args.out, "%s.%d.tga" % (fam, size))
            sz = write_rle_tga(tga_path, image, img_w, img_h)
            verify_tga(tga_path, img_w, img_h)
            sections.append((size, glyphs))
            print("  %-24s HEIGHT %-2d  图集 %4dx%-4d  tga %6.1f KB"
                  % (fam, size, img_w, img_h, sz / 1024), flush=True)
        tgf_path = os.path.join(args.out, "%s.tgf" % fam)
        content = build_tgf_sections(sections, cps, compact=args.compact)
        with open(tgf_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
        print("  -> %s  %.1f KB" % (os.path.basename(tgf_path), os.path.getsize(tgf_path) / 1024), flush=True)
    print("完成，用时 %.1f 秒" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
