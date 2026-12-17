#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建与正式发布版一致的 Windows 便携版 ZIP（供 GitHub Actions 自动发布调用）。

打包规则（对齐仓库根目录 PathOfBuildingCommunityCN.zip 的发布形态）：
  - 顶层目录名：PathOfBuildingCommunityCN
  - 合并 src/（程序与数据）+ runtime/（引擎、DLL、字体）+ 根目录的说明/manifest
  - runtime 覆盖 src 的同名文件（引擎相关文件只存在于 runtime）
  - 安装简中字体：用 runtime/SimpleGraphic/Fonts_CN 覆盖 Fonts/，保证下载即用、直接显示中文
  - 排除开发/临时文件：Export/、*.bak、字体源目录、字体备份、个人 Builds、设置与缓存
  - 把 PoB 占位符文件名还原：Path{space}of{space}Building.exe -> Path of Building.exe

用法：
    python tools/build_release_zip.py [输出目录] [版本号]
    python tools/build_release_zip.py            # 输出到 dist/，版本取 manifest.xml
"""
from __future__ import annotations

import os
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOP = "PathOfBuildingCommunityCN"

# 根目录需要随包发布的文件
ROOT_FILES = ("changelog.txt", "help.txt", "LICENSE.md", "manifest.xml")

# 路径片段命中即排除（大小写不敏感）
EXCLUDE_PARTS = (
    "Export/",
    "Builds/",
    "i18n_miss.log",
    "Settings.xml",
    "imgui.ini",
    "install_cn_fonts.py",
    "Fonts_orig_",
    "Fonts_CN/",
    "Fonts_CN_compact/",
)
EXCLUDE_SUFFIX = (".bak",)
EXCLUDE_NAMES_EXACT = {
    "SimpleGraphic-x64-windows-deps.dll.zip",
    "SimpleGraphic-x64-windows.dll.zip",
}

# PoB 使用 {space} 占位符表示文件名中的空格（见 manifest.xml / UpdateCheck.lua）
def decode_name(name: str) -> str:
    return name.replace("{space}", " ").replace("{slash}", "/")


def excluded(rel: str) -> bool:
    low = rel.replace("\\", "/").lower()
    for part in EXCLUDE_PARTS:
        p = part.lower()
        if p.endswith("/"):
            if low == p[:-1] or low.startswith(p) or ("/" + p) in ("/" + low):
                return True
        elif p in low:
            return True
    if low.endswith(EXCLUDE_SUFFIX):
        return True
    if Path(rel).name in EXCLUDE_NAMES_EXACT:
        return True
    return False


def copy_tree(src: Path, dst: Path) -> None:
    """把 src 的内容覆盖式复制到 dst，排除开发/临时文件。"""
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if not excluded(
            (Path(root) / d).relative_to(src).as_posix() + "/"
        )]
        for f in files:
            s = Path(root) / f
            rel = s.relative_to(src).as_posix()
            if excluded(rel):
                continue
            d = dst / decode_name(rel)
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)


def read_version() -> str:
    manifest = (ROOT / "manifest.xml").read_text(encoding="utf-8", errors="replace")
    m = re.search(r'<Version\s+number="([^"]+)"', manifest)
    if not m:
        raise SystemExit("无法从 manifest.xml 读取版本号")
    return m.group(1)


def main() -> None:
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "dist"
    version = sys.argv[2] if len(sys.argv) > 2 else read_version()
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"PathOfBuildingCommunityCN-{version}.zip"

    with tempfile.TemporaryDirectory() as td:
        stage = Path(td) / TOP
        stage.mkdir(parents=True)

        copy_tree(ROOT / "src", stage)
        copy_tree(ROOT / "runtime", stage)
        for name in ROOT_FILES:
            s = ROOT / name
            if s.is_file():
                shutil.copy2(s, stage / name)

        # 安装简中字体：Fonts_CN 覆盖 Fonts/（下载即用，直接显示中文）
        fonts = stage / "SimpleGraphic" / "Fonts"
        cn = ROOT / "runtime" / "SimpleGraphic" / "Fonts_CN"
        if cn.is_dir():
            fonts.mkdir(parents=True, exist_ok=True)
            for f in cn.iterdir():
                if f.is_file():
                    shutil.copy2(f, fonts / f.name)

        if zip_path.exists():
            zip_path.unlink()
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    zf.write(path, path.relative_to(stage.parent).as_posix())

    print(f"Built: {zip_path}")
    print(f"Size:  {zip_path.stat().st_size / 1024 / 1024:.1f} MiB")


if __name__ == "__main__":
    main()
