# 简中汉化新增与修改文件清单

> 对比基线：`update/`（上游原版未翻译文件）；已过滤用户 BD、设置、字体中间包与备份目录。

## 一、源码（src/）

| 文件名 | 说明 |
| --- | --- |
| `Data/TimelessJewelData/BrutalRestraint.bin` | 永恒珠宝查找数据（编译后的目标节点缓存） |
| `Data/TimelessJewelData/ElegantHubris.bin` | 永恒珠宝查找数据（编译后的目标节点缓存） |
| `Data/TimelessJewelData/LethalPride.bin` | 永恒珠宝查找数据（编译后的目标节点缓存） |
| `Modules/I18n.lua` | 新增核心：绘制层翻译 hook、动态文本规则、中文搜索/反查；所有词典的装载入口 |
| `Modules/I18n/zh_CN/ActiveSkillGemStatDescriptions.lua` | 新增词典：主动技能宝石描述 |
| `Modules/I18n/zh_CN/Ascendancy_Class.lua` | 新增词典：职业与升华名称 |
| `Modules/I18n/zh_CN/AuraSkillStatDescriptions.lua` | 新增词典：光环技能描述 |
| `Modules/I18n/zh_CN/BannerAuraSkillStatDescriptions.lua` | 新增词典：战旗光环描述 |
| `Modules/I18n/zh_CN/Bases.lua` | 新增词典：装备基底名称（含 Viscera 内脏基底） |
| `Modules/I18n/zh_CN/BeamSkillStatDescriptions.lua` | 新增词典：光束技能描述 |
| `Modules/I18n/zh_CN/BrandSkillStatDescriptions.lua` | 新增词典：烙印技能描述 |
| `Modules/I18n/zh_CN/BuffSkillStatDescriptions.lua` | 新增词典：增益技能描述 |
| `Modules/I18n/zh_CN/CalcTips.lua` | 新增词典：计算页 tooltip、公式行、最大承受明细表与动态片段 |
| `Modules/I18n/zh_CN/CalcsLists.lua` | 新增词典：计算页 BuffList/CombatList/CurseList 逐段词条 |
| `Modules/I18n/zh_CN/Common.lua` | 新增词典：通用 UI：按钮、弹窗、腐化/涂油、买同款标签与提示 |
| `Modules/I18n/zh_CN/ConfigOptions.lua` | 新增词典：配置选项页全部标签与说明 |
| `Modules/I18n/zh_CN/CurseSkillStatDescriptions.lua` | 新增词典：诅咒技能描述 |
| `Modules/I18n/zh_CN/DebuffSkillStatDescriptions.lua` | 新增词典：减益技能描述 |
| `Modules/I18n/zh_CN/DisplayStats.lua` | 新增词典：显示属性标签（tooltip 比较数值行） |
| `Modules/I18n/zh_CN/GemDescriptions.lua` | 新增词典：宝石技能描述（国服 poedb） |
| `Modules/I18n/zh_CN/GemStatDescriptions.lua` | 新增词典：辅助/宝石词缀描述 |
| `Modules/I18n/zh_CN/Gems.lua` | 新增词典：宝石名称与 tag |
| `Modules/I18n/zh_CN/GraftStatDescriptions.lua` | 新增词典：移植技能描述 |
| `Modules/I18n/zh_CN/MinionAttackSkillStatDescriptions.lua` | 新增词典：召唤物攻击技能描述 |
| `Modules/I18n/zh_CN/MinionSkillStatDescriptions.lua` | 新增词典：召唤物技能描述 |
| `Modules/I18n/zh_CN/MinionSpellDamageSkillStatDescriptions.lua` | 新增词典：召唤物法术伤害描述 |
| `Modules/I18n/zh_CN/MinionSpellSkillStatDescriptions.lua` | 新增词典：召唤物法术技能描述 |
| `Modules/I18n/zh_CN/MonsterStatDescriptions.lua` | 新增词典：怪物词缀描述 |
| `Modules/I18n/zh_CN/OfferingSkillStatDescriptions.lua` | 新增词典：奉献技能描述 |
| `Modules/I18n/zh_CN/SecondaryDebuffSkillStatDescriptions.lua` | 新增词典：次级减益描述 |
| `Modules/I18n/zh_CN/SingleMinionSpellSkillStatDescriptions.lua` | 新增词典：单体召唤法术描述 |
| `Modules/I18n/zh_CN/StatDescriptions.lua` | 新增词典：skill_stat_descriptions 词缀描述 |
| `Modules/I18n/zh_CN/StatDescriptionsMain.lua` | 新增词典：stat_descriptions 主词缀描述（含人工校对新机制） |
| `Modules/I18n/zh_CN/TabExtras.lua` | 新增词典：计算页/属性页表头、列标题与综合标签 |
| `Modules/I18n/zh_CN/Tabs.lua` | 新增词典：左侧/顶部 Tab 标签与技能页固定标签 |
| `Modules/I18n/zh_CN/TimelessJewels.lua` | 新增词典：军团/深渊珠宝节点名与描述 |
| `Modules/I18n/zh_CN/TinctureStatDescriptions.lua` | 新增词典：酊剂词缀描述 |
| `Modules/I18n/zh_CN/Uniques.lua` | 新增词典：传奇装备名称与「传奇名, 基底名」合成 key |
| `Modules/I18n/zh_CN/VariableDurationSkillStatDescriptions.lua` | 新增词典：可变持续时间技能描述 |
| `Modules/I18n/zh_CN/flavour.lua` | 新增词典：装备风味文本 |
| `Modules/I18n/zh_CN/recipe.lua` | 新增词典：涂油配方（tree.lua nodes.recipe） |
| `Modules/I18n/zh_CN/tree_flavour.lua` | 新增词典：天赋节点风味文本 |
| `Modules/I18n/zh_CN/tree_names.lua` | 新增词典：天赋节点名称 |
| `Modules/I18n/zh_CN/tree_reminder.lua` | 新增词典：天赋提示说明 |
| `Modules/I18n/zh_CN/tree_stats.lua` | 新增词典：天赋节点属性 |
| `Modules/I18n/zh_CN/unique_mods.lua` | 新增词典：传奇专属词缀（StatDescriptions 未覆盖部分）；补齐禁断之火/肉 Scion(贵族) 升华变体（32 个节点 × 裸名/Variant 两套 key） |
| `Classes/CompareBuySimilar.lua` | 买同款窗口汉化；Realm 增加 PC国服，国际服链接保持不变 |
| `Classes/ConfigTab.lua` | 自定义修正框：粘贴中文词缀先反查回英文原文再交给 parseMod，使加成生效 |
| `Classes/EditControl.lua` | UTF-8/GBK 输入归一化；移除粘贴路径的 gsub，修复中文变 ?? |
| `Classes/GemSelectControl.lua` | 宝石选择支持中文搜索（中文反查英文 key） |
| `Classes/GemTooltip.lua` | 宝石 description 绘制前翻译，解决换行描述不生效 |
| `Classes/ItemDBControl.lua` | 物品库中文搜索：反查词典英文 key 再过滤 item.name |
| `Classes/ItemsTab.lua` | 汉化相关修改；创建/编辑物品文本弹窗在中文稀有度行存在时不再重复前置 Rarity，避免 Item Class 被误当物品名 |
| `Classes/NotableDBControl.lua` | 汉化相关修改 |
| `Classes/PassiveTreeView.lua` | 天赋树中文搜索匹配修复（布尔判断与大小写查询） |
| `Classes/SkillListControl.lua` | 技能组标签按逗号拆分逐段翻译，保留分隔符与状态标记 |
| `Classes/SkillsTab.lua` | 技能提示框静态片段与技能名逐段 tr() 翻译 |
| `Classes/SharedItemListControl.lua` | 共享物品列表在删除按钮旁新增删除全部按钮，带二次确认并清空列表 |
| `Classes/TimelessJewelListControl.lua` | 永恒珠宝结果 tooltip 逐段翻译，补 t_insert 局部声明 |
| `Classes/Tooltip.lua` | AddLine 对含换行的整串文本先翻译，避免拆行后漏译 |
| `Classes/TreeTab.lua` | 永恒珠宝搜索弹窗 Realm 增加 PC国服，打开交易链接跳转国服交易站 |
| `Launch.lua` | 启动时尽早载入 I18n 模块，确保在其它模块绘制前装好 hook |
| `Modules/AddImplicitPopup.lua` | 添加基底弹窗缺少 data.itemMods 时的 nil 守卫，避免崩溃 |
| `Modules/ConfigModBrowser.lua` | 添加修正弹窗搜索支持中文（对原文+译文变体做匹配） |
| `Modules/Common.lua` | `sanitiseText` 改为 UTF-8 安全：合法汉字原样保留，孤立 CP1252 高位字节仍按旧规则替换 |
| `Data/Viscera.lua` | 新增头部内脏「巫会女王之冠」（Coven Queen's Crown）条目 |
| `Modules/CovenQueenMods.lua` | 巫会女王之冠：从全部内脏基底词缀提取 457 条词缀池（按原始行去重，保留不同数值档位；按当前语言译文排序）+ range 存档辅助 |
| `Modules/CovenQueenPopup.lua` | 巫会女王之冠：选择 1-4 条基底词缀的弹窗，数值词缀带可拖动滑块 |
| `Modules/I18n.lua` | 新增中文词缀→英文原文反查 ReverseToEnglish（自定义修正框用）；中文搜索支持；反查出口统一把官方英文 "against Rare monsters" 规整为 parseMod 可完整解析的 "against rare and unique enemies"；en_US 仍加载简中词典供反查但关闭显示翻译；内置玩家常用中文别名（含 Viscera 内脏词缀）并支持英文存储后显示回中文；新增 ReverseItemText：国服中文物品文本逐行反查，修正 Item Class/Rarity/物品名/基底顺序、中文稀有度与需求等级；基底词缀用 {implicit} 标记，由 BuildRaw 生成 Implicits 计数以支持 1-4 条（含腐化）基底词缀，避免新建物品显示重复标题；仅在实际检测到国服中文词缀段时才移除旧 Implicits 计数，避免已保存英文物品文本（含中文物品名）编辑时把 Implicits: 1 又删成 0 |
| `Classes/ConfigTab.lua` | 自定义修正改为「存储英文、按语言显示」：进入编辑框显示译文，离开时规范化为英文原文，未聚焦按当前语言显示；老构建打开时自动迁移；修复多行文本离开编辑后被拼成一行导致词缀判红失效 |
| `Modules/Main.lua` | 汉化相关修改 |
| `Modules/StatDescriber.lua` | 词缀描述在 gsub 前先经 I18n.T 翻译 |

## 二、运行时（runtime/）

| 文件名 | 说明 |
| --- | --- |
| `SimpleGraphic/Fonts/*`（63 个） | 中文字体包：7 字族 × 8 字号，覆盖全部译文字符 |
| `*.dll`（24 个） | 运行库同步，其中 `SimpleGraphic.dll` 为自定义 UTF-8 输入/中文码位补丁版 |
| `SimpleGraphic/SimpleGraphic.cfg` | 运行时新增（汉化字体/补丁产物） |
| `SimpleGraphic/install_cn_fonts.py` | 运行时新增（汉化字体/补丁产物） |

## 三、维护工具（tools/）

| 文件名 | 说明 |
| --- | --- |
| `tools/_test_chinese_search.py` | 回归：天赋/宝石/物品中文搜索 |
| `tools/_test_i18n_case.py` | 回归：小写字幕回退翻译 |
| `tools/_test_incoming_damage.py` | 回归：最大承受、公式行、标签、每秒行等动态文本 |
| `tools/_test_paste_utf8.py` | 回归：编辑框粘贴 UTF-8/GBK 中文 |
| `tools/_test_item_text_chinese.py` | 回归：国服官网中文物品文本粘贴不乱码，并逐行反查为 PoB 可解析英文；覆盖稀有珠宝与传奇戒指的名称/基底顺序、中文稀有度、需求等级、1/2 条基底词缀计数，以及已保存英文物品文本的 Implicits 计数不被误删 |
| `tools/_test_trade_url.py` | 回归：买同款国服/国际服 URL |
| `tools/_test_update_guard.py` | 回归：发布版自动更新跳过汉化文件 |
| `tools/add_manual_stat_translations.py` | 用户人工提供的 4 条新机制词缀（幂等） |
| `tools/add_viscera_names.py` | Viscera 基底名，从 poedb 中英页配对生成 |
| `tools/fill_mods_from_poedb_modifiers.py` | 用 poedb Modifiers 页面补物品词缀 |
| `tools/fill_stat_descriptions_main_official.py` | 按官方源补 stat_descriptions 未译词缀 |
| `tools/fill_unique_mods_from_official.py` | 从 Unique 数据补入官方词缀模板/整行词条 |
| `tools/final_check.py` | 词典译文字符与当前字体包码位覆盖校验（缺字检查） |
| `tools/_test_eldritch_implicit.py` | 回归：焚界者/裂界者隐式词缀下拉静态模板（类型） |
| `tools/_test_eldritch_mod_labels.py` | 回归：焚界者/裂界者「修正」下拉具体数值词缀串 |
| `tools/_test_flask_affix_labels.py` | 回归：药剂基底前缀/后缀下拉 # 静态词缀 |
| `tools/_test_placeholder_dup.py` | 回归：动态模板译文不得把固定值误写成重复占位符（roll 值误填） |
| `tools/_test_viscera_dedup.py` | 回归：Viscera 物品库同名条目去重（MED 名显示 MED 词缀） |
| `tools/_test_custom_mod_chinese.py` | 回归：自定义修正中文反查、英文存储/按语言显示、en_US 反查兼容、多行逐行反查/还原 + Mod Browser 中文搜索 |
| `tools/_audit_viscera_custommods.py` | 全量审计 Viscera 内脏词缀在自定义修正中文路径下的反查与解析 |
| `tools/_test_coven_queen.py` | 回归：巫会女王之冠条目、内脏词缀池、1-4 词缀选择弹窗与滑块 |
| `tools/_test_shared_item_delete_all.py` | 回归：共享物品列表删除全部按钮，含二次确认、清空与发布同步配置 |
| `tools/_test_forbidden_jewels.py` | 回归：禁断之火/肉 Scion(贵族) 变体下拉译名齐全，且带后缀的 Allocates tooltip 整句按模板翻译 |
| `tools/_test_enchant_slashes.py` | 回归：附魔弹窗含 '/' 整串词缀（含 poedb 庄园覆盖） |
| `tools/fix_machine_translations_official.py` | 按官方源修正含英文残词/机翻句式的词条 |
| `tools/fix_eldritch_implicit.py` | 按 poedb 中文生成焚界者/裂界者隐式词缀下拉「类型」静态模板词条 |
| `tools/fix_eldritch_mod_labels.py` | 按 cn 官方模板回填焚界者/裂界者「修正」下拉具体数值词缀串 |
| `tools/fix_enchant_slashes.py` | 补齐附魔弹窗含 '/' 整串词缀译文 |
| `tools/fix_flask_affix_labels.py` | 补齐药剂基底前缀/后缀下拉 # 静态词缀译文 |
| `tools/fix_placeholder_dup.py` | 按 cn 官方译文修正占位符滥用（固定「1」误写成 {0} 导致 roll 值误填） |
| `tools/fix_poedb_enchants.py` | 按 poedb 中文页校对夺宝并覆盖庄园 14 条品质附魔译文 |
| `tools/fix_stat_descriptions_official.py` | 按国服天赋树官方译文修正 skill_stat_descriptions |
| `tools/fix_unique_poedb_exact.py` | poedb Unique_item 同 ID 同序号精确配对修正传奇词缀 |
| `tools/patch_dll_utf8_input.py` | 64 位 SimpleGraphic.dll UTF-8 输入补丁 |
| `tools/retranslate_all_dicts_priority.py` | 按官方天赋树 > poedb > cn 优先级全量重修正词典 |
| `tools/sync_zh_to_release.py` | 把 src 汉化同步到发布目录；含自动更新守卫与发布版校验 |
| `tools/zh_apply_corrections.py` | 集中幂等应用零散手工词典修正（倍率→加成、Crit Multiplier、涂油/腐化/买同款等） |
| `tools/zh_pipeline.py` | 本脚本：检查/应用修正/校验/同步发布版/变更清单一键入口 |

## 四、发布目录（PathOfBuildingCommunityCN/）

由 `tools/sync_zh_to_release.py` 自动同步：词典核心与 42 个词典、15 个 Lua 修改、补丁版 DLL、中文字体、自动更新守卫；每次覆盖前备份到 `_zh_sync_backup_<时间戳>/`。
