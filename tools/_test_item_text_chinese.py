"""回归：国服官网中文物品文本粘贴不再变成 ???，并可反查为英文供 PoB 解析。

在 tools/ 目录下运行：python _test_item_text_chinese.py
"""
from pathlib import Path

from lupa import LuaRuntime

ROOT = str(Path(__file__).resolve().parent.parent).replace("\\", "/")
failures = []


def check(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)


def as_text(value):
    return value.decode("utf-8", "replace") if isinstance(value, bytes) else value


lua = LuaRuntime(unpack_returned_tuples=True)
lua.execute("package.preload['lua-utf8'] = function() return utf8 end")

# 只执行 Common.lua 里 sanitiseText 相关的一段，避免加载整个运行时依赖链。
common_src = Path(ROOT + "/src/Modules/Common.lua").read_text(encoding="utf-8")
start = common_src.index("local CP1252_SINGLE_REPLACEMENTS")
end = common_src.index("-- Convert int to 4 bytes string")
sanitise_segment = common_src[start:end]
lua.execute("local utf8 = require('lua-utf8')\n" + sanitise_segment +
            "\n_G.__sanitiseText = sanitiseText")
S = lua.eval("__sanitiseText")

check(as_text(S("法师之血，重革腰带")) == "法师之血，重革腰带",
      "sanitiseText 保留合法 UTF-8 中文与全角标点")
check(as_text(S("Mageblood 法师之血")) == "Mageblood 法师之血",
      "sanitiseText 保留中英混合文本")
check(as_text(S(b"\x96")) == "-", "孤立 CP1252 字节 0x96 仍映射为 '-'")
check(as_text(S(b"\xe4")) == "a", "孤立 CP1252 字节 0xE4 仍映射为 'a'")
check(as_text(S(b"\xe4\xb8\xad")) == "中", "汉字 UTF-8 前导字节 0xE4 不再被误映射为 'a'")

# I18n 反查：编辑框显示中文，解析时用英文原文。
lua.execute("""
package.path = "%s/src/?.lua;" .. package.path
ROOT = "%s"
function ConPrintf(...) end
function LoadModule(n) return assert(loadfile(ROOT .. "/src/" .. n .. ".lua"))() end
colorCodes = setmetatable({}, { __index = function() return "^7" end })
launch = { devMode = false }
I18n = require('Modules.I18n')
""" % (ROOT, ROOT))

ZH_ITEM = """Rarity: Rare
物品类别: 珠宝
稀 有 度: 稀有
疫源 破碎之地
赤红珠宝
--------
物品等级: 80
--------
腐化之血无法施加于你
--------
持长杖时法术伤害格挡几率 +2%
+13% 近战攻击暴击伤害加成
攻击击中时有 6% 的几率穿刺敌人
--------
放置到一个天赋树的珠宝插槽中以产生效果。右键点击以移出插槽。
--------
已腐化
--------
出售获得通货:非绑定"""

EN_LINES = [
    "Rarity: Rare",
    "Item Class: Jewel",
    "疫源 破碎之地",  # 稀有物品名无需翻译，保留原文
    "Crimson Jewel",
    "--------",
    "Item Level: 80",
    "--------",
    "Corrupted Blood cannot be inflicted on you",
    "--------",
    "+2% Chance to Block Spell Damage while wielding a Staff",
    "+13% to Melee Critical Strike Multiplier",
    "6% chance to Impale Enemies on Hit with Attacks",
    "--------",
    "放置到一个天赋树的珠宝插槽中以产生效果。右键点击以移出插槽。",
    "--------",
    "Corrupted",
    "--------",
    "",
]
EN_ITEM = "\n".join(EN_LINES)

R = lua.eval("I18n.ReverseItemText")
got = R(ZH_ITEM)
check(got == EN_ITEM, "国服中文物品文本逐行反查为英文原文")
check("?" not in got, "反查结果不含 ???")
check("出售获得通货" not in got, "出售获得通货等非属性行被丢弃")
check(R(EN_ITEM) == EN_ITEM, "英文物品文本原样返回")

# 接入点：Ctrl+V 与文本编辑弹窗的解析/校验/tooltip 都要走反查。
items_src = Path(ROOT + "/src/Classes/ItemsTab.lua").read_text(encoding="utf-8")
check("I18n.ReverseItemText(itemRaw)" in items_src,
      "Ctrl+V 创建物品路径接入中文物品文本反查")
check("local function buildParseRaw" in items_src and items_src.count("buildParseRaw()") >= 4,
      "物品文本弹窗的解析/校验/tooltip 都使用 buildParseRaw")
check("controls.edit.pasteFilter = sanitiseText" in items_src,
      "物品文本弹窗粘贴仍经 sanitiseText 清洗")

i18n_src = Path(ROOT + "/src/Modules/I18n.lua").read_text(encoding="utf-8")
check("function I18n.ReverseItemText" in i18n_src,
      "I18n 提供 ReverseItemText 入口")
check('core:find("：", 1, true)' in i18n_src,
      "全角冒号用纯字节查找，不放入 Lua 字符类")

if failures:
    print("\n失败 %d 项" % len(failures))
    raise SystemExit(1)
print("\n全部通过")
