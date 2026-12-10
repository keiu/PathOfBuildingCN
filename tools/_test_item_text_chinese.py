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
    "Item Class: Jewel",
    "Rarity: Rare",
    "疫源 破碎之地",  # 稀有物品名无需翻译，保留原文
    "Crimson Jewel",
    "--------",
    "Item Level: 80",
    "--------",
    "Implicits: 1",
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
]
EN_ITEM = "\n".join(EN_LINES)

R = lua.eval("I18n.ReverseItemText")
got = R(ZH_ITEM)
check(got == EN_ITEM, "国服中文物品文本逐行反查为英文原文")
check("?" not in got, "反查结果不含 ???")
check("出售获得通货" not in got, "出售获得通货等非属性行被丢弃")
check(got.startswith("Item Class: Jewel\nRarity: Rare\n"),
      "Item Class 在 Rarity 之前，物品名不会被当成 Item Class 行")
check("\nImplicits: 1\nCorrupted Blood" in got,
      "腐化珠宝基底词缀按 1 条隐式归类")
check(R(EN_ITEM) == EN_ITEM, "英文物品文本原样返回")

# 反查会被保存/校验/tooltip 多次调用，Implicits 行必须幂等去重。
dup = got.replace("Implicits: 1\n", "Implicits: 1\nImplicits: 1\n", 1)
dup_out = R(dup)
check(dup_out.count("Implicits:") == 1,
      "已有 Implicits 行时反查不会重复插入（避免保存后两行 Implicits）")
check("Implicits: 1\nCorrupted Blood" in dup_out,
      "去重后 Implicits 行仍紧贴基底词缀")

# 传奇戒指：2 条基底词缀、中文传奇稀有度、需求等级都要正确映射。
ZH_RING = """物品类别: 戒指
稀 有 度: 传奇
心灵的息灭
无名戒指
--------
需求:
等级: 50
--------
物品等级: 81
--------
自身受到的元素异常状态时间延长 50%
你受到的诅咒效果降低 50%
--------
赋予 20 级 宁心
施法速度加快 8%
+45 最大魔力
+13% 混沌抗性
--------
抚平躁动的灵魂，不用思考，只需祷告……求我垂怜。"""
ring = R(ZH_RING)
check(ring.startswith("Item Class: Ring\nRarity: Unique\nThe Queller of Minds\nNameless Ring\n"),
      "传奇戒指：Item Class/Rarity/名称/基底顺序正确")
check("Rarity: Uniques" not in ring, "「传奇」映射为 Unique，不是词典复数 Uniques")
check("\nRequirements:\nRequires Level: 50\n" in ring,
      "「需求: 等级: 50」映射为 Requires Level: 50")
check("\nImplicits: 2\n50% increased Elemental Ailment Duration on you\n50% reduced Effect of Curses on you\n" in ring,
      "传奇戒指 2 条基底词缀按 Implicits: 2 归类")
check("\\t" not in ring, "词典值里的转义制表符前缀已清理")

# 接入点：Ctrl+V 与文本编辑弹窗的解析/校验/tooltip 都要走反查。
items_src = Path(ROOT + "/src/Classes/ItemsTab.lua").read_text(encoding="utf-8")
check("I18n.ReverseItemText(itemRaw)" in items_src,
      "Ctrl+V 创建物品路径接入中文物品文本反查")
check("local function buildParseRaw" in items_src and items_src.count("buildParseRaw()") >= 4,
      "物品文本弹窗的解析/校验/tooltip 都使用 buildParseRaw")
check("controls.edit.pasteFilter = sanitiseText" in items_src,
      "物品文本弹窗粘贴仍经 sanitiseText 清洗")
check('editBuf:match("稀%s*有%s*度%s*[:：]")' in items_src,
      "中文稀有度行存在时不再重复前置 Rarity，避免覆盖合法稀有度")

i18n_src = Path(ROOT + "/src/Modules/I18n.lua").read_text(encoding="utf-8")
check("function I18n.ReverseItemText" in i18n_src,
      "I18n 提供 ReverseItemText 入口")
check('core:find("：", 1, true)' in i18n_src,
      "全角冒号用纯字节查找，不放入 Lua 字符类")
check('ITEM_TEXT_RARITY_VALUES' in i18n_src and '["传奇"] = "Unique"' in i18n_src,
      "中文稀有度单独映射为 PoB 合法值")
check('"Implicits: " .. modSections[1].count' in i18n_src,
      "国服复制格式自动插入 Implicits 计数，支持多基底/腐化基底")

if failures:
    print("\n失败 %d 项" % len(failures))
    raise SystemExit(1)
print("\n全部通过")
