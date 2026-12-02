#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简中字体安装/卸载工具

  python install_cn_fonts.py status     # 查看当前状态
  python install_cn_fonts.py install    # 备份原字体并安装简中字体
  python install_cn_fonts.py uninstall  # 从最近备份恢复原字体

原理：把 runtime/SimpleGraphic/Fonts_CN/ 里的字体复制到 Fonts/，
      安装前把原 Fonts/ 完整备份为 Fonts_orig_<时间戳>/，卸载即从备份还原。
"""
import os
import shutil
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))  # runtime/SimpleGraphic
FONTS = os.path.join(ROOT, "Fonts")
# 默认用普通包；路线 B（patched 引擎）可用 --source Fonts_CN_compact 指定精简包
CN = os.environ.get("POB_FONT_SOURCE", os.path.join(ROOT, "Fonts_CN"))


def backups():
    return sorted(
        (os.path.join(ROOT, d) for d in os.listdir(ROOT)
         if d.startswith("Fonts_orig_") and os.path.isdir(os.path.join(ROOT, d))),
        key=os.path.getmtime,
    )


def status():
    print("原字体目录:", FONTS, "存在" if os.path.isdir(FONTS) else "不存在")
    print("简中字体源:", CN, "存在" if os.path.isdir(CN) else "不存在")
    b = backups()
    print("备份数量:", len(b))
    for p in b:
        print("  -", os.path.basename(p))
    tgf = os.path.join(FONTS, "Liberation Sans.tgf") if os.path.isdir(FONTS) else ""
    if tgf and os.path.exists(tgf):
        with open(tgf, "r", encoding="utf-8", errors="ignore") as fh:
            first = fh.readline().strip()
        print("当前 Liberation Sans.tgf 首行:", first, "(含 [U+ 注释即为简中版)" if "[U+" in open(tgf, encoding="utf-8", errors="ignore").read(4096) else "")


def install():
    if not os.path.isdir(CN):
        sys.exit("错误: 找不到简中字体源目录 " + CN)
    b = os.path.join(ROOT, "Fonts_orig_" + time.strftime("%Y%m%d_%H%M%S"))
    if os.path.isdir(FONTS):
        print("备份原字体 ->", b)
        shutil.copytree(FONTS, b)
    else:
        os.makedirs(FONTS, exist_ok=True)
    n = 0
    for name in os.listdir(CN):
        src = os.path.join(CN, name)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(FONTS, name))
            n += 1
    print("已安装 %d 个字体文件到 Fonts/" % n)
    print("启动游戏后按 F5 重载即可看到效果；如需还原: python install_cn_fonts.py uninstall")


def uninstall():
    b = backups()
    if not b:
        sys.exit("没有找到备份，无法自动还原。请手动恢复 Fonts/ 目录。")
    latest = b[-1]
    print("从备份还原:", latest)
    if os.path.isdir(FONTS):
        shutil.rmtree(FONTS)
    shutil.copytree(latest, FONTS)
    print("已还原原字体。备份仍保留，可手动删除。")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    # 可选第二个参数指定字体源目录名，例：python install_cn_fonts.py install Fonts_CN_compact
    if len(sys.argv) > 2:
        CN = os.path.join(ROOT, sys.argv[2])
    {"status": status, "install": install, "uninstall": uninstall}.get(cmd, status)()
