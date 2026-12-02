# -*- coding: utf-8 -*-
"""验证买同款窗口 trade URL：国服 realm 只换 host（赛季名沿用），国际服保持原样。
直接复现 CompareBuySimilar.buildURL 里的 host/realm/league 拼接逻辑。"""
import re
import sys

SRC = "../src/Classes/CompareBuySimilar.lua"
src = open(SRC, encoding="utf-8").read()

# 从源码里提取关键常量，确保测试与实现同步
cn_host = re.search(r'CN_TRADE_HOST\s*=\s*"([^"]+)"', src).group(1)
cn_display = re.search(r'CN_REALM_DISPLAY\s*=\s*"([^"]+)"', src).group(1)
assert cn_host == "https://poe.game.qq.com/", cn_host
assert cn_display == "PC国服", cn_display
assert "CN_TRADE_LEAGUE" not in src, "国服不应再写死赛季版本号"
# 确认 realm 列表含国服，且国际服三个 realm 保留
realm_list_line = re.search(r'local REALM_LIST\s*=\s*\{([^}]+)\}', src).group(1)
assert "CN_REALM_DISPLAY" in realm_list_line and '"PC"' in realm_list_line
assert '"PS4"' in src and '"Xbox"' in src

API_IDS = {"PC": "pc", "PS4": "sony", "Xbox": "xbox"}

def build(realm_display, league, hashpart):
    is_cn = realm_display == cn_display
    realm = "pc" if is_cn else API_IDS.get(realm_display, "pc")
    host = cn_host if is_cn else "https://www.pathofexile.com/"
    url = host + "trade/search"
    if not is_cn and realm and realm != "pc":
        url += "/" + realm
    url += "/" + league
    url += "/" + hashpart
    return url

h = "H4sIAAAAAAACClWMSwqAMAxE75J18QC9ihSJGj9QbUnSRSne3aqbOqsZmPcKLLtXYgFbQHOkodlNnVBpDZyfHqLu4QQLyEdI3G3kD1K4agyIolaib-jemVf9EOcMl_teSX4yoSkxjp6q6AbB0gGHlgAAAA=="
cases = [
    ("PC国服", "Covens", "https://poe.game.qq.com/trade/search/Covens/" + h),
    ("PC国服", "Standard", "https://poe.game.qq.com/trade/search/Standard/" + h),
    ("PC", "Covens", "https://www.pathofexile.com/trade/search/Covens/" + h),
    ("PS4", "Covens", "https://www.pathofexile.com/trade/search/sony/Covens/" + h),
    ("Xbox", "Standard", "https://www.pathofexile.com/trade/search/xbox/Standard/" + h),
]

failed = 0
for realm, league, expected in cases:
    got = build(realm, league, h)
    ok = got == expected
    failed += not ok
    print(("[OK] " if ok else "[FAIL] ") + realm + "/" + league + " -> " + got)

# 国服不得出现国际服域名；国际服不得出现国服域名
cn = build("PC国服", "Covens", h)
assert "pathofexile.com" not in cn and "Covens" in cn
intl = build("PC", "Covens", h)
assert "poe.game.qq.com" not in intl

if failed:
    print("失败 %d 例" % failed)
    sys.exit(1)
print("全部通过")
