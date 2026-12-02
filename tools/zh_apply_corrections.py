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
        "Head": "头部",
        "Torso": "躯干",
        "Upper Limb": "上肢",
        "Lower Limb": "下肢",
        "Not supported in PoB yet": "PoB 尚不支持",
        "Find a Timeless Jewel": "寻找一个永恒珠宝",
        "Crit Multiplier": "暴击伤害加成",
        "Crit Multiplier:": "暴击伤害加成:",
        "Current build:  Unnamed build": "当前BD：未命名BD",
        # 物品库三个下拉框：任意部位 / 任意类型 / 任意联盟。
        # 部位 Body/Arm/Leg 是 Wickerman 内脏槽位，与 Head 配套。
        "Body": "躯干",
        "Arm": "上肢",
        "Leg": "下肢",
        # 类型（GUI.csv / cn 数据源译法）
        "Rune Dagger": "符文匕首",
        "Thrusting Sword": "细剑",
        "Jewellery": "首饰",
        "One Handed Melee": "单手近战",
        "Two Handed Melee": "双手近战",
        "Graft": "移植物",
        "No league": "无联盟",
        # 联盟名：按 poedb 中文 League 列表翻译；已有中文译名（夺宝/墓地/猛攻(辅)/暴走/伏击/菌潮/庄园）不覆盖。
        # poedb 未给出中文（Covens / Talisman 系列 / Race Events）的保留英文原样。
        "Abyss": "深渊",
        "Affliction": "迷虫之雾",
        "Allflame": "永火之咒",
        "Anarchy": "混乱",
        "Ancestor": "命运试炼",
        "Bestiary": "猎魔",
        "Betrayal": "背叛者",
        "Beyond": "超越",
        "Bloodlines": "血族",
        "Breach": "裂隙",
        "Crucible": "古神熔炉",
        "Delirium": "惊悸迷雾",
        "Delve": "地心探索",
        "Domination": "支配",
        "Expedition": "先祖秘藏",
        "Harbinger": "先驱",
        "Incursion": "穿越",
        "Invasion": "侵略",
        "Kalandra": "卡兰德",
        "Legion": "军团",
        "Mercenaries of Trarthus": "佣兵",
        "Mirage": "沙海幻境",
        "Nemesis": "复仇",
        "Perandus": "普兰德斯",
        "Ritual": "驱灵仪式",
        "Sanctum": "圣地",
        "Settlers": "君锋城下",
        "Settlers of Kalguur": "君锋城下",
        "Synthesis": "虚空忆境",
        "Tempest": "风暴",
        "Torment": "苦痛",
        "Ultimatum": "致命贪婪",
        "Warbands": "军团",
        # 各页面下拉框补齐（2026-12-02 全量排查）
        # 物品库「可获得 / 条件」筛选
        "Any source": "任意来源",
        "Unobtainable": "无法获得",
        "Vendor Recipe": "商店配方",
        "Upgraded": "升级获得",
        "Boss Item": "首领掉落",
        "Core Drop Pool": "核心掉落池",
        "Current level": "当前等级",
        "Current attributes": "当前属性",
        "Current useable": "当前可用",
        "Relic": "遗物",
        # 制作物品稀有度（带颜色码前缀，I18n 会剥离后查主体）
        "Catalyst": "催化剂",
        "Abrasive (Attack)": "研磨催化剂(攻击)",
        "Accelerating (Speed)": "加速催化剂(速度)",
        "Dextral (Suffix)": "右旋催化剂(后缀)",
        "Fertile (Life & Mana)": "丰沃催化剂(生命&魔力)",
        "Imbued (Caster)": "灌注催化剂(施法)",
        "Intrinsic (Attribute)": "内在催化剂(属性)",
        "Noxious (Physical & Chaos Damage)": "有害催化剂(物理伤害&混沌伤害)",
        "Prismatic (Resistance)": "棱光催化剂(抗性)",
        "Sinistral (Prefix)": "左旋催化剂(前缀)",
        "Tempering (Defense)": "回火催化剂(防御)",
        "Turbulent (Elemental)": "猛烈催化剂(元素伤害)",
        "Unstable (Critical)": "不稳定的催化剂(暴击)",
        # 导入页
        "Import to a new build": "导入到新构筑",
        "Import as comparison": "作为对比导入",
        "Sony": "索尼",
        # 交易查询 / 永恒珠宝搜索交易类型
        "Any (includes offline)": "任意（包括离线）",
        "In person (online in league)": "当面交易（联盟在线）",
        "Instant buyout and in person": "即时买断及当面交易",
        # 交易查询生成器：附魔/涂油与殿下词缀处理方式
        "Copy Current": "复制当前",
        "Keep": "保留",
        "Keep regular": "保留常规",
        "Keep regular+presence": "保留常规+存在",
        # 召唤物搜索与排序
        "Both": "两者",
        "Sort by Names": "按名称排序",
        "Sort by Life + ES": "按生命+能量护盾排序",
        "Sort by Attack Speed": "按攻击速度排序",
        "Sort by Base Damage": "按基础伤害排序",
        "Sort by Fire Resistance": "按火焰抗性排序",
        "Sort by Cold Resistance": "按冰霜抗性排序",
        "Sort by Lightning Resistance": "按闪电抗性排序",
        "Sort by Chaos Resistance": "按混沌抗性排序",
        "Sort by Total Resistance": "按总抗性排序",
        "Sort by Movement Speed": "按移动速度排序",
        # 节点强度面板筛选 / 另存为排序 / 队伍导出目标
        "Show Unallocated": "显示未分配",
        "Show Unallocated & Clusters": "显示未分配与集群",
        "Show Allocated": "显示已分配",
        "Sort By Last Edited": "按最后编辑排序",
        "EnemyConditions": "敌人条件",
        "EnemyMods": "敌人词缀",
        "Aura and Buff Skills": "光环与增益技能",
    },
    "tree_names.lua": {
        # 官方天赋树/国服 cn/tree_dn.csv 均为「腐化」；原「堕道」用于物品库会与获取来源混淆。
        "Corruption": "腐化",
    },
    "ConfigOptions.lua": {
        "# of Brine Charges (if not maximum):": "盐水充能数量（若非上限）：",
        "# of Fleshrend stacks on enemy:": "敌人身上的裂肉层数：",
        "Do you use Brine Charges?": "你是否使用盐水充能？",
        "Have you used a Retaliation Skill Recently?": "你近期是否使用过反击技能？",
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
        # 内脏（Viscera）词缀：按 poedb 国服 Viscera 页中英同物品同档位精确配对修正。
        # 原先为逐词机翻，语序错乱/残留英文，这里钉住为官方译文。
        "Enemies you Blind while in Sand Stance take {0}% increased Damage":
            "被你在沙姿态下致盲的敌人承受的伤害提高 {0}%",
        "{0}% increased Damage while Blind": "被致盲时，伤害提高 {0}%",
        "{0}% increased Damage while Bleeding": "流血时，伤害提高 {0}%",
        "Hits have {0}% chance to treat Enemy Monster Lightning Resistance values as inverted":
            "击中有 {0}% 的几率将敌方怪物的闪电抗性视作反转",
        "Hits have {0}% chance to treat Enemy Monster Fire Resistance values as inverted":
            "击中有 {0}% 的几率将敌方怪物的火焰抗性视作反转",
        "Hits have {0}% chance to treat Enemy Monster Cold Resistance values as inverted":
            "击中有 {0}% 的几率将敌方怪物的冰霜抗性视作反转",
        "Minions are Aggressive if you've used a Minion Skill Recently":
            "若你近期使用了召唤生物技能，则召唤生物转为侵略",
        "{0}% more Damage against Undead Monsters": "对亡灵怪物造成的伤害总增 {0}%",
        "Kill Undead Enemies that have 15% or lower Life when Hit by your Skills":
            "使用技能击中时，击败生命不高于 15% 的亡灵敌人",
        "{0}% of Damage from Hits is taken from your Damagable Minions' Life before you":
            "受到击中伤害的 {0}% 优先由可受伤的召唤生物承受",
        "Debilitate Enemies you Hit that are on Full Life for 4 seconds":
            "击中满血的敌人时使其疲惫 4 秒",
        "Enemies near your Banner take {0}% increased Cold Damage":
            "旗帜周围的敌人承受的冰霜伤害提高 {0}%",
        "Enemies near your Banner take {0}% increased Fire Damage":
            "旗帜周围的敌人承受的火焰伤害提高 {0}%",
        "Your chance to cause monsters to Flee on Hit is also chance to Terrify Monsters on Hit":
            "击中怪物时，使怪物逃跑的几率等同于惊吓怪物的几率",
        "Petrification on you expires {0}% faster": "你身上的石化效果消减速度加快 {0}%",
        "Eat a Soul when you Consume the corpse of a Rare Monster":
            "消耗稀有怪物的灵柩时吞噬一个灵魂",
        "Iron Flasks applied to you have {0}% increased Effect":
            "你身上的坚铁药剂效果提高 {0}%",
        "Every second, inflict Withered on Enemies within 6 metres for 5 seconds":
            "每秒对 6 米范围内的敌人施加死亡凋零，持续 5 秒",
        "Every 3 seconds, Consume a Corpse within 5 metres to Recover {0}% of Life":
            "每 3 秒消耗 5 米范围内的一个灵柩，并回复 {0}% 的生命",
        "Every 3 seconds, Consume a Corpse within 5 metres to Recover {0}% of Mana":
            "每 3 秒消耗 5 米范围内的一个灵柩，并回复 {0}% 的魔力",
        # 内脏 implicit 实际显示固定范围值；numericTemplate 会把 3/5/(2-3) 全部占位，
        # 模板含两个固定数字时无法命中，因此补精确范围 key。
        "Every 3 seconds, Consume a Corpse within 5 metres to Recover (2-3)% of Life":
            "每 3 秒消耗 5 米范围内的一个灵柩，并回复 (2-3)% 的生命",
        "Every 3 seconds, Consume a Corpse within 5 metres to Recover (2-3)% of Mana":
            "每 3 秒消耗 5 米范围内的一个灵柩，并回复 (2-3)% 的魔力",
        "Every 3 seconds, Consume a Corpse within 5 metres to Recover (4-5)% of Life":
            "每 3 秒消耗 5 米范围内的一个灵柩，并回复 (4-5)% 的生命",
        "Every 3 seconds, Consume a Corpse within 5 metres to Recover (4-5)% of Mana":
            "每 3 秒消耗 5 米范围内的一个灵柩，并回复 (4-5)% 的魔力",
        # 破面半身像（Defaced Bust）
        "{0}% chance to gain an Endurance Charge when you Stun an Enemy with a Melee Hit":
            "你近战命中并晕眩敌人时，有 {0}% 的几率获得 1 个耐力球",
        # 古灵躯干（Gemling Torso）
        "{0}% increased Evasion Rating from Equipped Body Armour":
            "来自你身体护甲的闪避值提高 {0}%",
        # 龙蜥之眼（Chimeral Eye）
        "Grants Level 20 Petrification Statue":
            "赋予 20 级 召唤石化雕像",
        # 希鲁斯之首（Sirus' Head）
        "Enemies you Kill have a {0}% chance to Explode, dealing a tenth of their maximum Life as Damage of a Random Element":
            "你击败的敌人有 {0}% 的几率爆炸，造成等同于其生命上限十分之一的随机元素伤害",
        # 跨两行 implicit：PoB 把一条完整词缀拆成两行存储，第一行译成完整句，
        # 第二行由 I18n.IsMergeContinuation 在绘制层跳过，避免显示成两行。
        "You cannot be Stunned if you've been Stunned or Blocked":
            "若过去的 2 秒内你被晕眩或格挡了晕眩攻击，你将无法再被晕眩",
        "{0}% chance that if you would gain Power Charges, you instead gain up to":
            "当你可能获得暴击球时，有 {0}% 的几率直接获得等同于暴击球上限数量的暴击球",
        "Enemies within 6 metres of corpses you spawned Recently":
            "你近期生成的灵柩 6 米范围内的敌人，生命回复速度降低 100%",
        "Increases and Reductions to Mana Regeneration Rate also apply to Energy":
            "魔力回复速度的提高和降低也按 (10-15)% 的数值作用于能量护盾充能速度",
        "Bleeding Enemies you Kill Explode, dealing {0}% of":
            "击败流血的敌人时产生爆炸，造成等同其 {0}% 最大生命的物理伤害",
    },
}

# ---------------------------------------------------------------------------
# 创建物品弹窗「类型」下拉框：Data.lua 会把 base.type + base.subType 拼成
# "Body Armour: Armour/Energy Shield" 这类 key。I18n 的「固定标签 + 动态后缀」
# 规则只翻译冒号前的标签，冒号后的子类保持英文；这里按国服 cn/GUI.csv、
# cn/Test.csv 与 poedb 中文页补齐完整组合。
# ---------------------------------------------------------------------------
_CRAFT_TYPE_NAMES = {
    "Amulet": "项链",
    "Body Armour": "胸甲",
    "Boots": "鞋子",
    "Dagger": "匕首",
    "Flask": "药剂",
    "Gloves": "手套",
    "Helmet": "头盔",
    "Jewel": "珠宝",
    "One Handed Sword": "单手剑",
    "Shield": "盾牌",
    "Staff": "长杖",
}
_CRAFT_TYPE_SUBTYPES = {
    "Amulet": ["Talisman"],
    "Body Armour": ["Armour", "Armour/Energy Shield", "Armour/Evasion", "Armour/Evasion/Energy Shield", "Energy Shield", "Evasion", "Evasion/Energy Shield"],
    "Boots": ["Armour", "Armour/Energy Shield", "Armour/Evasion", "Energy Shield", "Evasion", "Evasion/Energy Shield", "Ward"],
    "Dagger": ["Rune Dagger"],
    "Flask": ["Hybrid", "Life", "Mana", "Utility"],
    "Gloves": ["Armour", "Armour/Energy Shield", "Armour/Evasion", "Energy Shield", "Evasion", "Evasion/Energy Shield", "Ward"],
    "Helmet": ["Armour", "Armour/Energy Shield", "Armour/Evasion", "Energy Shield", "Evasion", "Evasion/Energy Shield", "Ward"],
    "Jewel": ["Abyss", "Blightcore", "Charm", "Cluster", "Timeless"],
    "One Handed Sword": ["Thrusting"],
    "Shield": ["Armour", "Armour/Energy Shield", "Armour/Evasion", "Energy Shield", "Evasion", "Evasion/Energy Shield"],
    "Staff": ["Warstaff"],
}
_CRAFT_SUBTYPE_NAMES = {
    "Talisman": "魔符",
    "Armour": "护甲",
    "Armour/Energy Shield": "护甲/能量护盾",
    "Armour/Evasion": "护甲/闪避",
    "Armour/Evasion/Energy Shield": "护甲/闪避/能量护盾",
    "Energy Shield": "能量护盾",
    "Evasion": "闪避",
    "Evasion/Energy Shield": "闪避/能量护盾",
    "Ward": "结界",
    "Rune Dagger": "符文匕首",
    "Hybrid": "复合",
    "Life": "生命",
    "Mana": "魔力",
    "Utility": "功能",
    "Abyss": "深渊",
    "Blightcore": "菌丝核心",
    "Charm": "咒符",
    "Cluster": "星团",
    "Timeless": "永恒",
    "Thrusting": "细剑",
    "Warstaff": "战杖",
}
ENTRIES.setdefault("TabExtras.lua", {}).update({
    f"{mainType}: {subType}": f"{mainZh}: {_CRAFT_SUBTYPE_NAMES[subType]}"
    for mainType, mainZh in _CRAFT_TYPE_NAMES.items()
    for subType in _CRAFT_TYPE_SUBTYPES[mainType]
})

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
