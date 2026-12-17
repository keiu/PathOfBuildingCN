"""回归：四个升华职业名采用国服官方译名，且 Ascendancy_Class / tree_names 两词典一致。

在 tools/ 目录下运行：python _test_ascendancy_names.py
"""
import re
from pathlib import Path

from lupa import LuaRuntime

ROOT = str(Path(__file__).resolve().parent.parent).replace("\\", "/")
failures = []


def check(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)


EXPECTED = {
    "Slayer": "处刑者",
    "Warden": "守望者",
    "Guardian": "守护者",
    "Necromancer": "召唤师",
}

# 1) 两个词典源文件里四个 key 的译文都必须更新，且不能残留旧译名
OLD = {"处刑者": "裂劈", "守望者": "看守", "守护者": "守卫者", "召唤师": "死灵法师"}
for name in ("Ascendancy_Class.lua", "tree_names.lua"):
    text = (Path(ROOT) / "src/Modules/I18n/zh_CN" / name).read_text(encoding="utf-8")
    for en, zh in EXPECTED.items():
        check(
            re.search(r'\["%s"\]\s*=\s*"%s"' % (en, zh), text) is not None,
            "%s: %s = %s" % (name, en, zh),
        )
        check(
            re.search(r'\["%s"\]\s*=\s*"%s"' % (en, OLD[zh]), text) is None,
            "%s: %s 未残留旧译 %s" % (name, en, OLD[zh]),
        )

# 2) 运行时 T() 生效（Ascendancy_Class 与 tree_names 后加载者覆盖，两者须一致）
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
for en, zh in EXPECTED.items():
    got = T(en)
    check(got == zh, "运行时 %s -> %s（期望 %s）" % (en, got, zh))

if failures:
    print("\n失败 %d 项" % len(failures))
    raise SystemExit(1)
print("\n全部通过")
