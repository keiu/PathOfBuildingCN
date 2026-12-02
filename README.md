# Path of Building Community
## Welcome to Path of Building, an offline build planner for Path of Exile!

<p float="middle">
  <img alt="Tree tab" src="https://github.com/user-attachments/assets/0826b7ab-84ba-440f-be52-2f216f13e75c" width="48%" />
  <img alt="Items tab" src="https://github.com/user-attachments/assets/e5af1326-7e22-43d8-ab12-aa5500da611a" width="48%" />
</p>
# 简中汉化新增与修改文件清单

> 对比基线：`update/`（上游原版未翻译文件）；已过滤用户 BD、设置、字体中间包与备份目录。
>
> <a href ="tools/zh_changed_files.md">简中汉化新增与修改文件清单</a>
> <a href ="tools/ZH_SCRIPTS_GUIDE.md">简中汉化脚本使用说明</a>

## 一、源码（src/）

| 文件名                                                       | 说明                                                         |
| ------------------------------------------------------------ | ------------------------------------------------------------ |
| `Data/TimelessJewelData/BrutalRestraint.bin`                 | 永恒珠宝查找数据（编译后的目标节点缓存）                     |
| `Data/TimelessJewelData/ElegantHubris.bin`                   | 永恒珠宝查找数据（编译后的目标节点缓存）                     |
| `Data/TimelessJewelData/LethalPride.bin`                     | 永恒珠宝查找数据（编译后的目标节点缓存）                     |
| `Modules/I18n.lua`                                           | 新增核心：绘制层翻译 hook、动态文本规则、中文搜索/反查；所有词典的装载入口 |
| `Modules/I18n/zh_CN/ActiveSkillGemStatDescriptions.lua`      | 新增词典：主动技能宝石描述                                   |
| `Modules/I18n/zh_CN/Ascendancy_Class.lua`                    | 新增词典：职业与升华名称                                     |
| `Modules/I18n/zh_CN/AuraSkillStatDescriptions.lua`           | 新增词典：光环技能描述                                       |
| `Modules/I18n/zh_CN/BannerAuraSkillStatDescriptions.lua`     | 新增词典：战旗光环描述                                       |
| `Modules/I18n/zh_CN/Bases.lua`                               | 新增词典：装备基底名称（含 Viscera 内脏基底）                |
| `Modules/I18n/zh_CN/BeamSkillStatDescriptions.lua`           | 新增词典：光束技能描述                                       |
| `Modules/I18n/zh_CN/BrandSkillStatDescriptions.lua`          | 新增词典：烙印技能描述                                       |
| `Modules/I18n/zh_CN/BuffSkillStatDescriptions.lua`           | 新增词典：增益技能描述                                       |
| `Modules/I18n/zh_CN/CalcTips.lua`                            | 新增词典：计算页 tooltip、公式行、最大承受明细表与动态片段   |
| `Modules/I18n/zh_CN/CalcsLists.lua`                          | 新增词典：计算页 BuffList/CombatList/CurseList 逐段词条      |
| `Modules/I18n/zh_CN/Common.lua`                              | 新增词典：通用 UI：按钮、弹窗、腐化/涂油、买同款标签与提示   |
| `Modules/I18n/zh_CN/ConfigOptions.lua`                       | 新增词典：配置选项页全部标签与说明                           |
| `Modules/I18n/zh_CN/CurseSkillStatDescriptions.lua`          | 新增词典：诅咒技能描述                                       |
| `Modules/I18n/zh_CN/DebuffSkillStatDescriptions.lua`         | 新增词典：减益技能描述                                       |
| `Modules/I18n/zh_CN/DisplayStats.lua`                        | 新增词典：显示属性标签（tooltip 比较数值行）                 |
| `Modules/I18n/zh_CN/GemDescriptions.lua`                     | 新增词典：宝石技能描述（国服 poedb）                         |
| `Modules/I18n/zh_CN/GemStatDescriptions.lua`                 | 新增词典：辅助/宝石词缀描述                                  |
| `Modules/I18n/zh_CN/Gems.lua`                                | 新增词典：宝石名称与 tag                                     |
| `Modules/I18n/zh_CN/GraftStatDescriptions.lua`               | 新增词典：移植技能描述                                       |
| `Modules/I18n/zh_CN/MinionAttackSkillStatDescriptions.lua`   | 新增词典：召唤物攻击技能描述                                 |
| `Modules/I18n/zh_CN/MinionSkillStatDescriptions.lua`         | 新增词典：召唤物技能描述                                     |
| `Modules/I18n/zh_CN/MinionSpellDamageSkillStatDescriptions.lua` | 新增词典：召唤物法术伤害描述                                 |
| `Modules/I18n/zh_CN/MinionSpellSkillStatDescriptions.lua`    | 新增词典：召唤物法术技能描述                                 |
| `Modules/I18n/zh_CN/MonsterStatDescriptions.lua`             | 新增词典：怪物词缀描述                                       |
| `Modules/I18n/zh_CN/OfferingSkillStatDescriptions.lua`       | 新增词典：奉献技能描述                                       |
| `Modules/I18n/zh_CN/SecondaryDebuffSkillStatDescriptions.lua` | 新增词典：次级减益描述                                       |
| `Modules/I18n/zh_CN/SingleMinionSpellSkillStatDescriptions.lua` | 新增词典：单体召唤法术描述                                   |
| `Modules/I18n/zh_CN/StatDescriptions.lua`                    | 新增词典：skill_stat_descriptions 词缀描述                   |
| `Modules/I18n/zh_CN/StatDescriptionsMain.lua`                | 新增词典：stat_descriptions 主词缀描述（含人工校对新机制）   |
| `Modules/I18n/zh_CN/TabExtras.lua`                           | 新增词典：计算页/属性页表头、列标题与综合标签                |
| `Modules/I18n/zh_CN/Tabs.lua`                                | 新增词典：左侧/顶部 Tab 标签与技能页固定标签                 |
| `Modules/I18n/zh_CN/TimelessJewels.lua`                      | 新增词典：军团/深渊珠宝节点名与描述                          |
| `Modules/I18n/zh_CN/TinctureStatDescriptions.lua`            | 新增词典：酊剂词缀描述                                       |
| `Modules/I18n/zh_CN/Uniques.lua`                             | 新增词典：传奇装备名称与「传奇名, 基底名」合成 key           |
| `Modules/I18n/zh_CN/VariableDurationSkillStatDescriptions.lua` | 新增词典：可变持续时间技能描述                               |
| `Modules/I18n/zh_CN/flavour.lua`                             | 新增词典：装备风味文本                                       |
| `Modules/I18n/zh_CN/recipe.lua`                              | 新增词典：涂油配方（tree.lua nodes.recipe）                  |
| `Modules/I18n/zh_CN/tree_flavour.lua`                        | 新增词典：天赋节点风味文本                                   |
| `Modules/I18n/zh_CN/tree_names.lua`                          | 新增词典：天赋节点名称                                       |
| `Modules/I18n/zh_CN/tree_reminder.lua`                       | 新增词典：天赋提示说明                                       |
| `Modules/I18n/zh_CN/tree_stats.lua`                          | 新增词典：天赋节点属性                                       |
| `Modules/I18n/zh_CN/unique_mods.lua`                         | 新增词典：传奇专属词缀（StatDescriptions 未覆盖部分）        |
| `Classes/CompareBuySimilar.lua`                              | 买同款窗口汉化；Realm 增加 PC国服，国际服链接保持不变        |
| `Classes/EditControl.lua`                                    | UTF-8/GBK 输入归一化；移除粘贴路径的 gsub，修复中文变 ??     |
| `Classes/GemSelectControl.lua`                               | 宝石选择支持中文搜索（中文反查英文 key）                     |
| `Classes/GemTooltip.lua`                                     | 宝石 description 绘制前翻译，解决换行描述不生效              |
| `Classes/ItemDBControl.lua`                                  | 物品库中文搜索：反查词典英文 key 再过滤 item.name            |
| `Classes/PassiveTreeView.lua`                                | 天赋树中文搜索匹配修复（布尔判断与大小写查询）               |
| `Classes/SkillListControl.lua`                               | 技能组标签按逗号拆分逐段翻译，保留分隔符与状态标记           |
| `Classes/SkillsTab.lua`                                      | 技能提示框静态片段与技能名逐段 tr() 翻译                     |
| `Classes/TimelessJewelListControl.lua`                       | 永恒珠宝结果 tooltip 逐段翻译，补 t_insert 局部声明          |
| `Classes/Tooltip.lua`                                        | AddLine 对含换行的整串文本先翻译，避免拆行后漏译             |
| `Launch.lua`                                                 | 启动时尽早载入 I18n 模块，确保在其它模块绘制前装好 hook      |
| `Modules/AddImplicitPopup.lua`                               | 添加基底弹窗缺少 data.itemMods 时的 nil 守卫，避免崩溃       |
| `Modules/StatDescriber.lua`                                  | 词缀描述在 gsub 前先经 I18n.T 翻译                           |

## 二、运行时（runtime/）

| 文件名                              | 说明                                                         |
| ----------------------------------- | ------------------------------------------------------------ |
| `SimpleGraphic/Fonts/*`（63 个）    | 中文字体包：7 字族 × 8 字号，覆盖全部译文字符                |
| `*.dll`（24 个）                    | 运行库同步，其中 `SimpleGraphic.dll` 为自定义 UTF-8 输入/中文码位补丁版 |
| `SimpleGraphic/SimpleGraphic.cfg`   | 运行时新增（汉化字体/补丁产物）                              |
| `SimpleGraphic/install_cn_fonts.py` | 运行时新增（汉化字体/补丁产物）                              |

## 三、维护工具（tools/）

| 文件名                                          | 说明                                                         |
| ----------------------------------------------- | ------------------------------------------------------------ |
| `tools/_test_chinese_search.py`                 | 回归：天赋/宝石/物品中文搜索                                 |
| `tools/_test_i18n_case.py`                      | 回归：小写字幕回退翻译                                       |
| `tools/_test_incoming_damage.py`                | 回归：最大承受、公式行、标签、每秒行等动态文本               |
| `tools/_test_paste_utf8.py`                     | 回归：编辑框粘贴 UTF-8/GBK 中文                              |
| `tools/_test_trade_url.py`                      | 回归：买同款国服/国际服 URL                                  |
| `tools/_test_update_guard.py`                   | 回归：发布版自动更新跳过汉化文件                             |
| `tools/add_manual_stat_translations.py`         | 用户人工提供的 4 条新机制词缀（幂等）                        |
| `tools/add_viscera_names.py`                    | Viscera 基底名，从 poedb 中英页配对生成                      |
| `tools/fill_mods_from_poedb_modifiers.py`       | 用 poedb Modifiers 页面补物品词缀                            |
| `tools/fill_stat_descriptions_main_official.py` | 按官方源补 stat_descriptions 未译词缀                        |
| `tools/fill_unique_mods_from_official.py`       | 从 Unique 数据补入官方词缀模板/整行词条                      |
| `tools/final_check.py`                          | 词典译文字符与当前字体包码位覆盖校验（缺字检查）             |
| `tools/fix_machine_translations_official.py`    | 按官方源修正含英文残词/机翻句式的词条                        |
| `tools/fix_stat_descriptions_official.py`       | 按国服天赋树官方译文修正 skill_stat_descriptions             |
| `tools/fix_unique_poedb_exact.py`               | poedb Unique_item 同 ID 同序号精确配对修正传奇词缀           |
| `tools/patch_dll_utf8_input.py`                 | 64 位 SimpleGraphic.dll UTF-8 输入补丁                       |
| `tools/retranslate_all_dicts_priority.py`       | 按官方天赋树 > poedb > cn 优先级全量重修正词典               |
| `tools/sync_zh_to_release.py`                   | 把 src 汉化同步到发布目录；含自动更新守卫与发布版校验        |
| `tools/zh_apply_corrections.py`                 | 集中幂等应用零散手工词典修正（倍率→加成、Crit Multiplier、涂油/腐化/买同款等） |
| `tools/zh_pipeline.py`                          | 本脚本：检查/应用修正/校验/同步发布版/变更清单一键入口       |

## 四、发布目录（PathOfBuildingCommunityCN/）

由 `tools/sync_zh_to_release.py` 自动同步：词典核心与 42 个词典、13 个 Lua 修改、补丁版 DLL、中文字体、自动更新守卫；每次覆盖前备份到 `_zh_sync_backup_<时间戳>/`。





### Features

* Comprehensive offence + defence calculations:
  * Calculate your skill DPS, damage over time, life/mana/ES totals and much more!
  * Can factor in auras, buffs, charges, curses, monster resistances and more, to estimate your effective DPS
  * Also calculates life/mana reservations
  * Shows a summary of character stats in the side bar, as well as a detailed calculations breakdown tab which can show you how the stats were derived
  * Supports all skills and support gems, and most passives and item modifiers
    * Throughout the program, supported modifiers will show in blue and unsupported ones in red
  * Full support for minions
  * Support for party play and support builds
* Passive skill tree planner:
  * Support for jewels including most radius/conversion and timeless jewels
  * Features alternate path tracing (mouse over a sequence of nodes while holding shift, then click to allocate them all)
  * Fully integrated with the offence/defence calculations; see exactly how each node will affect your character!
  * Can import PathOfExile.com and PoEPlanner.com passive tree links; links shortened with PoEURL.com also work
* Skill planner:
  * Add any number of main or supporting skills to your build
  * Supporting skills (auras, curses, buffs) can be toggled on and off
  * Automatically applies Socketed Gem modifiers from the item a skill is socketed into
  * Automatically applies support gems granted by items
* Item planner:
  * Add items from in game by copying and pasting them straight into the program!
  * Automatically adds quality to non-corrupted items
  * Search the trade site for the most impactful items
  * Fully integrated with the offence/defence calculations; see exactly how much of an upgrade a given item is!
  * Contains a searchable database of all uniques that are currently in game (and some that aren't yet!)
    * You can choose the modifier rolls when you add a unique to your build
    * Includes all league-specific items and legacy variants
  * Features an item crafting system:
    * You can select from any of the game's base item types
    * You can select prefix/suffix modifiers from lists
    * Custom modifiers can be added, with Master and Essence modifiers available
  * Also contains a database of rare item templates:
    * Allows you to create rare items for your build to approximate the gear you will be using
    * Choose which modifiers appear on each item, and the rolls for each modifier, to suit your needs
    * Has templates that should cover the majority of builds
* Other features:
  * You can import passive tree, items, and skills from existing characters
  * Share builds with other users by generating a share code
  * Automatic updating; most updates will only take a couple of seconds to apply

## Download
Head over to the [Releases](https://github.com/PathOfBuildingCommunity/PathOfBuilding/releases) page to download the install wizard or portable zip.

## Changelog
You can find the full version history [here](CHANGELOG.md).

## Contribute
You can find instructions on how to contribute code and bug reports [here](CONTRIBUTING.md).

## Licence
[MIT](https://opensource.org/licenses/MIT)

For 3rd-party licences, see [LICENSE](LICENSE.md).
The licencing information is considered to be part of the documentation.