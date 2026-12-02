#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""集中、幂等地应用所有「零散手工修正」到 I18n 词典。

背景
----
翻译过程中有相当一部分修正是直接手工改词典的（倍率→加成、Crit Multiplier、
涂油/腐化/买同款标签、最大承受片段、Current build: 等）。这些修正原本散落在
工作日志和各一次性脚本里，上游数据一更新就容易漏掉。本脚本把它们收敛成一张
清单，可反复执行：

    python tools/zh_apply_corrections.py --check   # 只检查，不写文件
    python tools/zh_apply_corrections.py           # 应用修正（默认）

设计
----
1. 只改 src/Modules/I18n/zh_CN/*.lua 的「译文 value」，不改英文 key，不改 src 其它代码。
2. 词条用 upsert：存在则覆盖为清单里的最终译文，不存在则追加到 return 表末尾。
3. 术语规范化对所有词典生效：翻倍率→翻倍几率，倍率→加成。
4. 不重新生成词典；它只负责把人工校对结果「钉住」，可与官方源重跑脚本配合。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DICT_DIR = ROOT / "src" / "Modules" / "I18n" / "zh_CN"

# ---------------------------------------------------------------------------
# 术语规范化：对所有词典的译文 value 生效。
# 顺序很重要：先保护「翻倍率」，再替换「倍率」。
# ---------------------------------------------------------------------------
GLOBAL_VALUE_RULES = [
    ("翻倍率", "翻倍几率"),
    ("倍率", "加成"),
]

# ---------------------------------------------------------------------------
# 人工校对词条：文件 -> {英文 key: 最终简体中文译文}
# 这些是历次截图反馈 / 用户指定后手工写进词典的结果。
# ---------------------------------------------------------------------------
ENTRIES: dict[str, dict[str, str]] = {
    "Common.lua": {
        "Corrupt...": "腐化...",
        "Corrupt": "腐化",
        "Buy similar": "买同款",
        "Anoint...": "涂油...",
        "Anoint 2...": "涂油 2...",
        "Anoint 3...": "涂油 3...",
        "Anoint 4...": "涂油 4...",
        "Anoint Item": "为物品涂油",
        "No Anoint": "无涂油",
        "Anoint {0}": "涂油：{0}",
        "Remove {0}": "移除：{0}",
        "Corrupt Item": "腐化物品",
        "Implicits": "基底词缀",
        "Roll Ranges": "数值范围",
        "Corrupted": "腐化",
        "Scourge": "异度天灾",
        "^7Realm:": "^7服务器：",
        "^7League:": "^7联盟：",
        "^7Listed:": "^7上架：",
        "^7Category:": "^7类别：",
        "^7Use specific base:": "^7使用指定基底：",
        "^7Item Level:": "^7物品等级：",
        "Category:": "类别：",
        "Use specific base:": "使用指定基底：",
        "Instant Buyout": "即时买断",
        "Instant Buyout & In Person": "即时买断及当面交易",
        "In Person (Online)": "当面交易（在线）",
        "Any": "任意",
        "Loading...": "加载中...",
        "Min:": "最小:",
        "Open URL": "打开链接",
        "The URL is also copied to the clipboard.": "链接也已复制到剪贴板。",
        "PC国服": "PC国服",
        "Item sockets:": "插槽连接颜色：",
        "Usage Tips:": "提示：",
    },
    "CalcTips.lua": {
        "casts per second": "每秒施法次数",
        "Current build:": "当前BD名称：",
        "Current build:^7": "当前BD名称：",
        # 最大承受（Maximum Hit Taken）tooltip 动态行片段
        "Shared Guard charge": "共享护卫充能",
        "Shared Aegis charge": "共享神盾充能",
        "Elemental Aegis charge": "元素神盾充能",
        "Aegis charge": "神盾充能",
        "Guard charge": "护卫充能",
        "Life ^7Loss Prevented": "生命 ^7损失已防止",
        "({0} remaining)": "（剩余 {0}）",
        "Energy Shield": "能量护盾",
        "Ward": "结界",
        "Life": "生命",
        "Mana": "魔力",
        "Overkill damage": "溢出伤害",
        "Breakdown:Minion Life": "召唤生物生命",
        # 反向推算公式行 / 明细表表头
        "Maximum hit is calculated in reverse -": "最大命中采用反向计算 -",
        "from health pools, via damage reductions, to the max hit:": "从生命池出发，经过伤害减免，推算至最大命中：",
        "used pool": "使用的资源池",
        "modifiers to damage taken": "承受伤害修正",
        "modifiers to enemy damage": "敌人伤害修正",
        "maximum survivable enemy damage": "可承受的敌方最大伤害",
        "(approximate)": "（近似值）",
        "Type": "类型",
        "Pool": "资源池",
        "Incoming": "承受前伤害",
        "Multi": "伤害加成",
        "Taken": "承受后伤害",
    },
    "Tabs.lua": {
        "^7Crit Multiplier:": "暴击伤害加成：",
        "^7Conqueror:": "^7征服者：",
        "^7Jewel Socket:": "^7珠宝插槽：",
        "Anoint": "涂油",
        "No Anoint": "无涂油",
    },
    "TabExtras.lua": {
        "Find a Timeless Jewel": "寻找一个永恒珠宝",
        "Crit Multiplier": "暴击伤害加成",
        "Crit Multiplier:": "暴击伤害加成:",
        "Current build:  Unnamed build": "当前BD：未命名BD",
    },
    "DisplayStats.lua": {
        "Crit Multiplier": "暴击伤害加成",
        "Reservation Eff.": "保留效能",
    },
    "StatDescriptionsMain.lua": {
        "Monsters gain {0:+d}% chance to deal Double Damage each time they are Revived":
            "每当怪物被复活时，它们就有 {0:+d}% 的几率获得双倍伤害",
        # 用户人工提供的 4 条新机制词缀译名（原 add_manual_stat_translations.py）
        "Birthed an additional Foulborn Currency (level 75+)":
            "额外孕育一枚污秽通货（物品等级 75+）",
        "{0}% chance to Birth an additional Foulborn Currency (level 75+)":
            "有 {0}% 的几率额外孕育一枚秽生通货（物品等级 75+）",
        "{0:+d}% Surpassing Chance for Remnants to have an additional Suffix Modifier":
            "{0:+d}%  满溢机率至先祖秘藏残骸拥有额外后缀。",
        "Deified": "神性",
    },
}

ENTRY_RE = re.compile(
    r'^(\t*)(\["((?:[^"\\]|\\.)*)"\]\s*=\s*")((?:[^"\\]|\\.)*)("\s*,\s*)$',
    re.M,
)
APPEND_MARKER = "-- 手工修正（zh_apply_corrections.py，勿手改；改上方 ENTRIES）"


def lua_escape(s: str) -> str:
    return (s.replace("\\", "\\\\")
             .replace('"', '\\"')
             .replace("\n", "\\n")
             .replace("\r", "")
             .replace("\t", "\\t"))


def lua_unescape(s: str) -> str:
    out: list[str] = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            nxt = s[i + 1]
            out.append({"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\"}.get(nxt, nxt))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def normalize_value(v: str) -> str:
    for old, new in GLOBAL_VALUE_RULES:
        v = v.replace(old, new)
    return v


def normalize_entry_value(en: str, zh: str) -> str:
    """占位符 token 集合必须一致，避免手工译文写错 {0} 导致运行时报错。"""
    en_tokens = re.findall(r"\{[^{}]*\}", en)
    zh_tokens = re.findall(r"\{[^{}]*\}", zh)
    if sorted(en_tokens) != sorted(zh_tokens):
        raise ValueError(f"占位符不一致: {en!r} -> {zh!r}")
    return normalize_value(zh)


def process_file(path: Path, wanted: dict[str, str], write: bool) -> tuple[int, list[str]]:
    """返回 (变更数, 说明列表)。wanted 为空时仍执行全局术语规范化。"""
    text = path.read_text(encoding="utf-8")
    original = text
    seen: set[str] = set()
    changes: list[str] = []

    def repl(m: re.Match[str]) -> str:
        key = lua_unescape(m.group(3))
        old = m.group(4)
        target = wanted.get(key)
        new = normalize_entry_value(key, target) if target is not None else normalize_value(old)
        if new == old:
            if key in wanted:
                seen.add(key)
            return m.group(0)
        if key in wanted:
            seen.add(key)
            changes.append(f"{path.name}: 修正 [{key}]")
        else:
            changes.append(f"{path.name}: 术语规范化 [{key}] {old} -> {new}")
        return m.group(1) + m.group(2) + lua_escape(new) + m.group(5)

    text = ENTRY_RE.sub(repl, text)

    missing = [k for k in wanted if k not in seen]
    if missing:
        idx = text.rfind("\n}\n")
        if idx < 0:
            raise RuntimeError(f"{path} 找不到词典结尾标记")
        lines: list[str] = []
        if APPEND_MARKER not in text:
            lines.append("\t" + APPEND_MARKER)
        for key in missing:
            value = normalize_entry_value(key, wanted[key])
            lines.append(f'\t["{lua_escape(key)}"] = "{lua_escape(value)}",')
            changes.append(f"{path.name}: 新增 [{key}]")
        text = text[:idx] + "\n" + "\n".join(lines) + text[idx:]

    if write and text != original:
        path.write_text(text, encoding="utf-8", newline="\n")
    return len(changes), changes


def check_syntax() -> tuple[bool, str]:
    try:
        from lupa import LuaRuntime  # type: ignore
    except ImportError:
        return True, "未安装 lupa，跳过 Lua 语法校验"
    lua = LuaRuntime()
    bad: list[str] = []
    for p in sorted(DICT_DIR.glob("*.lua")):
        text = p.read_text(encoding="utf-8")
        if text.startswith("#"):
            text = text.split("\n", 1)[1] if "\n" in text else ""
        try:
            lua.compile(text, name=p.name)
        except Exception as exc:  # noqa: BLE001
            bad.append(f"{p.name}: {str(exc).splitlines()[0]}")
    if bad:
        return False, "Lua 语法错误: " + "; ".join(bad[:5])
    return True, f"Lua 语法通过: {len(list(DICT_DIR.glob('*.lua')))} 个词典"


def main() -> int:
    ap = argparse.ArgumentParser(description="幂等应用手工词典修正")
    ap.add_argument("--check", action="store_true", help="只检查，不写文件")
    args = ap.parse_args()

    dict_files = sorted(DICT_DIR.glob("*.lua"))
    if not dict_files:
        print(f"错误：找不到词典目录 {DICT_DIR}", file=sys.stderr)
        return 2

    total = 0
    details: list[str] = []
    for path in dict_files:
        n, changes = process_file(path, ENTRIES.get(path.name, {}), write=not args.check)
        total += n
        details.extend(changes)

    mode = "检查" if args.check else "应用"
    print(f"[手工修正] {mode}完成：{len(dict_files)} 个词典，变更 {total} 项")
    for line in details[:80]:
        print("  " + line)
    if len(details) > 80:
        print(f"  ... 另有 {len(details) - 80} 项")

    ok, msg = check_syntax()
    print("  " + msg)
    if not ok:
        return 1
    if args.check and total:
        print("  上述修正尚未写入；去掉 --check 执行应用。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
