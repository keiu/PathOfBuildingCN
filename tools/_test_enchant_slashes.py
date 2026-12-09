"""回归测试：附魔弹窗含 '/' 的整串词缀译文。

在 tools/ 目录下运行：python _test_enchant_slashes.py
"""
import json
import sys
from pathlib import Path

from lupa import LuaRuntime

ROOT = str(Path(__file__).resolve().parent.parent).replace("\\", "/")
DATA = Path(__file__).resolve().parent / "data" / "enchant_slash_corrections.json"

PRELUDE = '''
package.path = "%s/src/?.lua;" .. package.path
ROOT = "%s"
function ConPrintf(...) end
function LoadModule(n) return assert(loadfile(ROOT .. "/src/" .. n .. ".lua"))() end
colorCodes = setmetatable({}, { __index = function() return "^7" end })
launch = { devMode = false }
''' % (ROOT, ROOT)


def main():
    failures = []

    def check(cond, msg):
        if not cond:
            failures.append(msg)

    lua = LuaRuntime(unpack_returned_tuples=True)
    lua.execute(PRELUDE + "\nI18n = require('Modules.I18n')")
    T = lua.eval("function(s) return I18n.T(s) end")

    entries = json.loads(DATA.read_text(encoding="utf-8"))["Common.lua"]
    print("词条数:", len(entries))

    samples = {
        "Quality does not increase Defences/Grants +1 to Maximum Life per 2% Quality": "品质不提高防御属性/每 2% 品质 +1 最大生命",
        "Quality does not increase Physical Damage/Grants 1% increased Accuracy per 2% Quality": None,
        "(25-35)% reduced Charges per use/Gains no Charges during Effect": None,
        "+5% chance to Suppress Spell Damage if you've/taken Spell Damage Recently": "若近期承受过法术伤害，则有 +5% 几率压制法术伤害",
    }
    for key, expected in samples.items():
        got = T(key)
        print("%s -> %s" % (key, got))
        check(got != key, "未翻译: " + key)
        if expected is not None:
            check(got == expected, "译文不符: %s -> %s (期望 %s)" % (key, got, expected))

    mismatch = [(k, v, T(k)) for k, v in entries.items() if T(k) != v]
    check(not mismatch, "全量命中差异 %d 条，样例: %s" % (len(mismatch), mismatch[:3]))
    print("全量命中差异:", len(mismatch))

    if failures:
        print("\nFAILED %d" % len(failures))
        for f in failures[:10]:
            print(" ", f)
        sys.exit(1)
    print("\nALL OK")


if __name__ == "__main__":
    main()
