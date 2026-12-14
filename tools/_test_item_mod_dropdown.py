"""回归：物品页三类词缀选择下拉框的英文残留。

1) 物品编辑面板的词缀下拉框：# 静态词缀译文（图1）
2) 「添加词缀」弹窗 Crafting Bench/Veiled/Fossil 等来源：
   "<mod> ^8(Prefix|Suffix)" 复合 label（图2）
3) 「添加词缀」弹窗 Essence 来源：
   "<精华名>   ^8[<mod>] (Prefix|Suffix)" 复合 label（图3）

在 tools/ 目录下运行：python _test_item_mod_dropdown.py
"""
import sys
from pathlib import Path

from lupa import LuaRuntime

ROOT = str(Path(__file__).resolve().parent.parent).replace("\\", "/")
failures = []


def check(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)


lua = LuaRuntime(unpack_returned_tuples=True)
lua.execute("""
package.path = "%s/src/?.lua;" .. package.path
ROOT = "%s"
function ConPrintf(...) end
function LoadModule(n) return assert(loadfile(ROOT .. "/src/" .. n .. ".lua"))() end
colorCodes = setmetatable({}, { __index = function() return "^7" end })
launch = { devMode = false }
I18n = require('Modules.I18n')
""" % (ROOT, ROOT))
T = lua.eval("I18n.T")

# --- 1) # 静态词缀（物品编辑面板词缀下拉框） ---
hash_mods = {
    "# to maximum Life": "最大生命 #",
    "# to maximum Mana": "最大魔力 #",
    "# to maximum Energy Shield": "最大能量护盾 #",
    "#% to Item Rarity": "物品稀有度提高 #%",
    "#% increased Physical Damage": "物理伤害提高 #%",
    "Adds # to Item Mana": "附加 # 点物品魔力",
}
for key, expect in hash_mods.items():
    got = T(key)
    check(got != key and got == expect, "# 词缀 %s -> %s" % (key, got))

# --- 2) Crafting Bench 来源复合 label ---
craft_labels = {
    "Adds (13-18) to (22-30) Fire Damage to Attacks ^8(Prefix)":
        "攻击附加 (13-18) - (22-30) 基础火焰伤害 ^8（前缀）",
    "(15-25) to maximum Life ^8(Prefix)": "最大生命 (15-25) ^8（前缀）",
    "(31-45) to maximum Mana ^8(Prefix)": "最大魔力 (31-45) ^8（前缀）",
    "Adds (7-10) to (14-20) Lightning Damage to Attacks ^8(Prefix)": None,
}
for key, expect in craft_labels.items():
    got = T(key)
    check(got != key and "（前缀）" in got, "Crafting label 已翻译: %s -> %s" % (key, got))
    if expect is not None:
        check(got == expect, "Crafting label 译文精确匹配: %s" % got)

# Veiled/Fossil 来源（无颜色码的 (Prefix) 后缀）
veiled = "Adds (5-13) to (10-18) Physical Damage to Attacks (Prefix)"
got = T(veiled)
check("（前缀）" in got, "Veiled/Fossil label 已翻译: %s" % got)

# --- 3) Essence 来源复合 label ---
ess_labels = [
    "Essence of Delirium   ^8[(6-7)% Chance to Block Spell Damage] (Suffix)",
    "Screaming Essence of Wrath   ^8[(21-30)% increased Lightning Damage] (Prefix)",
    "Deafening Essence of Envy   ^8[(20-30)% increased Chaos Damage] (Prefix)",
]
for key in ess_labels:
    got = T(key)
    check(got != key and "精华" in got and ("前缀" in got or "后缀" in got),
          "Essence label 已翻译: %s -> %s" % (key, got))

# 全量精华名（poedb 国服官方译法）
lua.execute("ESS = LoadModule('Data/Essence')")
ess_names = set(lua.eval("(function() local o={} for _,v in pairs(ESS) do o[#o+1]=v.name end return o end)()").values())
ess_miss = [n for n in sorted(ess_names) if T(n) == n]
check(len(ess_names) >= 100, "精华名样本数 >= 100（实际 %d）" % len(ess_names))
check(not ess_miss, "全部 %d 个精华名可翻译（缺失 %d: %s）" % (
    len(ess_names), len(ess_miss), ess_miss[:5]))

# 不误伤：普通含 ^8(...) 的文本仍原样
check(T("Some random text ^8(hello)") == "Some random text ^8(hello)",
      "不误伤普通 ^8() 文本")

if failures:
    print("\n失败 %d 项" % len(failures))
    raise SystemExit(1)
print("\n全部通过")
