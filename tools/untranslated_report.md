# I18n 词典未翻译排查报告

扫描范围：`src/Modules/I18n/zh_CN/*.lua`（42 个词典，约 3.9 万条）

- **A 完全未译**：0 条（译文与原文相同，或译文无中文）
- **B 部分未译**：0 条（译文含中文但残留英文单词；已排除术语白名单）
- **C 术语保留**：298 条（仅残留 DPS/ES/buff/UI 等术语，属正常保留，供复核）

> 说明：`Vaal`、`Kaom`、`Einhar`、`Orb of Transmutation` 等游戏专名/货币名若残留在译文中，会列入 B 类，因为它们在国服有官方译名，仍属未翻译。

## A. 完全未译（0 条）

| 文件 | 原文 key | 译文 value | 残留词 |
|---|---|---|---|

## B. 部分未译（含残留英文单词）（0 条）

| 文件 | 原文 key | 译文 value | 残留词 |
|---|---|---|---|

## C. 术语保留（白名单）（298 条）

| 文件 | 原文 key | 译文 value | 残留词 |
|---|---|---|---|
| CalcTips.lua | `This controls the calculation of the stats shown in this tab.\nThe stats in the sidebar are always shown in Effective DPS mode, regardless of this setting.\n\nUnbuffed: No auras, buffs, or other support skills or effects will apply. This is equivalent to standing in town.\nBuffed: Aura and buff skills apply. This is equivalent to standing in your hideout with auras and buffs turned on.\nIn Combat: Charges and combat buffs such as Onslaught will also apply. This will show your character sheet stats in combat.\nEffective DPS: Curses and enemy properties (such as resistances and status conditions) will also apply. This estimates your true DPS.` | `此设置控制本页所显示属性的计算方式。\n侧边栏中的属性始终按有效 DPS 模式显示，不受此设置影响。\n\n无增益：不应用任何光环、增益或其他辅助技能与效果，等同于站在城镇中。\n增益后：应用光环与增益技能，等同于站在藏身处并开启光环与增益。\n战斗中：还会应用充能球以及狂怒等战斗增益，显示角色面板在战斗中的属性。\n有效 DPS：还会应用诅咒与敌人属性（如抗性与异常状态），估算你的真实 DPS。` | DPS |
| CalcTips.lua | `The stats in the sidebar are always shown in Effective DPS mode, regardless of this setting.` | `侧边栏中的统计数据总是以有效DPS模式显示，无论此设置如何。` | DPS |
| CalcTips.lua | `In Combat: Charges and combat buffs such as Onslaught will also apply. This will show your character sheet stats in combat.` | `战斗状态: 受到充能球和战斗BUFF如【猛攻】的影响。这将表现你的人物在战斗中的统计数据。` | BUFF |
| CalcTips.lua | `Effective DPS: Curses and enemy properties (such as resistances and status conditions) will also apply. This estimates your true DPS.` | `有效 DPS: 受到诅咒和敌人属性(例如敌人的抗性和状态条件)影响。这表现了估算出的你的真实DPS。` | DPS |
| CalcTips.lua | `Compare Build` | `对比BD` | BD |
| CalcTips.lua | `Best Bleed DPS` | `最佳流血DPS` | DPS |
| CalcTips.lua | `Best Burning Ground DPS` | `最佳燃烧地面DPS` | DPS |
| CalcTips.lua | `Best Caustic Ground DPS` | `最佳腐蚀地面DPS` | DPS |
| CalcTips.lua | `Best Ignite DPS` | `最佳点燃DPS` | DPS |
| CalcTips.lua | `Full Culling DPS` | `完整处决DPS` | DPS |
| CalcTips.lua | `Full Decay DPS` | `完整凋零DPS` | DPS |
| CalcTips.lua | `Full DoT DPS` | `完整持续伤害DPS` | DPS |
| CalcTips.lua | `Full Impale DPS` | `完整穿刺DPS` | DPS |
| CalcTips.lua | `Full Poison DPS` | `完整中毒DPS` | DPS |
| CalcTips.lua | `POB only applies this modifier when ES > Total incoming damage.` | `PoB 仅在能量护盾大于承受总伤害时应用此修正。` | PoB |
| CalcTips.lua | `DPS reported assuming Self-Cast` | `报告的 DPS 假设为自主施法` | DPS |
| CalcTips.lua | `Average Ignite DPS:` | `平均点燃DPS：` | DPS |
| CalcTips.lua | ` * PvP multiplier` | ` 乘 PvP加成` | PvP |
| CalcTips.lua | `Total Bleed DPS:` | `总流血DPS：` | DPS |
| CalcTips.lua | `DPS Range:` | `DPS 范围：` | DPS |
| CalcTips.lua | ` DPS` | ` DPS` |  DPS |
| CalcTips.lua | `Effective DPS modifier:` | `有效DPS修正:` | DPS |
| CalcTips.lua | `Current build:` | `当前BD名称：` | BD |
| CalcTips.lua | `Current build:^7` | `当前BD名称：` | BD |
| CalcsLists.lua | `MCM` | `MCM` | MCM |
| CalcsLists.lua | `effective DPS modifier` | `有效 DPS 修正` | DPS |
| CalcsLists.lua | `effective DPS modifier from enemy debuffs` | `来自敌人减益的有效 DPS 修正` | DPS |
| Common.lua | `UI scaling override:` | `UI缩放覆盖:` | UI |
| Common.lua | `PC国服` | `PC国服` | PC |
| Common.lua | `^8PoB Community Fork` | `^8PoB 社区分叉版` | PoB |
| Common.lua | `Tip: Hold Shift to display a tooltip for the granted skill.` | `提示：按住 Shift 显示所赋予技能的提示。` | Shift |
| Common.lua | `Tip: Hold Shift to display a tooltip for the granted skills.` | `提示：按住 Shift 显示所赋予技能的提示。` | Shift |
| Common.lua | `^x80A080Tip: Hold Shift to display a tooltip for the granted skill.` | `^x80A080提示：按住 Shift 显示所赋予技能的提示。` | Shift |
| Common.lua | `^x80A080Tip: Hold Shift to display a tooltip for the granted skills.` | `^x80A080提示：按住 Shift 显示所赋予技能的提示。` | Shift |
| Common.lua | `Tip: Press Ctrl+D to disable the display of stat differences.` | `提示: 可使用 Ctrl+D 关闭差异统计.` | Ctrl |
| Common.lua | `^x80A080Tip: Press Ctrl+D to disable the display of stat differences.` | `^x80A080提示：按 Ctrl+D 关闭属性差异显示。` | Ctrl |
| Common.lua | `Tip: Hold Ctrl to hide this tooltip.` | `提示:按住Ctrl以隐藏此提示` | Ctrl |
| Common.lua | `^x80A080Tip: Hold Ctrl to hide this tooltip.` | `^x80A080提示：按住 Ctrl 隐藏此提示框。` | Ctrl |
| Common.lua | `Tip: Hold Shift or Ctrl to hide this tooltip.` | `提示:按住Shift或Ctrl以隐藏此提示` | Ctrl, Shift |
| Common.lua | `^x80A080Tip: Hold Shift or Ctrl to hide this tooltip.` | `^x80A080提示：按住 Shift 或 Ctrl 隐藏此提示框。` | Ctrl, Shift |
| Common.lua | `Tip: Press Ctrl+C to copy this node's text.` | `提示：按 Ctrl+C 复制此节点的文本。` | Ctrl |
| Common.lua | `^x80A080Tip: Press Ctrl+C to copy this node's text.` | `^x80A080提示：按 Ctrl+C 复制此节点的文本。` | Ctrl |
| Common.lua | `Tip: To reach this node by a different path, hold Shift, then trace the path and click this node` | `提示: 选择其它到达这个天赋的路径,请按住 Shift 键,然后鼠标选择路径并单击确认` | Shift |
| Common.lua | `^x80A080Tip: To reach this node by a different path, hold Shift, then trace the path and click this node` | `^x80A080提示：若要通过其他路径到达此节点，请按住 Shift，然后追踪路径并点击此节点` | Shift |
| Common.lua | `You can copy/paste socket groups using Ctrl+C and Ctrl+V.` | `支持“Ctrl+C”：复制）、“Ctrl+V”：粘贴）` | Ctrl |
| Common.lua | `Ctrl + Click to enable/disable socket groups.` | `支持“Ctrl + 鼠标左键”：启用/禁用技能石组` | Ctrl |
| Common.lua | `Ctrl + Right click to include/exclude in FullDPS calculations.` | `支持“Ctrl + 鼠标右键”：增加/去除FullDPS计算` | Ctrl, FullDPS |
| ConfigOptions.lua | `For Effective DPS` | `有效DPS相关` | DPS |
| ConfigOptions.lua | `Standard Boss` | `标准Boss` | Boss |
| ConfigOptions.lua | `PvP damage scaling in effect` | `启用PvP 伤害调整` | PvP |
| ConfigOptions.lua | `Augyre rotating buff:` | `【占星】的轮换buff:` | buff |
| ConfigOptions.lua | `PvP Tvalue override (ms):` | `PvP时间值覆盖（毫秒）：` | PvP |
| ConfigOptions.lua | `Custom PvP Damage multiplier percent:` | `自定义PVP伤害加成百分比:` | PVP |
| ConfigOptions.lua | `Is the enemy a Boss?` | `敌人是否是BOSS?` | BOSS |
| ConfigOptions.lua | `Boss Skill Preset` | `Boss技能预设` | Boss |
| ConfigOptions.lua | `The enemy will automatically be considered to be Unique if they are a Boss,` | `如果敌人是Boss，他们会自动被认为是传奇敌人，` | Boss |
| ConfigOptions.lua | `Cruelty is a buff provided by Cruelty Support which grants` | `【凌厉】是【凌厉】辅助技能石提供的一个buff，` | buff |
| ConfigOptions.lua | `Affects the DPS of Perforate in Blood Stance.` | `影响血姿态下穿孔的DPS。` | DPS |
| ConfigOptions.lua | `Configure the radius of an enemy hitbox to calculate some area overlapping (shotgunning) effects.` | `配置单个敌人的受击体积(hitbox)用以计算一些范围(霰弹)效应.` | hitbox |
| ConfigOptions.lua | `The default level for normal enemies and standard bosses is 83.` | `普通敌人和普通Boss的默认等级是83。` | Boss |
| ConfigOptions.lua | `The default level for pinnacle bosses is 84, and the default level for uber pinnacle bosses is 85.` | `巅峰Boss的默认级别是84，而终极巅峰Boss的默认级别是85。` | Boss |
| ConfigOptions.lua | `Total DPS calculation since Absolution cannot inherently shotgun.` | `总DPS计算不正确，因为赦免本身无法散射。` | DPS |
| ConfigOptions.lua | `Total DPS calculation since Dominating Blow cannot inherently shotgun.` | `总DPS计算不正确，因为支配打击本身无法散射。` | DPS |
| ConfigOptions.lua | `Total DPS calculation since Holy Strike cannot inherently shotgun.` | `总DPS计算不正确，因为神圣打击本身无法散射。` | DPS |
| ConfigOptions.lua | `This option prevents EE from being reset by the hit damage of your main skill.` | `此选项可防止【元素之相】(EE)被你主技能的击中伤害重置。` | EE |
| ConfigOptions.lua | `This multiplies the damage of a given skill in pvp, for instance any with damage multiplier specific to pvp (from skill or support or item like sire of shards)` | `这将在pvp中为特定技能的伤害进行加成，例如任何特定于pvp的伤害加成(来自技能或支持或破碎传承者等物品)` | pvp |
| ConfigOptions.lua | `This option enables Manastorm's Lightning Damage Buff.` | `^xFFFFFF此选项使得【魔力风暴】的附加^xADAA47闪电^7伤害buff生效。` | buff |
| ConfigOptions.lua | `This will enable the Fanaticism buff itself. (Grants 75% more cast speed, reduced skill cost, and increased area of effect)` | `这将使【欣喜若狂】buff生效。(使得施法速度总增75%，技能消耗减少75%，效果范围提高75%)` | buff |
| ConfigOptions.lua | `Bosses' damage is monster damage scaled to an average damage of their attacks` | `boss的伤害按敌人攻击伤害的平均伤害缩放而得` | boss |
| ConfigOptions.lua | `Bosses' armour and evasion multiplier are calculated using the average of the boss type` | `Boss的护甲和闪避加成根据Boss类型的平均值计算` | Boss |
| ConfigOptions.lua | `Standard Boss adds the following modifiers:` | `标准 Boss 将会应用以下修正:` | Boss |
| ConfigOptions.lua | `Used to fill in defaults for specific boss skills if the boss config is not set` | `如果没有设置boss配置则用于填充特定boss技能的默认值` | boss |
| ConfigOptions.lua | `Bosses' damage is modified by roll range configuration, defaulted at a 70% roll, at the normal monster level for your character level (capped at 85)` | `boss的伤害是根据掷骰范围的配置来修改的，默认为70%的掷骰，在你的角色级别的普通敌人级别(上限85)` | boss |
| ConfigOptions.lua | `	It is three separate hits, and has a large DoT effect.  Neither is taken into account here.  ` | `是三次独立的击中，并且有很强的DoT效果。这里两者都没有考虑在内。` | DoT |
| DisplayStats.lua | `PvP Average Hit` | `PvP 平均击中伤害` | PvP |
| DisplayStats.lua | `PvP Average Damage` | `PvP 平均伤害` | PvP |
| DisplayStats.lua | `Max Eff. KF Attack Rate` | `最大有效KF攻击速度` | KF |
| DisplayStats.lua | `Hit DPS` | `击中DPS` | DPS |
| DisplayStats.lua | `PvP Hit DPS` | `PvP 击中每秒伤害` | PvP |
| DisplayStats.lua | `DoT DPS` | `持续伤 DPS` | DPS |
| DisplayStats.lua | `Bleed DPS` | `流血 DPS` | DPS |
| DisplayStats.lua | `Ignite DPS` | `点燃 DPS` | DPS |
| DisplayStats.lua | `Total DPS inc. Ignite` | `总+点燃 DPS` | DPS |
| DisplayStats.lua | `Total DPS inc. Poison` | `总+中毒 DPS` | DPS |
| DisplayStats.lua | `Decay DPS` | `腐蚀 DPS` | DPS |
| DisplayStats.lua | `Combined DPS` | `结合DPS` | DPS |
| DisplayStats.lua | `PvP Hit Taken` | `PvP 承受击中` | PvP |
| DisplayStats.lua | `%Inc ES from Tree` | `ES 加成(天赋)` | ES |
| DisplayStats.lua | `ES Leech/On Hit Rate` | `ES 偷取(击中速率)` | ES |
| DisplayStats.lua | `ES Leech/Gain per Hit` | `ES 偷取(击中获得)` | ES |
| DisplayStats.lua | `Full DPS` | `最终总和DPS` | DPS |
| DisplayStats.lua | `Poison DPS` | `中毒 DPS` | DPS |
| StatDescriptions.lua | `DNT Deals {0}% less Damage per active wall` | `DNT造成的伤害每激活的墙壁降低{0}%` | DNT |
| StatDescriptions.lua | `DNT Deals {0}% more Damage per active wall` | `DNT使伤害每激活的墙壁额外提高{0}%` | DNT |
| StatDescriptions.lua | `DNT Fire Damage per second deals {0}% of Ignite's Damage per second` | `DNT 火焰伤害每秒造成 {0}% 的点燃的伤害每秒` | DNT |
| StatDescriptions.lua | `DNT Ignites from Stunning Melee Hits count as coming from a Critical Strike` | `DNT 由眩晕近战击中造成的点燃视为来自暴击的点燃` | DNT |
| StatDescriptions.lua | `DNT Ignites from Stunning Melee Hits deal {0}% less Damage per 200ms of Stun duration` | `伤害每 200ms 的眩晕持续时间降低DNT 点燃从眩晕近战击中造成 {0}%` | DNT, ms |
| StatDescriptions.lua | `DNT Ignites from Stunning Melee Hits deal {0}% more Damage per 200ms of Stun duration` | `伤害每 200ms 的眩晕持续时间额外提高DNT 点燃从眩晕近战击中造成 {0}%` | DNT, ms |
| StatDescriptions.lua | `DNT Ignites from Stunning Melee Hits have {0}% increased Duration` | `DNT 点燃从眩晕近战击中的持续时间提高{0}%` | DNT |
| StatDescriptions.lua | `DNT Ignites from Stunning Melee Hits have {0}% reduced Duration` | `DNT 点燃从眩晕近战击中的持续时间降低{0}%` | DNT |
| StatDescriptions.lua | `DNT {0:+d} Projectile per Ring of Light past the first` | `DNT {0:+d} 投射物每戒指的光芒过去第一个` | DNT |
| StatDescriptions.lua | `DNT {0:+d} Projectiles per Ring of Light past the first` | `DNT {0:+d} 投射物每戒指的光芒过去第一个` | DNT |
| StatDescriptionsMain.lua | `Contains the Immortalised Grandmasters\nPvP damage scaling in effect` | `包含永生化的元帅\nPvP伤害调整` | PvP |
| StatDescriptionsMain.lua | `DNT +{0}% Chance to Block Spell Damage per Minion` | `格挡法术伤害每召唤物的几率为DNT +{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT +{0}% to All Resistances per Minion` | `DNT +{0}% 到所有抗性每召唤物` | DNT |
| StatDescriptionsMain.lua | `DNT +{0}% to Critical Strike Multiplier with Unarmed Attack` | `DNT +{0}% 到暴击伤害加成使用空手攻击` | DNT |
| StatDescriptionsMain.lua | `DNT +{0}% to Global Defenses per Minion` | `DNT 每个召唤生物使全局防御提高 {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT -{0}% to All Resistances per Minion` | `DNT -{0}% 到所有抗性每召唤物` | DNT |
| StatDescriptionsMain.lua | `DNT -{0}% to Global Defenses per Minion` | `DNT 每个召唤生物使全局防御降低 {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Adds {0} maximum Lightning Damage\nLose one maximum Lightning Damage per level` | `DNT 增加 {0} 最大闪电伤害\n失去一个最大闪电伤害每等级` | DNT |
| StatDescriptionsMain.lua | `DNT Area contains {0} additional Common Chest Marker` | `DNT 区域额外含有 {0} 个普通宝箱印记` | DNT |
| StatDescriptionsMain.lua | `DNT Area contains {0} additional Common Chest Markers` | `DNT 区域额外含有 {0} 个普通宝箱印记` | DNT |
| StatDescriptionsMain.lua | `DNT Area contains {0} additional Epic Chest Marker` | `DNT 区域额外含有 {0} 个史诗宝箱印记` | DNT |
| StatDescriptionsMain.lua | `DNT Area contains {0} additional Epic Chest Markers` | `DNT 区域额外含有 {0} 个史诗宝箱印记` | DNT |
| StatDescriptionsMain.lua | `DNT Area contains {0} additional Uncommon Chest Marker` | `DNT 区域额外含有 {0} 个非普通宝箱印记` | DNT |
| StatDescriptionsMain.lua | `DNT Area contains {0} additional Uncommon Chest Markers` | `DNT 区域额外含有 {0} 个非普通宝箱印记` | DNT |
| StatDescriptionsMain.lua | `DNT Areas contain additional Betrayal Targets\nBetrayal Targets ambush players` | `DNT 区域中含有额外的背叛目标\n背叛目标会伏击玩家` | DNT |
| StatDescriptionsMain.lua | `DNT Areas contain additional Essences\nEssences contain multiple Rare Monsters with Essences` | `DNT 区域含有额外精华\n精华包含多种带精华的稀有怪物` | DNT |
| StatDescriptionsMain.lua | `DNT Areas contain additional Rogue Exiles\nRogues Exiles are equipped Unique Items\nRogue Exiles drop their equipped Unique Items` | `DNT 区域含有额外盗贼流亡者\n盗贼流亡者为已装备传奇物品\n盗贼流亡者掉落它们的已装备传奇物品` | DNT |
| StatDescriptionsMain.lua | `DNT Areas contain additional packs of Beasts instead of other Monsters` | `DNT 区域额外含有野兽怪物群，而非其他怪物` | DNT |
| StatDescriptionsMain.lua | `DNT Attacks with this Weapon gain 1% of Physical Damage as Extra Fire per {0}% life reserved` | `DNT 攻击使用此武器获得 1% 的物理伤害作为额外火焰每 {0}% 生命已保留的` | DNT |
| StatDescriptionsMain.lua | `DNT Auras from your Allies have {0}% increased Effect on you` | `DNT 光环从你的盟友的效果在你提高{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Auras from your Allies have {0}% reduced Effect on you` | `DNT 光环从你的盟友的效果在你降低{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Bow Attacks Sacrifice {0}% of your Life to fire an additional Arrow for every 100 Life Sacrificed` | `DNT 弓攻击牺牲 {0}% 的你的生命到火焰一个额外箭矢每 100 生命牺牲的` | DNT |
| StatDescriptionsMain.lua | `DNT Dropped items have {0}% chance to be Fractured` | `被破裂的的几率为DNT 掉落的物品拥有 {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Energy Shield Recharge instead applies to Mana` | `DNT 能量护盾充能代替施加到魔力` | DNT |
| StatDescriptionsMain.lua | `DNT Every 4 seconds, Remove Elemental Ailments from you` | `DNT 每 4 秒, 移除元素异常状态从你` | DNT |
| StatDescriptionsMain.lua | `DNT Every 4 seconds, remove all Curses` | `DNT 每 4 秒, 移除所有诅咒` | DNT |
| StatDescriptionsMain.lua | `DNT Every 6 seconds:\n{0:+d}% Chance to Block Attack Damage for 3 seconds\n{0:+d}% Chance to Block Spell Damage for 3 seconds` | `DNT 每 6 秒:\n格挡攻击伤害持续 3 秒的几率为{0:+d}%\n格挡法术伤害持续 3 秒的几率为{0:+d}%` | DNT |
| StatDescriptionsMain.lua | `DNT For each nearby Ally you and nearby Allies deal {0}% less Damage per nearby Ally, up to 15%` | `伤害每附近盟友, 最多 15%降低DNT 每附近盟友你与附近盟友造成 {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT For each nearby Ally you and nearby Allies deal {0}% more Damage, up to 15%` | `伤害, 最多 15%额外提高DNT 每附近盟友你与附近盟友造成 {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Grants Level {0} Oozing Aura Skill` | `DNT 赋予 {0} 级渗溢光环技能` | DNT |
| StatDescriptionsMain.lua | `DNT Grants Level {0} Summon Squid Skill` | `DNT 赋予 {0} 级召唤乌贼技能` | DNT |
| StatDescriptionsMain.lua | `DNT Grants Level {0} Unleash Power` | `DNT 赋予 {0} 级释放力量` | DNT |
| StatDescriptionsMain.lua | `DNT Hits with this Weapon deal Triple Damage if you have spent at least {0} seconds on a single attack recently` | `如果你拥有消耗至少 {0} 秒在一个单个攻击最近，DNT 击中使用此武器造成三倍伤害` | DNT |
| StatDescriptionsMain.lua | `DNT Impaled Enemies Cannot be Impaled` | `DNT 穿刺的敌人无法被穿刺的` | DNT |
| StatDescriptionsMain.lua | `DNT Impales you inflict have {0}% increased Effect per Impale on you` | `DNT 穿刺你施加的效果每穿刺在你提高{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Impales you inflict have {0}% reduced Effect per Impale on you` | `DNT 穿刺你施加的效果每穿刺在你降低{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Inflict Fire Exposure on Nearby Enemies when you reach Maximum Rage` | `当你达到最大怒火时，DNT 施加火焰暴露在附近敌人` | DNT |
| StatDescriptionsMain.lua | `DNT Link Skills Cost Life instead of Mana` | `DNT 连接技能消耗生命代替的魔力` | DNT |
| StatDescriptionsMain.lua | `DNT Minions are Aggressive if you've Blocked Recently` | `DNT 若你近期进行过格挡，召唤生物会变得主动` | DNT |
| StatDescriptionsMain.lua | `DNT Monsters spawn Volatile Cores on death` | `DNT 怪物死亡时生成不稳定核心` | DNT |
| StatDescriptionsMain.lua | `DNT Nearby Allies have Onslaught` | `DNT 附近盟友拥有猛攻` | DNT |
| StatDescriptionsMain.lua | `DNT Nearby Non-Player Allies are Shocked, taking {0}% increased damage\nGain a Power, Frenzy and Endurance Charge when a nearby Non-Player Ally dies` | `DNT 附近的非玩家友方会被感电，受到的伤害提高 {0}%\n当附近的非玩家友方死亡时，获得一个暴击球、一个狂热球和一个耐力球` | DNT |
| StatDescriptionsMain.lua | `DNT Players can be touched by Tormented Spirits` | `DNT 玩家可以被罪魂触碰` | DNT |
| StatDescriptionsMain.lua | `DNT Projectiles from your Spells have infinite speed` | `DNT 你的法术投射物拥有无限速度` | DNT |
| StatDescriptionsMain.lua | `DNT Projectiles you create move at your speed` | `DNT 投射物你产生移动在你的速度` | DNT |
| StatDescriptionsMain.lua | `DNT Sirus' Meteors rain down in Area` | `DNT 希鲁斯的陨石在区域内降落` | DNT |
| StatDescriptionsMain.lua | `DNT Socketed Gems are Supported by Level {0} Rings of Light` | `DNT 插槽宝石为辅助通过等级 {0} 戒指的光芒` | DNT |
| StatDescriptionsMain.lua | `DNT Triggers Level {0} Violent Path when Equipped` | `DNT 装备时触发等级 {0} 狂暴之路` | DNT |
| StatDescriptionsMain.lua | `DNT Unarmed Attacks deal {0} to {1} added Chaos Damage for each Poison on the target, up to 100` | `DNT 空手攻击造成 {0} 到 {1} 附加的混沌伤害每中毒在目标, 最多 100` | DNT |
| StatDescriptionsMain.lua | `DNT Unarmed Non-Vaal Strike Skills target {0} additional nearby Enemies` | `DNT 空手非-瓦尔打击技能目标 {0} 额外附近敌人` | DNT |
| StatDescriptionsMain.lua | `DNT Unarmed Non-Vaal Strike Skills target {0} additional nearby Enemy` | `DNT 空手非-瓦尔打击技能目标 {0} 额外附近敌人` | DNT |
| StatDescriptionsMain.lua | `DNT You have Feeding Frenzy if you've Blocked Recently` | `如果你已被格挡最近，DNT 你拥有喂养狂怒` | DNT |
| StatDescriptionsMain.lua | `DNT You have Onslaught during Effect of any Life Flask` | `DNT 你拥有猛攻期间效果的任何生命药剂` | DNT |
| StatDescriptionsMain.lua | `DNT Your Guard Skill Buffs take Damage for Linked Targets as well as you` | `DNT 你的守护技能增益在为你的链接目标承受伤害的同时，也会为你承受伤害` | DNT |
| StatDescriptionsMain.lua | `DNT Your Minions cannot cast Spells` | `DNT 你的召唤物无法施放法术` | DNT |
| StatDescriptionsMain.lua | `DNT Your Minions cannot use Attacks` | `DNT 你的召唤物无法使用攻击` | DNT |
| StatDescriptionsMain.lua | `DNT Your Minions have {0}% increased Cooldown Recovery Rate with Attacks` | `DNT 你的召唤物的冷却回复速度使用攻击提高{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Your Minions have {0}% increased Cooldown Recovery Rate with Spells` | `DNT 你的召唤物的冷却回复速度使用法术提高{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Your Minions have {0}% reduced Cooldown Recovery Rate with Attacks` | `DNT 你的召唤物的冷却回复速度使用攻击降低{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT Your Minions have {0}% reduced Cooldown Recovery Rate with Spells` | `DNT 你的召唤物的冷却回复速度使用法术降低{0}%` | DNT |
| StatDescriptionsMain.lua | `DNT {0:+d} to all Attributes for each Keystone affecting you` | `DNT {0:+d} 到全属性每基石影响你` | DNT |
| StatDescriptionsMain.lua | `DNT {0}% increased Area of Effect per 10 Rage` | `范围效果每 10 怒火提高DNT {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT {0}% increased Attribute Requirements of equipped Armour` | `属性需求的已装备护甲提高DNT {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT {0}% increased Attribute Requirements of equipped Weapons` | `属性需求的已装备武器提高DNT {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT {0}% increased Chance to Block Attack and Spell Damage for every 100 Life Spent Recently` | `几率到格挡攻击与法术伤害每 100 生命消耗最近提高DNT {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT {0}% increased Explicit Modifier Magnitudes per socketed Abyss Jewel` | `词缀幅度每插槽深渊珠宝提高DNT {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT {0}% reduced Attribute Requirements of equipped Armour` | `属性需求的已装备护甲降低DNT {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT {0}% reduced Attribute Requirements of equipped Weapons` | `属性需求的已装备武器降低DNT {0}%` | DNT |
| StatDescriptionsMain.lua | `DNT {0}% reduced Chance to Block Attack and Spell Damage for every 100 Life Spent Recently` | `几率到格挡攻击与法术伤害每 100 生命消耗最近降低DNT {0}%` | DNT |
| StatDescriptionsMain.lua | `Gain Adrenaline when Stunned, for {0} seconds per 100ms of Stun Duration` | `当眩晕, 持续 {0} 秒每 100ms 的眩晕持续时间时，获得肾上腺素` | ms |
| StatDescriptionsMain.lua | `Grants a random Duelist Ascendancy Notable` | `授予一个随机 Duelist 升华核心` | Duelist |
| StatDescriptionsMain.lua | `Grants a random Marauder Ascendancy Notable` | `授予一个随机 Marauder 升华核心` | Marauder |
| StatDescriptionsMain.lua | `Grants a random Ranger Ascendancy Notable` | `授予一个随机 Ranger 升华核心` | Ranger |
| StatDescriptionsMain.lua | `Grants a random Scion Ascendancy Notable` | `授予一个随机 Scion 升华核心` | Scion |
| StatDescriptionsMain.lua | `Grants a random Shadow Ascendancy Notable` | `授予一个随机 Shadow 升华核心` | Shadow |
| StatDescriptionsMain.lua | `Grants a random Templar Ascendancy Notable` | `授予一个随机 Templar 升华核心` | Templar |
| StatDescriptionsMain.lua | `Grants a random Witch Ascendancy Notable` | `授予一个随机 Witch 升华核心` | Witch |
| StatDescriptionsMain.lua | `Items cannot be sold to or purchased from NPCs` | `不能在NPC处买卖物品` | NPC |
| StatDescriptionsMain.lua | `While your Passive Skill Tree connects to a class' starting location, you gain:\nMarauder: Melee Skills have {0}% increased Area of Effect\nDuelist: {1}% of Attack Damage Leeched as Life\nRanger: {2}% increased Movement Speed\nShadow: {3:+d}% to Critical Strike Chance\nWitch: {4}% of Mana Regenerated per second\nTemplar: Damage Penetrates {5}% Elemental Resistances\nScion: {6:+d} to All Attributes` | `你在天赋树上连接到一个职业的出发位置时，你获得：\n野蛮人：近战技能效果区域扩大 {0}%\nDuelist: {1}% 的攻击伤害偷取作为生命\n移动速度提高Ranger: {2}%\nShadow: {3:+d}% 到暴击率\nWitch: {4}% 的魔力回复的每秒\nTemplar: 伤害穿透 {5}% 元素抗性\nScion: {6:+d} 到全属性` | Duelist, Ranger, Scion, Shadow, Templar, Witch |
| StatDescriptionsMain.lua | `While your Passive Skill Tree connects to a class' starting location, you gain:\nMarauder: {0}% of Life Regenerated per second\nDuelist: {1:+d} metres to Melee Strike Range\nRanger: {2}% increased Flask Charges gained\nShadow: {3}% increased Attack and Cast Speed\nWitch: {4}% increased Skill Effect Duration\nTemplar: {5:+d}% Chance to Block Attack and Spell Damage\nScion: {6}% increased Damage` | `你在天赋树上连接到一个职业的出发位置时，你获得：\n野蛮人：每秒生命再生 {0}%\nDuelist: {1:+d} 米到近战打击范围\n药剂充能获得提高Ranger: {2}%\n攻击与施法速度提高Shadow: {3}%\n技能效果持续时间提高Witch: {4}%\n格挡攻击与法术伤害的几率为Templar: {5:+d}%\n伤害提高Scion: {6}%` | Duelist, Ranger, Scion, Shadow, Templar, Witch |
| TabExtras.lua | `Manage trees... (ctrl-m)` | `管理天赋树...（ctrl-m）` | ctrl-m |
| TabExtras.lua | `Sort gems by DPS:` | `技能宝石排序(DPS):` | DPS |
| TabExtras.lua | `Include in Full DPS:` | `计入最终总和DPS:` | DPS |
| TabExtras.lua | `Unnamed build` | `未命名BD` | BD |
| TabExtras.lua | `Current build:  Unnamed build` | `当前BD：未命名BD` | BD |
| TabExtras.lua | `^7Generate a code to share this build with other Path of Building users:` | `^7生成一段代码，用于与其他PoB用户分享此BD：` | BD, PoB |
| TabExtras.lua | `^7Note: if the account name contains non-ASCII characters it must be pasted into the textbox, not typed manually.` | `^7注意：如果账号名包含非ASCII字符，必须粘贴到文本框，而不能手动输入。` | ASCII |
| TabExtras.lua | `^7To import a build, enter URL or code here:` | `^7要导入BD，请在此输入URL或代码：` | BD, URL |
| TabExtras.lua | `Maxroll` | `Maxroll` | Maxroll |
| TabExtras.lua | `^7You can use Ctrl +/- (or Ctrl+Scroll) to zoom in and out and Ctrl+0 to reset. This field also supports different colors.  Using the caret symbol (^) followed by a Hex code or a number (0-9) will set the color. Below are some common color codes PoB uses:\t` | `^7你可以使用 Ctrl +/-（或 Ctrl+滚轮）缩放，Ctrl+0 重置。此字段也支持不同颜色。使用插入符号 (^) 后跟十六进制代码或数字 (0-9) 即可设置颜色。以下是 PoB 使用的一些常见颜色代码：\t` | Ctrl, PoB |
| TabExtras.lua | `Sort by Full DPS` | `按总DPS排序` | DPS |
| TabExtras.lua | `Minion Full DPS` | `召唤物总DPS` | DPS |
| TabExtras.lua | `Sort by Minion Full DPS` | `按召唤物总DPS排序` | DPS |
| TabExtras.lua | `Sort by Combined DPS` | `按综合DPS排序` | DPS |
| TabExtras.lua | `Minion Combined DPS` | `召唤物综合DPS` | DPS |
| TabExtras.lua | `Sort by Minion Combined DPS` | `按召唤物综合DPS排序` | DPS |
| TabExtras.lua | `Sort by Hit DPS` | `按击中DPS排序` | DPS |
| TabExtras.lua | `Minion Hit DPS` | `召唤物击中DPS` | DPS |
| TabExtras.lua | `Sort by Minion Hit DPS` | `按召唤物击中DPS排序` | DPS |
| TabExtras.lua | `Sort by Impale + Hit DPS` | `按穿刺+击中DPS排序` | DPS |
| TabExtras.lua | `Impale + Hit DPS` | `含穿刺伤总DPS` | DPS |
| TabExtras.lua | `Minion Impale + Hit DPS` | `召唤物穿刺+击中DPS` | DPS |
| TabExtras.lua | `Sort by Minion Impale + Hit DPS` | `按召唤物穿刺+击中DPS排序` | DPS |
| TabExtras.lua | `Sort by DoT DPS` | `按持续伤害DPS排序` | DPS |
| TabExtras.lua | `Minion DoT DPS` | `召唤物持续伤害DPS` | DPS |
| TabExtras.lua | `Sort by Minion DoT DPS` | `按召唤物持续伤害DPS排序` | DPS |
| TabExtras.lua | `Sort by Bleed DPS` | `按流血DPS排序` | DPS |
| TabExtras.lua | `Minion Bleed DPS` | `召唤物流血DPS` | DPS |
| TabExtras.lua | `Sort by Minion Bleed DPS` | `按召唤物流血DPS排序` | DPS |
| TabExtras.lua | `Sort by Ignite DPS` | `按点燃DPS排序` | DPS |
| TabExtras.lua | `Minion Ignite DPS` | `召唤物点燃DPS` | DPS |
| TabExtras.lua | `Sort by Minion Ignite DPS` | `按召唤物点燃DPS排序` | DPS |
| TabExtras.lua | `Sort by Poison DPS` | `按中毒DPS排序` | DPS |
| TabExtras.lua | `Minion Poison DPS` | `召唤物中毒DPS` | DPS |
| TabExtras.lua | `Sort by Minion Poison DPS` | `按召唤物中毒DPS排序` | DPS |
| TabExtras.lua | `^7Hit DPS:` | `^7击中DPS：` | DPS |
| TabExtras.lua | `Bleed DPS:` | `流血 DPS:` | DPS |
| TabExtras.lua | `Bleed DPS^7:` | `流血DPS` | DPS |
| TabExtras.lua | `CWDT Threshold:` | `CWDT阈值:` | CWDT |
| TabExtras.lua | `DPS Multiplier:` | `DPS加成:` | DPS |
| TabExtras.lua | `DPS Multiplier^7:` | `DPS加成` | DPS |
| TabExtras.lua | `Decay DPS:` | `腐蚀 DPS:` | DPS |
| TabExtras.lua | `Decay DPS^7:` | `凋零DPS` | DPS |
| TabExtras.lua | `Dots and Build Degens^7:` | `持续伤害与BD减益` | BD |
| TabExtras.lua | `ES % per second:` | `ES每秒百分比消耗:` | ES |
| TabExtras.lua | `ES Gain Rate:` | `ES击回速率:` | ES |
| TabExtras.lua | `ES Gain on Kill:` | `击杀ES回复:` | ES |
| TabExtras.lua | `ES Gain per Hit:` | `ES击回(每次击中):` | ES |
| TabExtras.lua | `ES Leech Cap:` | `ES偷取极限:` | ES |
| TabExtras.lua | `ES Leech Rate:` | `ES偷取速率:` | ES |
| TabExtras.lua | `ES Leech per Hit:` | `ES偷取(每次击中):` | ES |
| TabExtras.lua | `ES on Block:` | `格挡时回复ES:` | ES |
| TabExtras.lua | `ES on Spell Block:` | `格挡法术时回复ES:` | ES |
| TabExtras.lua | `ES on Suppression:` | `压制时ES回复:` | ES |
| TabExtras.lua | `ES per second:` | `ES每秒消耗:` | ES |
| TabExtras.lua | `Effective DPS Mod:` | `有效DPS修正:` | DPS |
| TabExtras.lua | `Effective DPS Mod^7:` | `有效DPS修正` | DPS |
| TabExtras.lua | `Enemy ES Recovery:` | `敌人ES回复:` | ES |
| TabExtras.lua | `Enemy PvP Multiplier:` | `敌人PVP加成:` | PVP |
| TabExtras.lua | `Enemy PvP Multiplier^7:` | `敌人PvP加成` | PvP |
| TabExtras.lua | `Ignite DPS:` | `点燃 DPS:` | DPS |
| TabExtras.lua | `Ignite DPS^7:` | `点燃DPS` | DPS |
| TabExtras.lua | `Impale DPS:` | `穿刺 DPS:` | DPS |
| TabExtras.lua | `Impale DPS^7:` | `穿刺DPS` | DPS |
| TabExtras.lua | `Increased Energy Shield Regeneration Rate:` | `ES再生速率提高:` | ES |
| TabExtras.lua | `MH Eff. DPS Mod:` | `有效DPS修正(主):` | DPS |
| TabExtras.lua | `MH Eff. DPS Mod^7:` | `主手有效DPS修正` | DPS |
| TabExtras.lua | `MH PvP Average Hit:` | `平均PVP击中伤(主):` | PVP |
| TabExtras.lua | `MH PvP Average Hit^7:` | `主手PvP平均击中` | PvP |
| TabExtras.lua | `More Energy Shield Regeneration Rate:` | `ES再生速率总增:` | ES |
| TabExtras.lua | `OH Eff. DPS Mod:` | `有效DPS修正(副):` | DPS |
| TabExtras.lua | `OH Eff. DPS Mod^7:` | `副手有效DPS修正` | DPS |
| TabExtras.lua | `OH PvP Average Hit:` | `平均PVP击中伤(副):` | PVP |
| TabExtras.lua | `OH PvP Average Hit^7:` | `副手PvP平均击中` | PvP |
| TabExtras.lua | `Poison DPS:` | `中毒 DPS:` | DPS |
| TabExtras.lua | `Poison DPS^7:` | `中毒DPS` | DPS |
| TabExtras.lua | `PvP Average Dmg:` | `PVP平均伤害:` | PVP |
| TabExtras.lua | `PvP Average Dmg^7:` | `PvP平均伤害` | PvP |
| TabExtras.lua | `PvP Hit taken:` | `承受PVP击中伤害:` | PVP |
| TabExtras.lua | `PvP Hit taken^7:` | `PvP承受命中` | PvP |
| TabExtras.lua | `PvP Multiplier:` | `PVP加成:` | PVP |
| TabExtras.lua | `PvP Multiplier^7:` | `PvP加成` | PvP |
| TabExtras.lua | `Skill DPS:` | `技能 DPS:` | DPS |
| TabExtras.lua | `Skill DPS^7:` | `技能DPS` | DPS |
| TabExtras.lua | `Skill DoT DPS:` | `技能持续伤害DPS:` | DPS |
| TabExtras.lua | `Skill DoT DPS^7:` | `技能持续伤害DPS` | DPS |
| TabExtras.lua | `Skill PvP Average Hit:` | `技能PVP平均击中伤:` | PVP |
| TabExtras.lua | `Skill PvP Average Hit^7:` | `技能PvP平均击中` | PvP |
| TabExtras.lua | `Skill PvP DPS:` | `技能PVP DPS:` | DPS, PVP |
| TabExtras.lua | `Skill PvP DPS^7:` | `技能PvP DPS` | DPS, PvP |
| TabExtras.lua | `Total Poison DPS:` | `总中毒DPS:` | DPS |
| TabExtras.lua | `Total Poison DPS^7:` | `总中毒DPS` | DPS |
| TabExtras.lua | `Tvalue Override (ms):` | `Tvalue覆盖(毫秒):` | Tvalue |
| TabExtras.lua | `Effective DPS:` | `有效DPS` | DPS |
| TabExtras.lua | `Combined DPS:` | `结合 DPS:` | DPS |
| TabExtras.lua | `DoT DPS:` | `持续伤 DPS:` | DPS |
| TabExtras.lua | `Full DPS:` | `最终总和DPS:` | DPS |
| TabExtras.lua | `Hit DPS:` | `击中 DPS:` | DPS |
| TabExtras.lua | `(FullDPS)` | `（计入总DPS）` | DPS |
| TabExtras.lua | `Not supported in PoB yet` | `PoB 尚不支持` | PoB |
| Tabs.lua | `Effective DPS` | `有效DPS` | DPS |
| Tabs.lua | `Full DPS` | `最终总和DPS` | DPS |
| Tabs.lua | `Combined DPS` | `结合DPS` | DPS |
| Tabs.lua | `Hit DPS` | `击中DPS` | DPS |
| Tabs.lua | `DoT DPS` | `持续伤 DPS` | DPS |
| Tabs.lua | `Bleed DPS` | `流血 DPS` | DPS |
| Tabs.lua | `Ignite DPS` | `点燃 DPS` | DPS |
| Tabs.lua | `Poison DPS` | `中毒 DPS` | DPS |
| Tabs.lua | `Show all skills, not just those used by this build.` | `显示所有技能,而不是只显示当前 BD 的技能.` | BD |
| Tabs.lua | `JSON is valid` | `JSON有效` | JSON |
| Tabs.lua | `Invalid JSON format (character missing)` | `无效JSON格式（缺少角色）` | JSON |
| Tabs.lua | `Invalid JSON format (decode error)` | `无效JSON格式（解码错误）` | JSON |
| Tabs.lua | `Invalid JSON format (equipment or passives missing)` | `无效JSON格式（缺少装备或天赋）` | JSON |
| Tabs.lua | `Your Build` | `你的BD` | BD |
| Tabs.lua | `Copy Config from Compare Build` | `从对比BD复制配置` | BD |
| Tabs.lua | `Invalid build code` | `无效BD代码` | BD |

## B 类残留词索引（按出现次数降序）

| 残留词 | 次数 | 示例文件 |
|---|---|---|
