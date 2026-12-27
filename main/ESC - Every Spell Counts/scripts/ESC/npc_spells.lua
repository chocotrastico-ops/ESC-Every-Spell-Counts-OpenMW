-- ESC - Every Spell Counts: decides which spells NPCs know.
--
-- OpenMW only gives auto-stat NPCs spells that carry the auto-calc flag, and ESC
-- turns that flag off on the spells it changes so it can set its own costs. This
-- global script re-runs OpenMW 0.51.0's picking rules (mwmechanics/autocalcspell.cpp,
-- autoCalcNpcSpells) with vanilla's baked costs and record order, so each NPC who sells
-- spells gets every spell ID it gets in vanilla, except curses. Those IDs carry ESC's effects.
-- The engine still hands out the spells ESC leaves vanilla (auto-calc on), and has room for more of
-- them than in vanilla. Enemies keep only the useful ones (docs/DECISIONS.md, decision 30).
-- Everyone who doesn't sell spells is a possible enemy and picks from a shorter list (decision 21).
-- It also gives Bandit's Cure to everyone who knows some Restoration and isn't a vendor (decision 18),
-- and Blind to auto-stat enemies who are good at Illusion (decision 30).
--
-- Cost: the picking runs one to three times per NPC record per session (cached), then each
-- activation is one table lookup and one check per spell that the NPC knows or should know. No saved data:
-- added spells are stored in the save by the engine itself, and spells that the plugins
-- give to an NPC come back when a save is loaded, so they are taken away again.
-- Tested by dev/engine_tests (npcs), which compares every NPC with the engine's own pick.

local core = require('openmw.core')
local types = require('openmw.types')

-- Spells that aren't in the game can't be picked. If every one still has auto-calc on,
-- ESC's plugin isn't loaded: the engine hands them all out itself and there is nothing to do.
local DATA = {}
local GIVEN_BY_GAME = {} -- the spells that still have auto-calc on, as a set of IDs
local NOT_FROM_GAME = {} -- the others
local needed = false
do
    local records = core.magic.spells.records
    for _, row in ipairs(require('scripts.ESC.npc_spell_data')) do
        local spell = records[row.id]
        if spell then
            DATA[#DATA + 1] = row
            if spell.isAutocalc then
                GIVEN_BY_GAME[row.id] = true
            else
                NOT_FROM_GAME[row.id] = true
                needed = true
            end
        end
    end
end
if not needed then
    print("[ESC] The plugin '[ESC] - [Every Spell Counts].ESP' is not loaded, so the NPC spell script does nothing.")
    return {}
end

local fNPCbaseMagickaMult = core.getGMST('fNPCbaseMagickaMult')
local iTimesCanCast = core.getGMST('iAutoSpellTimesCanCast')
local iAttSkillMin = core.getGMST('iAutoSpellAttSkillMin')
local fAutoSpellChance = core.getGMST('fAutoSpellChance')
local SCHOOL_LIMITS = {
    alteration = core.getGMST('iAutoSpellAlterationMax'),
    conjuration = core.getGMST('iAutoSpellConjurationMax'),
    destruction = core.getGMST('iAutoSpellDestructionMax'),
    illusion = core.getGMST('iAutoSpellIllusionMax'),
    mysticism = core.getGMST('iAutoSpellMysticismMax'),
    restoration = core.getGMST('iAutoSpellRestorationMax'),
}

local ATTRIBUTES = { 'strength', 'intelligence', 'willpower', 'agility', 'speed', 'endurance', 'personality', 'luck' }

-- Spells that only people who sell spells keep. Enemies wasted their magicka on them instead of
-- using their real attacks, poison above all, and most of them only get in the player's way.
local SELLERS_ONLY = {
    'wearying touch', 'exhausting touch', 'ordeal of st. olms', 'wild exhaustion',
    'burden', 'burden touch', 'burden of sin', 'heavy burden', 'heavy burden touch',
    'great burden of sin', 'crushing burden touch', 'crushing burden of sin',
    'weary', 'cruel weary', 'dire weary',
    'dire weakness to fire', 'dire weakness to frost', 'dire weakness to shock',
    'dire weakness to magicka', 'dire weakness to poison',
    'fire shield', 'frost shield', 'lightning shield',
    'strong fire shield', 'strong frost shield', 'strong shock shield',
}
-- The one spell of each kind that enemies may keep, if they are good enough at its school.
local EXPERTS_ONLY = { sleep = 'destruction', ['crushing burden'] = 'alteration' }
local EXPERT_SKILL = 65
-- Auto-stat enemies don't get these either (decisions 34 and 38): they hardly matter in a fight, but the AI cast
-- them instead of a real attack, or never casts them. Viperbolt is only here because three long poisons were too many.
-- People whose spells were chosen by hand keep them.
local USELESS = {
    -- absorb an attribute (absorb luck [ranged] and absorb willpower [ranged] are in ODD)
    'absorb agility', 'absorb agility [ranged]', 'absorb endurance', 'absorb endurance [ranged]',
    'absorb intelligence', 'absorb intelligence [ranged]', 'absorb luck', 'absorb personality',
    'absorb personality [ranged]', 'absorb speed', 'absorb speed [ranged]', 'absorb strength',
    'absorb strength [ranged]', 'absorb willpower', 'red despair', 'crimson despair',
    'blood despair', 'temptation', 'wild temptation', 'tempting touch', -- lower Willpower
    'spite', 'wild spite', 'spite touch', -- lower Personality
    -- lower a skill that no fight needs
    'drain enchant', 'drain alchemy', 'drain athletics', 'drain acrobatics', 'drain sneak',
    'touchdrain enchant', 'touchdrain alchemy', 'touchdrain athletics', 'touchdrain acrobatics', 'touchdrain sneak',
    'viperbolt',
    -- never cast in a fight: Reflect, Spell Absorption, strong elemental resistances and wards
    'reflect', "sotha's mirror", 'strong reflect', "shalidor's mirror", "llivam's reversal", 'wild reflect',
    'spell absorption', "vivec's feast", 'weak spelldrinker', 'strong spelldrinker', "tranasa's spelltrap",
    'wild spelldrinker', 'strong resist fire', 'strong resist frost', 'strong resist shock',
    'great resist fire', 'great resist frost', 'great resist shock',
    'flameguard', 'frostguard', 'shockguard', 'poisonguard', 'magickguard',
}
-- Curses are for the undead and the Daedra (decision 29), so they aren't in npc_spell_data.lua. This list
-- takes them away from people met in an older save. A curse in a hand-written spell list stays: only
-- auto-stat NPCs lose theirs, and none of them has a curse of its own.
local CURSES = {
    'ghost curse', 'blood curse: fatigue', 'ash curse: fatigue', 'ash curse: health', 'ash curse: spell points',
}
for _, target in ipairs({
    'agility', 'endurance', 'fatigue', 'health', 'intelligence', 'luck', 'personality', 'speed', 'spell points',
    'strength', 'willpower',
}) do
    for _, kind in ipairs({ 'curse ', 'grave curse: ', 'dread curse: ' }) do CURSES[#CURSES + 1] = kind .. target end
end

-- What the engine adds on top of the picks is taken away from auto-stat enemies (decision 30): lockpicking,
-- 5% Dispels, short shields, weak drains. Many of these outrank a fireball in OpenMW's combat AI.
-- These three stay, because an enemy can use them: two heal the caster, one is a summon.
for _, id in ipairs({ "troll's blood", 'strong heal companion', 'ghost guard' }) do GIVEN_BY_GAME[id] = nil end
-- So does Shard, a cheap attack. ESC changes it and the spells below since decision 37, so the game no longer
-- hands them out. The script picks as if it still did, and gives Shard to the same people as before.
local SHARD = 'shard'
for _, id in ipairs({
    'absorb agility [ranged]', 'absorb endurance [ranged]', 'absorb intelligence [ranged]',
    'absorb luck [ranged]', 'absorb willpower [ranged]', 'clumsiness', 'command beast', 'drain acrobatics',
    'drain blunt weapon', 'drain enchant', 'drain illusion', 'drain light armor', 'drain marksman',
    'drain medium armor', 'drain short blade', 'drain sneak', 'fierce fire shield', 'fierce frost shield',
    'fierce shock shield', 'frenzy humanoid', 'misfortunate touch', 'shard', 'shock shield', 'spell drain',
    'spite touch', 'strain', 'straining touch', 'tempting touch', 'touchdrain agility', 'touchdrain alteration',
    'touchdrain block', 'touchdrain mercantile', 'touchdrain security', 'weakening touch',
    'weakness to blight disease', 'weakness to corprus disease', 'weakness to corpus disease',
    'wild clumsiness', 'wild strain', 'wild torpor',
}) do NOT_FROM_GAME[id] = nil end
-- These go even if vanilla's rules pick them. They leave after the picking, so no other spell loses its place.
local ODD = {}
for _, id in ipairs({
    'test_spell', -- a leftover of the developers
    'slave belt', 'self dispel', 'touch dispel', -- Dispel 5%
    'fierce fire shield', 'fierce frost shield', 'fierce shock shield', 'shock shield', -- like the bigger shields above
    'weakness to blight disease', 'weakness to corprus disease', 'weakness to corpus disease', -- never cast
    'absorb luck [ranged]', 'absorb willpower [ranged]', -- like the ones in USELESS
}) do ODD[id] = true end
-- A poisoned enemy casts these on you, not on itself (decision 30). Only sellers keep them.
local TOUCH_CURES = { "seryn's gift", 'cure poison touch' }

-- The spells that this NPC may not know, as a set of IDs.
local function forbiddenSpells(actor, record)
    local forbidden = {}
    if record.servicesOffered.Spells then return forbidden end
    for _, id in ipairs(SELLERS_ONLY) do forbidden[id] = true end
    if record.isAutocalc then
        for _, id in ipairs(CURSES) do forbidden[id] = true end
    end
    for id, skill in pairs(EXPERTS_ONLY) do
        if types.NPC.stats.skills[skill](actor).base < EXPERT_SKILL then forbidden[id] = true end
    end
    return forbidden
end

-- Rounds like the engine: halves go to the even number.
local function round(x)
    local low = math.floor(x)
    local rest = x - low
    if rest > 0.5 or (rest == 0.5 and low % 2 == 1) then return low + 1 end
    return low
end

-- Races and classes are worked out once and kept: reading a game record from Lua is much
-- slower than reading a table, and many NPCs share them.
local function cached(compute)
    local values = {}
    return function(id)
        local value = values[id]
        if value == nil then
            value = compute(id) or false
            values[id] = value
        end
        return value
    end
end

local getRace = cached(function(id)
    local record = types.NPC.races.record(id)
    if not record then return nil end
    local race = { male = {}, female = {}, skills = {}, powers = {} }
    for _, attribute in ipairs(ATTRIBUTES) do
        local values = record.attributes[attribute]
        race.male[attribute], race.female[attribute] = values.male, values.female
    end
    for skill, bonus in pairs(record.skills) do race.skills[skill] = bonus end
    for _, spell in ipairs(record.spells) do race.powers[spell:lower()] = true end
    return race
end)

-- What a class gives to each attribute and skill: a starting bonus and a gain per level.
local getClass = cached(function(id)
    local record = types.NPC.classes.record(id)
    if not record then return nil end
    local class = { attributeBonus = {}, attributeGain = {}, skillBonus = {}, skillGain = {} }
    local weight, bonus = {}, {}
    for _, skill in ipairs(record.minorSkills) do weight[skill], bonus[skill] = 0.5, 10 end
    for _, skill in ipairs(record.majorSkills) do weight[skill], bonus[skill] = 1, (bonus[skill] or 0) + 25 end
    for _, attribute in ipairs(ATTRIBUTES) do
        class.attributeBonus[attribute], class.attributeGain[attribute] = 0, 0
    end
    for _, attribute in ipairs(record.attributes) do
        class.attributeBonus[attribute] = class.attributeBonus[attribute] + 10
    end
    for _, skill in ipairs(core.stats.Skill.records) do
        local sid, attribute = skill.id, skill.attribute
        local special = skill.specialization == record.specialization
        class.attributeGain[attribute] = class.attributeGain[attribute] + (weight[sid] or 0.2)
        class.skillBonus[sid] = 5 + (bonus[sid] or 0) + (special and 5 or 0)
        class.skillGain[sid] = (weight[sid] and 1 or 0.1) + (special and 0.5 or 0)
    end
    return class
end)

-- Port of autoCalculateAttributes and autoCalculateSkills (mwclass/npc.cpp). Returns one
-- table with the NPC's attributes and skills.
-- The stats are worked out from the NPC's record, not read from the NPC: the engine
-- picks spells before the NPC's own script runs, and the vampires' scripts then raise
-- their stats (vampire abilities, SetRestoration). Reading them gives the wrong spells.
local function autoStats(race, class, isMale, level)
    local stats, levels = {}, level - 1
    for id, value in pairs(isMale and race.male or race.female) do
        stats[id] = math.min(round(value + class.attributeBonus[id] + levels * class.attributeGain[id]), 100)
    end
    for id, bonus in pairs(class.skillBonus) do
        stats[id] = math.min(round(bonus + (race.skills[id] or 0) + levels * class.skillGain[id]), 100)
    end
    return stats
end

-- attrSkillCheck
local function meetsNeeds(needs, stats)
    for k = 1, #needs do
        if stats[needs[k]] < iAttSkillMin then return false end
    end
    return true
end

-- calcWeakestSchool
local function weakestSchool(effects, stats)
    local school
    local minChance = math.huge
    for k = 1, #effects do
        local effect = effects[k] -- { school, cost term }
        local chance = 2 * stats[effect[1]] - effect[2]
        if chance < minChance then
            minChance = chance
            school = effect[1]
        end
    end
    return school
end

-- Port of autoCalcNpcSpells. Returns the list of picked spell IDs (may be empty).
-- Forbidden spells are passed over, so their places go to other spells.
local function pickSpells(actor, record, forbidden)
    local race, class = getRace(record.race), getClass(record.class)
    if not race or not class then return {} end
    local stats = autoStats(race, class, record.isMale, types.Actor.stats.level(actor).current)

    -- The dearest spell the NPC can cast often enough, and per school the dearest one it
    -- casts well enough (calcAutoCastChance). Most spells are ruled out by these two alone.
    local maxCost = fNPCbaseMagickaMult * stats.intelligence / iTimesCanCast
    local bonus = 0.2 * stats.willpower + 0.1 * stats.luck
    local caps = {}
    for school, limit in pairs(SCHOOL_LIMITS) do
        caps[school] = {
            count = 0, limit = limit, reached = limit <= 0, minCost = math.huge, weakest = nil,
            maxCost = 2 * stats[school] + bonus - fAutoSpellChance,
        }
    end

    local selected = {} -- rows of DATA, in pick order
    for i = 1, #DATA do
        local row = DATA[i]
        local cost = row.cost
        if cost <= maxCost and not forbidden[row.id] then
            local cap = caps[row.school or weakestSchool(row.effects, stats)]
            if (cost <= cap.maxCost or row.always)
                and not (cap.reached and cost <= cap.minCost)
                and not (row.needs and not meetsNeeds(row.needs, stats))
                and not race.powers[row.id]
            then
                selected[#selected + 1] = row
                if cap.reached then
                    -- Vanilla quirk kept on purpose: the weakest spell is searched
                    -- across ALL schools, as in OpenMW (see its comment there).
                    for k = 1, #selected do
                        if selected[k] == cap.weakest then
                            table.remove(selected, k)
                            break
                        end
                    end
                    cap.minCost = math.huge
                    for k = 1, #selected do
                        local c = selected[k].cost
                        if c < cap.minCost then
                            cap.minCost = c
                            cap.weakest = selected[k]
                        end
                    end
                else
                    cap.count = cap.count + 1
                    if cap.count == cap.limit then cap.reached = true end
                    if cost < cap.minCost then
                        cap.weakest = row
                        cap.minCost = cost
                    end
                end
            end
        end
    end

    local ids = {}
    for k = 1, #selected do ids[k] = selected[k].id end
    return ids
end

local function isVendor(record)
    return record.servicesOffered.Barter or record.servicesOffered.Spells
end

local BANDITS_CURE = 'esc_bandits_cure'
local BANDITS_CURE_SKILL = 20 -- Restoration

-- Every NPC, not only the auto-stat ones. Vendors are left out so that nobody sells it.
local function getsBanditsCure(actor, record)
    return not isVendor(record) and types.NPC.stats.skills.restoration(actor).base >= BANDITS_CURE_SKILL
end

local BLIND = 'blindself' -- the ranged one: vanilla's hits the caster, ESC's hits you
local BLIND_SKILL = 40 -- Illusion

-- NPC record ID -> { give = list of spell IDs, forbidden = set of spell IDs, picked = set of spell IDs for auto-stat enemies }
local cache = {}

local function mayNotKnow(known, id)
    return known.forbidden[id] or known.picked and (ODD[id] or GIVEN_BY_GAME[id] and not known.picked[id])
end

local function onActorActive(actor)
    if actor.type ~= types.NPC then return end
    local known = cache[actor.recordId]
    if not known then
        local record = types.NPC.record(actor)
        local forbidden = forbiddenSpells(actor, record)
        local give = record.isAutocalc and pickSpells(actor, record, forbidden) or {}
        if record.isAutocalc and not record.servicesOffered.Spells then
            -- Pick again without the useless spells, so that others fill their places. Because of the quirk in
            -- pickSpells that alone could cost somebody a good attack, so the first picks stay as well.
            local first = give
            for _, id in ipairs(USELESS) do forbidden[id] = true end
            give = pickSpells(actor, record, forbidden)
            local has = {}
            for _, id in ipairs(give) do has[id] = true end
            for _, id in ipairs(first) do
                if not has[id] and not forbidden[id] then give[#give + 1] = id end
            end
        end
        if not record.servicesOffered.Spells then
            for _, id in ipairs(TOUCH_CURES) do forbidden[id] = true end
        end
        known = { give = give, forbidden = forbidden }
        if record.isAutocalc and not record.servicesOffered.Spells then
            known.picked = {}
            for _, id in ipairs(give) do known.picked[id] = true end
            local race = getRace(record.race)
            for id in pairs(race and race.powers or {}) do known.picked[id] = true end -- a race's own spells stay
            for _, id in ipairs(pickSpells(actor, record, NOT_FROM_GAME)) do
                if id == SHARD then give[#give + 1] = SHARD end
            end
            if not isVendor(record) and types.NPC.stats.skills.illusion(actor).base >= BLIND_SKILL then
                give[#give + 1] = BLIND
            end
        end
        if getsBanditsCure(actor, record) then give[#give + 1] = BANDITS_CURE end
        cache[actor.recordId] = known
    end
    local spells = types.Actor.spells(actor)
    -- Every ID is checked: the engine may have given some itself (spells ESC leaves vanilla).
    for _, id in ipairs(known.give) do
        if not spells[id] and not mayNotKnow(known, id) then spells:add(id) end
    end
    -- Hand-written spell lists, the engine's own picks, and people met before this rule existed.
    local remove = {}
    for _, spell in ipairs(spells) do
        if mayNotKnow(known, spell.id) then remove[#remove + 1] = spell.id end
    end
    for _, id in ipairs(remove) do spells:remove(id) end
end

return {
    engineHandlers = {
        onActorActive = onActorActive,
    },
}
