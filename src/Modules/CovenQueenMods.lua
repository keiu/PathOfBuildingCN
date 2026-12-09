-- Path of Building
--
-- 简中汉化：巫会女王之冠（Coven Queen's Crown）专用基底词缀池。
-- 该内脏最多可以带有 4 条基底词缀，且词缀与其他内脏的基底词缀相同。
-- 这里从 data.viscera（Viscera.lua）里提取全部内脏基底词缀行，按模板去重，
-- 供选择弹窗使用；数值范围用 {range:x} 存档，滑块可调节。
--
local CovenQueenMods = { }

local COVEN_QUEEN_NAME = "Coven Queen's Crown"
CovenQueenMods.itemName = COVEN_QUEEN_NAME

-- 把词缀行归一成模板：把 (a-b) 压成 (#-#)，把裸数字压成 #，用于去重。
local function templateOf(line)
	local t = line:gsub("%((%-?[%d%.]+)%-(%-?[%d%.]+)%)", "(#-#)")
	t = t:gsub("%-?%d+%.?%d*", "#")
	return t
end
CovenQueenMods.templateOf = templateOf

-- 判断词缀行是否带可拖动的数值范围。
function CovenQueenMods.hasRange(line)
	return line:find("%(%-?[%d%.]+%-%-?[%d%.]+%)") ~= nil
end

local pool
function CovenQueenMods.isCovenQueen(item)
	return item ~= nil and (item.name == COVEN_QUEEN_NAME or item.baseName == COVEN_QUEEN_NAME)
end

-- 返回全部内脏基底词缀模板池（去重，保持 Viscera.lua 出现顺序）。
-- 每个元素：{ line = 词缀模板（带原始数值范围）, template = 归一化模板 }
function CovenQueenMods.getPool()
	if pool then return pool end
	pool = { }
	local seen = { }
	for _, raw in ipairs(data.viscera) do
		local lines = { }
		for line in raw:gmatch("[^\n]+") do
			lines[#lines + 1] = line
		end
		-- 结构：name / baseName / Implicits: N / 后续 N 行词缀
		for i = 4, #lines do
			local line = lines[i]
			local t = templateOf(line)
			if not seen[t] then
				seen[t] = true
				pool[#pool + 1] = { line = line, template = t }
			end
		end
	end
	table.sort(pool, function(a, b) return a.line < b.line end)
	return pool
end

-- 从物品当前 implicitModLines 还原出每一项的选择（模板 + range），
-- 用于打开弹窗时预填下拉框与滑块。
function CovenQueenMods.getCurrentLines(item)
	local result = { }
	if not item then return result end
	local byTemplate = { }
	for _, entry in ipairs(CovenQueenMods.getPool()) do
		byTemplate[entry.template] = entry
	end
	for _, modLine in ipairs(item.implicitModLines) do
		local line = modLine.line or ""
		-- 去掉存档的 {range:x} 前缀
		line = line:gsub("^%s*%{range:[^}]*%}%s*", "")
		local t = templateOf(line)
		local entry = byTemplate[t]
		result[#result + 1] = {
			line = entry and entry.line or line,
			template = t,
			range = modLine.range or main.defaultItemAffixQuality or 0.5,
		}
	end
	return result
end

return CovenQueenMods
