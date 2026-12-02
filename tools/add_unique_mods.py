#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为 Unique 装备专属词缀（StatDescriptions 与数字归一化都未覆盖的）生成词典模块。

策略：
  1. 收集所有词典模块作为术语来源（技能名、辅助名、属性术语）。
  2. 对结构化词缀（"Socketed Gems are Supported by Level N X Support"、
     "Grants Level N X"、"Variant: X"）用规则 + 技能名映射生成。
  3. 其余用增强的句式规则 + TERMS 术语表翻译。
  4. 只保留「无英文残留」且「字体覆盖」的译文；其余跳过保持英文原文
     （PoB 对这些不支持计算的词缀本来就显示英文，跳过不会更差）。

输出：src/Modules/I18n/zh_CN/unique_mods.lua
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import add_stat_descriptions as engine

I18N_DIR = os.path.join(ROOT, 'src', 'Modules', 'I18n', 'zh_CN')
OUT = os.path.join(I18N_DIR, 'unique_mods.lua')
SRC_JSON = os.path.join(ROOT, 'tools', 'data', 'unique_mods_to_translate.json')
TGF = os.path.join(ROOT, 'runtime', 'SimpleGraphic', 'Fonts', 'Liberation Sans.tgf')


def load_all_dict():
    d = {}
    for fn in sorted(os.listdir(I18N_DIR)):
        if not fn.endswith('.lua'):
            continue
        s = open(os.path.join(I18N_DIR, fn), encoding='utf-8').read()
        for k, v in re.findall(r'\["((?:[^"\\]|\\.)*)"\] = "((?:[^"\\]|\\.)*)"', s):
            k = k.replace('\\"', '"').replace('\\\\', '\\')
            v = v.replace('\\"', '"').replace('\\\\', '\\')
            d[k] = v
    return d


def font_chars():
    s = open(TGF, encoding='utf-8', errors='ignore').read()
    return set(int(x, 16) for x in re.findall(r'U\+([0-9A-Fa-f]{4})', s))


def lua_escape(s):
    return s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')


# ---- 结构化词缀的规则翻译 ----
def trans_supported(m, D):
    """Socketed Gems are Supported by Level N X Support"""
    mm = re.match(r'^Socketed Gems are Supported by Level (\d+) (.+) Support$', m)
    if not mm:
        return None
    lvl, name = mm.group(1), mm.group(2)
    zh = D.get(name + ' Support') or D.get(name)
    if not zh:
        return None
    zh = zh.replace('（辅）', '').replace('(辅)', '')
    return '插槽中的宝石被 %s 级的%s辅助' % (lvl, zh)


def trans_grants_level(m, D):
    """Grants Level N X"""
    mm = re.match(r'^Grants Level (\d+) (.+)$', m)
    if not mm:
        return None
    lvl, name = mm.group(1), mm.group(2)
    zh = D.get(name)
    if not zh:
        return None
    return '赋予 %s 级%s' % (lvl, zh)


def trans_grants_summon(m, D):
    """Grants Summon [Greater] Harbinger of X"""
    mm = re.match(r'^Grants Summon (Greater )?Harbinger of (.+)$', m)
    if not mm:
        return None
    greater, name = mm.group(1), mm.group(2)
    name_map = {
        'Brutality': '残暴', 'Directions': '指引', 'Focus': '专注',
        'Storms': '风暴', 'Time': '时间', 'the Arcane': '奥术',
    }
    nzh = name_map.get(name)
    if not nzh:
        return None
    prefix = '高等' if greater else ''
    return '赋予召唤%s先驱之%s' % (prefix, nzh)


def trans_variant(m):
    mm = re.match(r'^Variant: (.+)$', m)
    if not mm:
        return None
    name = mm.group(1)
    vmap = {
        'Current': '当前版本', 'Pre 3.26.0': '3.26.0 之前',
        'Blind': '致盲', 'Crushed': '碾压', 'Quantity': '数量',
        'Skill Effect Duration': '技能效果持续时间', 'Cooldown Recovery': '冷却回复',
        'Curse Effect': '诅咒效果', 'Malediction': '恶咒', 'Aura Effect': '光环效果',
        'Additional Projectile': '额外投射物', 'Minimum Charges': '最低充能',
        'Mana Cost + Reservation': '魔力消耗与保留', '+2 Gems': '+2 宝石',
    }
    zh = vmap.get(name)
    return zh if zh else None


def main():
    D = load_all_dict()
    have = font_chars()
    items = json.load(open(SRC_JSON, encoding='utf-8')) if os.path.exists(SRC_JSON) else []

    # 只用结构化规则翻译（Grants Level / Supported by / Variant / Harbinger），
    # 这些译文质量可靠。其余长句机翻生硬，反而误导，保持英文原文由 PoB 展示。
    rows = []
    for m in items:
        zh = (trans_variant(m) or trans_supported(m, D) or
              trans_grants_level(m, D) or trans_grants_summon(m, D))
        if not zh:
            continue
        if re.search(r'[A-Za-z]{3,}', zh):
            continue
        if any(ord(c) >= 0x80 and ord(c) not in have for c in zh):
            continue
        rows.append((m, zh))

    rows.sort(key=lambda x: x[0])
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('-- Unique 装备专属词缀（StatDescriptions 与数字归一化未覆盖的）\n')
        f.write('-- 由 tools/add_unique_mods.py 生成；仅收录结构化、可可靠翻译的条目\n')
        f.write('--（Grants Level / Supported by / Variant / Harbinger）\n')
        f.write('return {\n')
        for en, zh in rows:
            f.write('\t["%s"] = "%s",\n' % (lua_escape(en), lua_escape(zh)))
        f.write('}\n')
    print('生成 %d 条 -> %s' % (len(rows), OUT))


if __name__ == '__main__':
    import json
    main()
