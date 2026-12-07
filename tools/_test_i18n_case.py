"""验证 I18n.T 的大小写回退：全小写 tooltip 文本也能命中词典。"""
import os

from lupa import LuaRuntime

ROOT = os.path.dirname(os.getcwd()).replace('\\', '/')
lua = LuaRuntime(unpack_returned_tuples=True)
lua.execute('''
package.path = "%s/src/?.lua;" .. package.path
ROOT = "%s"
function ConPrintf(...) end
function LoadModule(n) return assert(loadfile(ROOT .. "/src/" .. n .. ".lua"))() end
colorCodes = setmetatable({}, { __index = function() return "^7" end })
launch = { devMode = false }
I18n = require("Modules.I18n")
''' % (ROOT, ROOT))

cases = [
    ('Fire Damage', '火焰伤害'),
    ('fire damage', '火焰伤害'),
    ('FIRE DAMAGE', '火焰伤害'),
    ('^7fire damage', '^7火焰伤害'),
    ('^xFF7700fire damage', '^xFF7700火焰伤害'),
    ('Critical Strike Multiplier', '暴击伤害'),
    ('critical strike multiplier', '暴击伤害'),
    ('This is definitely not in the dictionary 12345', 'This is definitely not in the dictionary 12345'),
]

# 无所遁形（Impossible Escape）：56 个关键天赋变体的 tooltip 整句与风味文本
import json

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
names = json.load(open(os.path.join(TOOLS_DIR, 'data', 'impossible_escape_keystones.json'), encoding='utf-8'))
for en, zh in names.items():
    src = 'Passive Skills in radius of %s can be allocated without being connected to your tree' % en
    cases.append((src, zh + '范围内的天赋技能无需连接到你的天赋树即可配置'))

cases.extend([
    ('She was the last of countless progeny bred to test the limits of limitless power.',
     '她是最后一批被培养来测试无限之力的人选。'),
    ('In the cosmic prison of her birth, her siblings fought each other to the death',
     '在她出生的洪荒监狱里，她的兄弟姐妹为争夺霸权'),
    ('for supremacy. She alone reached her limit... and broke through.',
     '战斗至死。但只有她达到了极限……并完成了突破。'),
])

failed = 0
for src, expected in cases:
    actual = lua.execute('return I18n.T(...)', src)
    ok = actual == expected
    failed += not ok
    print('[%s] %r -> %r (期望 %r)' % ('OK' if ok else 'FAIL', src, actual, expected))

if failed:
    raise SystemExit('%d 个用例失败' % failed)
print('全部通过')
