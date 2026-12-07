-- Path of Building - I18n dictionary: 通用 UI：主页签、应用设置、按钮/弹窗、颜色码
-- 由 I18n.lua 拆分；只返回词条表，由 Modules/I18n.lua 统一装载。

return {
	-- 主页签 (src/Modules/Build.lua)
	["Import/Export Build"] = "导入/导出构筑",
	["Notes"] = "备注",
	["Configuration"] = "配置",
	["Tree"] = "天赋树",
	["Skills"] = "技能",
	["Items"] = "物品",
	["Calcs"] = "计算",
	["Party"] = "队伍",
	["Compare"] = "对比",
	["Main Skill:"] = "主技能:",

	-- 应用设置 (src/Modules/Main.lua)
	["Application options"] = "软件设置",
	["Auto"] = "自动",
	["Manual"] = "手动",
	["Connection Protocol:"] = "连接协议:",
	["Proxy server:"] = "代理服务:",
	["Use system default"] = "使用系统默认",
	["UI scaling override:"] = "UI缩放覆盖:",
	["Build save path:"] = "构筑保存路径:",
	["Node Power colours:"] = "节点强度颜色:",
	["Red & Blue"] = "^xE05030红 ^7& ^x7070FF蓝",
	["Red & Green"] = "^xE05030红 ^7& ^x33FF77绿",
	["Green & Blue"] = "^x33FF77绿 ^7& ^x7070FF蓝",
	["Update Ready"] = "更新已就绪",
	["General settings"] = "常规设置",
	["Theme"] = "主题",
	["Language"] = "语言",

	-- 常见按钮 / 弹窗
	["OK"] = "确定",
	["Cancel"] = "取消",
	["Yes"] = "是",
	["No"] = "否",
	["Close"] = "关闭",
	["Save"] = "保存",
	["Load"] = "读取",
	["Delete"] = "删除",
	["New"] = "新建",
	["Copy"] = "复制",
	["Reset"] = "重置",
	["Uniques"] = "传奇",
	["Rare"] = "稀有的",
	["Rare Templates"] = "稀有模板物品",
	["Viscera"] = "内脏",
	["Create"] = "创建",
	["Sort"] = "排序",
	["Del Unused"] = "删除未使用",
	["Del All"] = "删除所有",
	["Rename"] = "重命名",
	["Default"] = "默认",
	["Edit..."] = "编辑...",
	["Corrupt..."] = "腐化...",
	["Implicit #1:"] = "基底词缀 1：",
	["Implicit #2:"] = "基底词缀 2：",
	["Implicit #3:"] = "基底词缀 3：",
	["Implicit #4:"] = "基底词缀 4：",
	["Corrupt"] = "腐化",
	["Buy similar"] = "买同款",
	["Add Implicit..."] = "添加基底...",
	["Change Enchantment..."] = "修改附魔基底",
	["Anoint..."] = "涂油...",
	["Anoint 2..."] = "涂油 2...",
	["Anoint 3..."] = "涂油 3...",
	["Anoint 4..."] = "涂油 4...",
	["Anoint Item"] = "为物品涂油",
	["No Anoint"] = "无涂油",
	["Anoint {0}"] = "涂油：{0}",
	["Remove {0}"] = "移除：{0}",
	-- 腐化窗口（ItemsTab:CORRUPT）
	["Corrupt Item"] = "腐化物品",
	["Implicits"] = "基底词缀",
	["Roll Ranges"] = "数值范围",
	["Corrupted"] = "腐化",
	["Scourge"] = "异度天灾",
	-- 买同款窗口（CompareBuySimilar）
	["^7Realm:"] = "^7服务器：",
	["^7League:"] = "^7联盟：",
	["^7Listed:"] = "^7上架：",
	["^7Category:"] = "^7类别：",
	["Category:"] = "类别：",
	["^7Use specific base:"] = "^7使用指定基底：",
	["Use specific base:"] = "使用指定基底：",
	["^7Item Level:"] = "^7物品等级：",
	["Instant Buyout"] = "即时买断",
	["Instant Buyout & In Person"] = "即时买断及当面交易",
	["In Person (Online)"] = "当面交易（在线）",
	["Any"] = "任意",
	["Loading..."] = "加载中...",
	["Min:"] = "最小:",
	["Open URL"] = "打开链接",
	["The URL is also copied to the clipboard."] = "链接也已复制到剪贴板。",
	["PC国服"] = "PC国服",

	["Shaper"] = "圣杯",
	["Elder"] = "裂界者",
	["Warlord"] = "督军",
	["Hunter"] = "猎手",
	["Redeemer"] = "救赎者",
	["Searing Exarch"] = "焚界者",
	["Eater of Worlds"] = "灭界者",
	["Enchantment:"] = "附魔:",
	["Enchant"] = "附魔",
	["Enchant Item"] = "附魔物品",
	["Harvest"] = "庄园",
	["Sort by:"] = "排序：",
	["Add modifier..."] = "添加词缀...",
	["Add Modifier to Item"] = "添加词缀到物品",
	["Modifier:"] = "修正:",

	-- 联盟名（tooltip "Exclusive to:" 行动态值）
	["Heist"] = "夺宝",

	-- 含中间颜色码的整串（作为完整原文 key）
	["^xFF7700Warning: ^7Developer Mode active!"] = "^xFF7700警告：^7开发者模式已启用！",
	["^8PoB Community Fork"] = "^8PoB 社区分叉版",
	-- 传奇 tooltip 来源行（Actum 等；含 FormatItemSource 插入的颜色码）
	["^x88FFFFSource: Steal from a unique^xAF6025Curio Display^x88FFFF during a Grand Heist"] = "^x88FFFF来源：大型劫掠期间从^xAF6025奇珍展示柜^x88FFFF窃取",

	-- tooltip 提示行（colorCodes.TIP = ^x80A080）
	["Tip: Hold Shift to display a tooltip for the granted skill."] = "提示：按住 Shift 显示所赋予技能的提示。",
	["Tip: Hold Shift to display a tooltip for the granted skills."] = "提示：按住 Shift 显示所赋予技能的提示。",
	["^x80A080Tip: Hold Shift to display a tooltip for the granted skill."] = "^x80A080提示：按住 Shift 显示所赋予技能的提示。",
	["^x80A080Tip: Hold Shift to display a tooltip for the granted skills."] = "^x80A080提示：按住 Shift 显示所赋予技能的提示。",
	["Tip: Press Ctrl+D to disable the display of stat differences."] = "提示: 可使用 Ctrl+D 关闭差异统计.",
	["^x80A080Tip: Press Ctrl+D to disable the display of stat differences."] = "^x80A080提示：按 Ctrl+D 关闭属性差异显示。",
	-- 天赋节点 tooltip（PassiveTreeView.lua）
	["Tip: Hold Ctrl to hide this tooltip."] = "提示:按住Ctrl以隐藏此提示",
	["^x80A080Tip: Hold Ctrl to hide this tooltip."] = "^x80A080提示：按住 Ctrl 隐藏此提示框。",
	["Tip: Hold Shift or Ctrl to hide this tooltip."] = "提示:按住Shift或Ctrl以隐藏此提示",
	["^x80A080Tip: Hold Shift or Ctrl to hide this tooltip."] = "^x80A080提示：按住 Shift 或 Ctrl 隐藏此提示框。",
	["Tip: Press Ctrl+C to copy this node's text."] = "提示：按 Ctrl+C 复制此节点的文本。",
	["^x80A080Tip: Press Ctrl+C to copy this node's text."] = "^x80A080提示：按 Ctrl+C 复制此节点的文本。",
	["Tip: To reach this node by a different path, hold Shift, then trace the path and click this node"] = "提示: 选择其它到达这个天赋的路径,请按住 Shift 键,然后鼠标选择路径并单击确认",
	["^x80A080Tip: To reach this node by a different path, hold Shift, then trace the path and click this node"] = "^x80A080提示：若要通过其他路径到达此节点，请按住 Shift，然后追踪路径并点击此节点",

	-- 计算页技能部件标签（^8 + 技能部件名）
	["Projectiles"] = "投射物",


	["Gem Options"] = "技能石选项",

	["Optimise Sockets"] = "优化插槽",
	["Item sockets:"] = "插槽连接颜色：",
	["Usage Tips:"] = "提示：",
	["You can copy/paste socket groups using Ctrl+C and Ctrl+V."] = "支持“Ctrl+C”：复制）、“Ctrl+V”：粘贴）",
	["Ctrl + Click to enable/disable socket groups."] = "支持“Ctrl + 鼠标左键”：启用/禁用技能石组",
	["Ctrl + Right click to include/exclude in FullDPS calculations."] = "支持“Ctrl + 鼠标右键”：增加/去除FullDPS计算",
	["Right click to set as the Main skill group."] = "支持“鼠标右键”：设置为主技能",





	
	-- 手工修正（zh_apply_corrections.py，勿手改；改上方 ENTRIES）
	["No notables found that match those filters."] = "未找到符合这些筛选条件的关键天赋。",
	["No items found that match those filters."] = "未找到符合这些筛选条件的物品。",
	["Modifier sorting:"] = "修饰词排序：",
	["Explicit:"] = "明示词缀：",
	["Explicit"] = "明示词缀",
}
