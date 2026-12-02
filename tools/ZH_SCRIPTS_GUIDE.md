# 简中汉化脚本使用说明

> 适用对象：手里有**未翻译的 PoB 原版文件**（与本仓库 `update/src`、`update/runtime` 一致），  
> 想使用这套脚本维护 / 升级简体中文汉化的人。
>
> 重要定位：**这些脚本不是“给一个英文目录就能全自动翻译”的转换器**。  
> 它们是一套“汉化工作区维护工具”：词典生成、官方译文覆盖、手工修正固化、字体检查、  
> 发布版同步都靠脚本；但 I18n 核心、绘制 hook、中文搜索、各类 UI 补丁是已经写好的 Lua 代码，  
> 必须随工作区一起交付。

---

## 一、先准备目录

推荐目录结构（把整个工作区复制到机器上）：

```
PathOfBuilding-dev/
├─ src/                      ← 已汉化源码（I18n.lua 多语言加载器 + I18n/zh_CN/ 42 个词典 + 13 个改动 Lua）
├─ runtime/                  ← 补丁版 SimpleGraphic.dll + 中文字体
├─ tools/                    ← 全部脚本 + 官方数据缓存 + cn/*.csv
├─ PathOfBuildingCommunityCN/← 发布版（由脚本同步生成，可删除后重建）
└─ update/                   ← 【原/新版】未翻译文件：update/src、update/runtime
```

已有原版，只需：

1. 把原版中的 `src/` 整个覆盖到 `update/src/`；
2. 把原版中的 `runtime/` 整个覆盖到 `update/runtime/`；
3. **不要动 `src/`、`runtime/`、`tools/`**——这些才是汉化成果。

> 如果原版和当前 `update/` 完全一致（你确认过），第 1、2 步可以跳过。  
> `update/` 只用于：① 统计新增/修改文件；② 检查发布版补丁锚点是否来自同一版本。

---

## 二、环境要求

| 项目     | 要求                                             |
| ------ | ---------------------------------------------- |
| Python | 3.8+（脚本用 `pathlib`、`dict[str, ...]` 注解）        |
| 依赖     | `pip install lupa`（Lua 语法校验与回归测试需要）            |
| 系统     | Windows，64 位（补丁版 `SimpleGraphic.dll` 只支持 64 位） |
| 字体源    | `C:/Windows/Fonts/msyh.ttc`（仅在需要重新生成字体时用）      |

---

## 三、最常用的三条命令

全部在**仓库根目录**执行：

```bash
# 1) 全量检查：手工修正是否齐全、Lua 语法、字体缺字、8 组回归测试、发布版一致性
python tools/zh_pipeline.py --check

# 2) 应用修正并同步到发布版（日常最常用）
python tools/zh_pipeline.py --apply

# 3) 重新生成“新增/修改文件清单”（基于 update/ 原版基线）
python tools/zh_pipeline.py --report
```

`--apply` 做完会提示重启 `PathOfBuilding.exe`。  
开发模式（devMode）按 **F5** 热重载 Lua；发布版必须**重启 exe**。

---

## 四、多语言目录与新增语言

词典已按语言隔离，核心加载器只有一份：

```
src/Modules/I18n.lua            ← 多语言加载器（选 LOCALE + 绘制 hook + 动态规则）
src/Modules/I18n/zh_CN/*.lua    ← 简体中文 42 个分类词典
```

`I18n.lua` 顶部控制语言目录：

```lua
local LOCALE = _G.I18N_LOCALE or "zh_CN"
local DICT_PREFIX = "Modules/I18n/" .. LOCALE .. "/"
```

新增繁体中文或其他语言：

1. 复制 `src/Modules/I18n/zh_CN/` 为新目录，例如 `src/Modules/I18n/zh_TW/`；目录名就是语言标识。
2. 只改各词典的**译文 value**，英文 key 保持原样（搜索反查依赖英文 key）。
3. 切换语言二选一：
   - 改 `I18n.lua` 中 `LOCALE` 的默认值 `"zh_CN"`；
   - 或在载入 I18n 之前设置 `_G.I18N_LOCALE = "zh_TW"`（例如 `src/Launch.lua` 调用 `LoadModule("Modules/I18n")` 之前）。
4. 重新生成字体（见后文字体章节），否则新语种字符会显示 `[U+XXXX]`。
5. 工具脚本目前默认指向 `zh_CN`：如需维护新语言，把 `tools/` 下对应脚本的词典目录常量  
   （`i18n_dict.py` 的 `DICT_DIR`、`add_unique_mods.py` 的 `I18N_DIR`、`zh_apply_corrections.py` 的 `DICT_DIR`、`fontgen/gen_font.py` 的默认路径等）改为新目录；  
   发布版同步还要改 `sync_zh_to_release.py` 里的 `dict_dir` 与 `sync_tree` 目标路径。

> 发布版同样按语言隔离：`Modules/I18n/zh_CN/`。`sync_zh_to_release.py` 会把核心和词典目录一起复制过去。

---

## 五、升级到新赛季 / 上游更新时怎么做

上游 PoB 更新后，发布版文件会被新版本覆盖，汉化可能退回英文。处理顺序：

1. **更新原版基线**：把新版本原版的 `src/`、`runtime/` 覆盖到 `update/` 下。
2. **同步汉化代码到新 src**：
   - `src/Modules/I18n.lua` 和 `src/Modules/I18n/zh_CN/*.lua` 是独立文件，不会被上游覆盖，保留即可；
   - `src/Classes/*.lua`、`src/Launch.lua`、`src/Modules/StatDescriber.lua`、`src/Modules/AddImplicitPopup.lua`  
     这些是手工改动文件，上游新版可能改了行号/上下文。先运行  
     `python tools/zh_pipeline.py --check`，看“源码关键改动检查”和 Lua 语法是否通过。
3. **同步发布版**：
   ```bash
   python tools/zh_pipeline.py --apply
   ```
   脚本会：
   - 把词典与核心复制到发布版；
   - 给 `Launch.lua`、`Tooltip.lua`、`SkillsTab.lua` 等打最小补丁（已有标记则跳过）；
   - 安装补丁版 DLL 与中文字体；
   - 校验 `UpdateCheck.lua` 的更新守卫（自动更新时跳过汉化管理文件）。
   - 若补丁锚点未命中，会**明确报错并不写文件**，此时需要对照新版本手动调整  
     `tools/sync_zh_to_release.py` 里的 `PATCHES` / `DIRECT_COPY` / `SENTINELS`。
4. **重启发布版 exe**。

---

## 六、如果要重新生成 / 修正词典

数据源优先级（**用户约定，必须遵守**）：

1. 腾讯国服官方天赋树缓存：`tools/_qq_tree.html` → `tools/data/qq_tree_stats.json`  
   （官方地址：`https://poe.game.qq.com/fullscreen-passive-skill-tree/`）
2. poedb 缓存：`tools/_poedb_*.html`（Unique_item 必须中英页“同 ID + 同词缀序号”精确配对）
3. `cn/*.csv`
4. 三级都未命中：**保留原词条，不自行编造**

常用脚本（都在 `tools/` 下，从仓库根运行）：

| 目的             | 命令                                                  |
| -------------- | --------------------------------------------------- |
| 刷新国服天赋树词缀      | `python tools/extract_qq_tree_stats.py`             |
| 刷新天赋提示文本       | `python tools/extract_qq_tree_reminder.py`          |
| 全词典按官方源重修正     | `python tools/retranslate_all_dicts_priority.py`    |
| 修正传奇词缀机翻       | `python tools/fix_unique_poedb_exact.py`            |
| 修正残留英文机翻句式     | `python tools/fix_machine_translations_official.py` |
| 补回用户人工译文       | `python tools/add_manual_stat_translations.py`      |
| **固化所有零散手工修正** | `python tools/zh_apply_corrections.py`              |
| 缺字检查           | `python tools/final_check.py`                       |

推荐顺序（新赛季重跑时）：

```
生成/补词脚本（fill_* / add_*）
  → fix_unique_poedb_exact.py
  → fix_machine_translations_official.py
  → retranslate_all_dicts_priority.py
  → add_manual_stat_translations.py
  → zh_apply_corrections.py
  → zh_pipeline.py --apply
```

> `zh_apply_corrections.py` 是最后一道保险：倍率→加成、Crit Multiplier、  
> 涂油/腐化/买同款标签、最大承受片段、`Current build:` 等手工结果都写在它的清单里，  
> 重复运行不会重复写入。

---

## 七、字体缺字怎么办

`python tools/final_check.py` 会打印：

```
缺字: 无 —— 全部覆盖
```

如果出现缺字，**禁止改写官方译文为同义词来规避缺字**，必须重生成字体包：

```bash
python tools/fontgen/gen_font.py \
  --font C:/Windows/Fonts/msyh.ttc --index 0 \
  --out runtime/SimpleGraphic/Fonts_CN_compact --compact \
  --families "Bitstream Vera Sans Mono,Fontin Italic,Fontin SmallCaps Italic,Fontin SmallCaps,Fontin,Liberation Sans Bold,Liberation Sans"

python tools/zh_pipeline.py --apply
```

字体生成约 2~3 分钟；`--compact` 需要补丁版引擎（本工作区已具备）。

---

## 八、常见问题

| 现象                                               | 原因 / 处理                                                                                                                        |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `python tools/sync_zh_to_release.py` 报“发现多个发布目录” | 仓库根有多个 `PathOfBuildingCommunity*`。用 `python tools/zh_pipeline.py --apply`，它默认指定 `PathOfBuildingCommunityCN`；或用 `--release` 指定。 |
| 直接运行 `tools/_test_*.py` 报找不到 `../src/...`        | 这些历史脚本用 `os.getcwd()` 定位源码，必须 `cd tools` 后运行。用 `zh_pipeline.py --check` 会自动处理。                                                 |
| 发布版更新后又变英文                                       | 检查 `UpdateCheck.lua` 是否还有 `-- POB_ZH_SYNC: UPDATE_CHECK_ZH_GUARD` 标记；守卫会跳过所有汉化文件与 DLL/字体。                                      |
| 输入中文正常，但粘贴变 `??`                                 | `Classes/EditControl.lua` 的 Ctrl+V 分支不能有 `gsub("[\128-\255]","?")`；`zh_pipeline.py --check` 会检查。                               |
| 天赋搜中文全亮                                          | `Classes/PassiveTreeView.lua` 的 `matchOrPattern(...) ~= nil` 布尔判断必须保留修复。                                                       |
| 买同款想用国服                                          | Realm 选 `PC国服`，脚本只把 host 换成 `https://poe.game.qq.com/`，赛季名（如 `Covens`）沿用，不改国际服链接。                                              |
| 32 位能用吗                                          | 本补丁只做了 64 位；32 位需另行按 `tools/engine-patch/ui_main.cpp.zh.patch` 重新编译。                                                           |
| 改了词典但页面没变                                        | dev 模式按 F5；发布版重启 exe。字体变化必须重启。                                                                                                 |

---

## 九、怎么核对“到底改了哪些文件”

```bash
python tools/zh_pipeline.py --report
```

会生成 `tools/zh_changed_files.md`，左边文件名、右边功能说明，基于 `update/` 原版基线，  
已过滤用户 BD、设置、字体中间包与备份目录。当前统计：

- `src/`：新增 46 个（核心 + 42 词典 + 3 个永恒珠宝缓存），修改 13 个 Lua；
- `runtime/`：中文字体 63 个、运行库 DLL 24 个；
- `tools/`：维护脚本与回归测试。

校验通过的标准：

```
ALL OK
56 个 Lua 语法通过 / 38007 词条 / 字体缺字 0 / 8 组回归全过
发布版同步校验 OK
```

看到这个就可以放心交付。

---

## 十、提交到 GitHub 时该传哪些文件

**不要 `git add -A`**：工作区里有 `update/`（约 834 MB）、发布版（约 966 MB）、字体备份（约 677 MB）等本地产物，  
全部暂存会让仓库爆炸。`.gitignore` 已把它们排除，但请仍按下面显式路径添加。

### 必须提交

```bash
git add .gitignore
git add src/Modules/I18n.lua src/Modules/I18n/zh_CN/*.lua
git add src/Launch.lua src/Modules/AddImplicitPopup.lua src/Modules/StatDescriber.lua
git add src/Classes/Tooltip.lua src/Classes/GemTooltip.lua src/Classes/SkillsTab.lua
git add src/Classes/SkillListControl.lua src/Classes/EditControl.lua
git add src/Classes/GemSelectControl.lua src/Classes/PassiveTreeView.lua
git add src/Classes/ItemDBControl.lua src/Classes/TimelessJewelListControl.lua
git add src/Classes/CompareBuySimilar.lua
git add runtime/SimpleGraphic.dll "runtime/SimpleGraphic/Fonts/"
git add tools/*.py tools/fontgen/*.py tools/engine-patch/
git add tools/data/*.json
git add tools/ZH_SCRIPTS_GUIDE.md tools/zh_changed_files.md
```

说明：

- `src/Modules/I18n/zh_CN/*.lua` 是 42 个简体中文分类词典，必须全部提交；新增语言目录也要一并提交。
- `runtime/SimpleGraphic.dll` 是 64 位 UTF-8 输入 + 中文码位补丁版，没有它中文输入和显示都不正常。
- `runtime/SimpleGraphic/Fonts/` 是已安装的中文字体（7 字族 × 8 字号），没有它译文显示为 `[U+XXXX]`。
- `tools/*.py` 包含生成脚本、修正脚本、8 个回归测试和同步/流水线脚本；  
  `tools/data/*.json` 是官方译文缓存（国服天赋树等），离线也能重跑修正。
- `tools/engine-patch/` 保存 DLL 的源码级修复，便于以后重编译。

### 视情况提交

| 路径                                          | 建议                                                                         |
| ------------------------------------------- | -------------------------------------------------------------------------- |
| `tools/_qq_tree.html`、`tools/_poedb_*.html` | 约 16 MB 的网页缓存；离线重跑需提交，可忽略（自行下载）。                                           |
| `cn/*.csv`                                  | 约 5.7 MB 的翻译中间表；属于数据源之一，建议提交。                                              |
| `src/Data/TimelessJewelData/*.bin`          | 被上游 `.gitignore` 排除的生成缓存；通常不提交，用 `zh_pipeline.py --apply` 时会用到当前工作区里的文件。   |
| `runtime/*.dll`（除 `SimpleGraphic.dll`）      | 24 个运行库 DLL 与 `update/` 基线不同；如果 GitHub 仓库已追踪原版 DLL，**不要**用这些覆盖，除非确认要升级运行库。 |

### 明确不要提交

```
update/                          # 原版基线
PathOfBuildingCommunityCN/       # 生成的发布版（约 966 MB）
_zh_sync_backup_*/               # 同步备份
_dev_upgrade_backup_*/           # 升级备份
tools/backup/                    # 词典备份
tools/_*.png                     # 调试截图
runtime/SimpleGraphic/Fonts_orig_*/
runtime/SimpleGraphic/Fonts_CN*/
runtime/SimpleGraphic/Fonts_CN_compact/   # 字体中间包/备份
src/Builds/、src/Settings.xml、src/i18n_miss.log
```

### 提交前检查

```bash
python tools/zh_pipeline.py --check
git status --short | head -100
```

确认 `git status` 里没有 `update/`、`PathOfBuildingCommunityCN/`、`Fonts_orig_*` 等大目录，再提交：

```bash
git commit -m "zh-CN: 完整简中汉化与维护脚本"
git push
```
