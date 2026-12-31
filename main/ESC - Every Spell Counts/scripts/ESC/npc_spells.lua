-- ESC - Every Spell Counts: decides which spells NPCs know.
--
-- Spell sellers: OpenMW only gives auto-stat NPCs spells that carry the auto-calc flag, and ESC
-- turns that flag off on the spells it changes so it can set its own costs. This
-- global script re-runs OpenMW 0.51.0's picking rules (mwmechanics/autocalcspell.cpp,
-- autoCalcNpcSpells) with vanilla's baked costs and record order, so each NPC who sells
-- spells gets every spell ID it gets in vanilla, except curses. Those IDs carry ESC's effects.
-- Some sellers also get the spells of merchant_spells.lua (decision 40).
-- Enemies are everyone who doesn't sell spells. If the game would pick their spells, they get
-- the ones of enemy_spells.lua instead: by class, skill and magicka (docs/DECISIONS.md, decision 39).
-- Enemies with a hand-written spell list keep it, except for a few spells (decisions 21, 39 and 40).
-- Creatures keep theirs too, but for the shop's Absorb Health and Paralyze spells they get the enemies' versions (decisions 45 and 47).
-- Everyone who knows some Restoration and isn't a vendor also gets Bandit's Cure (decision 18).
--
-- Cost: the choice is made once per NPC record per session (cached), then each
-- activation is one table lookup and one check per spell that the NPC knows or should know. No saved data:
-- added spells are stored in the save by the engine itself, and spells that the plugins
-- give to an NPC come back when a save is loaded, so they are taken away again.
-- Tested by dev/engine_tests (npcs), which spawns every NPC in the game.

local core = require('openmw.core')
local types = require('openmw.types')

-- Spells that aren't in the game can't be picked. If every one still has auto-calc on,
-- ESC's plugin isn't loaded: the engine hands them all out itself and there is nothing to do.
local DATA = {}
local needed = false
local records = core.magic.spells.records
for _, row in ipairs(require('scripts.ESC.npc_spell_data')) do
    local spell = records[row.id]
    if spell then
        DATA[#DATA + 1] = row
        if not spell.isAutocalc then needed = true end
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

-- The only spell of the pool that a script teaches to an auto-stat NPC (Krieps in Tamriel Rebuilt), so nobody loses it.
local TAUGHT = 'poisonous touch'

-- Everything that the game or an older ESC may have given to an auto-stat enemy, as a set of IDs.
local OLD_SPELLS = {}
for _, row in ipairs(DATA) do OLD_SPELLS[row.id] = true end
for _, id in ipairs(CURSES) do OLD_SPELLS[id] = true end

-- The two tables that people edit. The game ignores capital letters in IDs, but comparing them in Lua doesn't. So
-- every ID is turned into small letters here, and whatever the game doesn't know is named in the log.
local function warn(file, text) print('[ESC] ' .. file .. '.lua: ' .. text) end

local function spellId(file, id)
    id = id:lower()
    if not records[id] then warn(file, "no spell has the ID '" .. id .. "'.") end
    return id
end

local function checkSchool(school, where)
    if not SCHOOL_LIMITS[school] then warn('enemy_spells', where .. " has the unknown school '" .. tostring(school) .. "'.") end
end

local ENEMY = require('scripts.ESC.enemy_spells')
local BEFORE_POISON = {}
for _, id in ipairs(ENEMY.beforePoison) do BEFORE_POISON[spellId('enemy_spells', id)] = true end
for _, job in ipairs(ENEMY.jobs) do
    checkSchool(job.school, "the job '" .. job.job .. "'")
    for _, row in ipairs(job.rows) do
        for i = 2, #row do
            row[i] = spellId('enemy_spells', row[i])
            OLD_SPELLS[row[i]] = true
        end
    end
end
OLD_SPELLS[TAUGHT] = nil

-- What enemy_spells.lua says about enemies with a hand-written spell list.
local NOT_FOR_ENEMIES, EXPERTS_ONLY, INSTEAD = {}, {}, {}
local HAND_WRITTEN = ENEMY.handWritten
if not HAND_WRITTEN then -- somebody's own copy of the table, from ESC 0.26.1 or older
    warn('enemy_spells', "the part 'handWritten' is missing, so enemies with a hand-written list keep all their spells.")
    HAND_WRITTEN = { never = {}, expertsOnly = {}, instead = {} }
end
local EXPERT_SKILL = HAND_WRITTEN.expertSkill
for _, id in ipairs(HAND_WRITTEN.never) do NOT_FOR_ENEMIES[#NOT_FOR_ENEMIES + 1] = spellId('enemy_spells', id) end
for id, school in pairs(HAND_WRITTEN.expertsOnly) do
    checkSchool(school, "'" .. id .. "' in expertsOnly")
    if SCHOOL_LIMITS[school] then EXPERTS_ONLY[spellId('enemy_spells', id)] = school end
end
for id, other in pairs(HAND_WRITTEN.instead) do
    INSTEAD[spellId('enemy_spells', id)] = spellId('enemy_spells', other)
end
-- The spells that only a player should cast, and what enemies get for them. Also for creatures.
local ENEMY_VERSION = {}
for id, other in pairs(ENEMY.enemyVersion or {}) do -- nil in somebody's own copy of the table, from ESC 0.27.0 or older
    id, other = spellId('enemy_spells', id), spellId('enemy_spells', other)
    ENEMY_VERSION[id], INSTEAD[id] = other, other
    OLD_SPELLS[id] = true -- in an older save, enemies whose spells the game picks may know it
end

-- What merchant_spells.lua adds: NPC record ID -> list of spell IDs.
local FOR_SALE = {}
for _, group in ipairs(require('scripts.ESC.merchant_spells')) do
    local ids = {}
    for _, id in ipairs(group.spells) do
        id = spellId('merchant_spells', id)
        if records[id] then ids[#ids + 1] = id end
    end
    for _, merchant in ipairs(group.merchants) do
        merchant = merchant:lower()
        if not FOR_SALE[merchant] then
            FOR_SALE[merchant] = {}
            local record = types.NPC.records[merchant]
            if not record then
                warn('merchant_spells', "nobody has the ID '" .. merchant .. "'.")
            elseif not record.servicesOffered.Spells then
                warn('merchant_spells', "'" .. merchant .. "' doesn't sell spells, so gets none.")
            end
        end
        for _, id in ipairs(ids) do table.insert(FOR_SALE[merchant], id) end
    end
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
    local race = { male = {}, female = {}, skills = {}, powers = {}, magickaMult = fNPCbaseMagickaMult }
    for _, attribute in ipairs(ATTRIBUTES) do
        local values = record.attributes[attribute]
        race.male[attribute], race.female[attribute] = values.male, values.female
    end
    for skill, bonus in pairs(record.skills) do race.skills[skill] = bonus end
    for _, id in ipairs(record.spells) do
        race.powers[id:lower()] = true
        local spell = records[id]
        if spell and spell.type == core.magic.SPELL_TYPE.Ability then
            for _, effect in ipairs(spell.effects) do
                if effect.id == 'fortifymaximummagicka' then
                    race.magickaMult = race.magickaMult + effect.magnitudeMax / 10
                end
            end
        end
    end
    return race
end)

-- What a class gives to each attribute and skill: a starting bonus and a gain per level.
local getClass = cached(function(id)
    local record = types.NPC.classes.record(id)
    if not record then return nil end
    local class = { attributeBonus = {}, attributeGain = {}, skillBonus = {}, skillGain = {}, rank = {} }
    local weight, bonus = {}, {}
    for _, skill in ipairs(record.minorSkills) do weight[skill], bonus[skill], class.rank[skill] = 0.5, 10, 'minor' end
    for _, skill in ipairs(record.majorSkills) do
        weight[skill], bonus[skill], class.rank[skill] = 1, (bonus[skill] or 0) + 25, 'major'
    end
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

-- A number from 1 to count that always is the same for the same text.
local function choose(text, count)
    local hash = 0
    for i = 1, #text do hash = (hash * 31 + text:byte(i)) % 65521 end
    return hash % count + 1
end

-- An enemy's spells, by the rules in enemy_spells.lua. Returns a list of spell IDs (may be empty).
local function enemySpells(recordId, race, class, stats)
    local ids = {}
    local mostCost = race.magickaMult * stats.intelligence * ENEMY.costLimit
    local poisonFirst = class.rank.destruction == 'major'
    for _, job in ipairs(ENEMY.jobs) do
        local rank = class.rank[job.school]
        if rank == 'major' or rank == 'minor' and job.minor then
            for _, row in ipairs(job.rows) do
                local options = {}
                if stats[job.school] >= row[1] then
                    for i = 2, #row do
                        local spell = records[row[i]]
                        if spell and spell.cost <= mostCost and not (poisonFirst and BEFORE_POISON[row[i]]) then
                            options[#options + 1] = row[i]
                        end
                    end
                end
                if #options > 0 then
                    ids[#ids + 1] = options[choose(recordId .. job.job, #options)]
                    break
                end
            end
        end
    end
    return ids
end

-- Port of autoCalcNpcSpells, for people who sell spells. Returns a list of spell IDs (may be empty).
local function sellerSpells(race, stats)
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
        if cost <= maxCost then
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

-- The spells that an enemy with a hand-written list may not know, as a set of IDs.
local function forbiddenSpells(actor)
    local forbidden = {}
    for _, id in ipairs(NOT_FOR_ENEMIES) do forbidden[id] = true end
    for id in pairs(INSTEAD) do forbidden[id] = true end
    for id, skill in pairs(EXPERTS_ONLY) do
        if types.NPC.stats.skills[skill](actor).base < EXPERT_SKILL then forbidden[id] = true end
    end
    return forbidden
end

-- What an NPC should know. give: list of spell IDs. For an enemy also one of these:
-- allowed: if the game picked its spells, the only ones of OLD_SPELLS that it may keep, as a set of IDs;
-- forbidden: if its list is hand-written, the ones that it may not keep, as a set of IDs.
local function decide(actor, record)
    local known = { give = {} }
    local isEnemy = not record.servicesOffered.Spells
    if record.isAutocalc then
        local race, class = getRace(record.race), getClass(record.class)
        if race and class then
            local stats = autoStats(race, class, record.isMale, types.Actor.stats.level(actor).current)
            known.give = isEnemy and enemySpells(actor.recordId, race, class, stats) or sellerSpells(race, stats)
            if isEnemy then
                known.allowed = {}
                for _, id in ipairs(known.give) do known.allowed[id] = true end
                for id in pairs(race.powers) do known.allowed[id] = true end
            end
        end
    elseif isEnemy then
        known.forbidden = forbiddenSpells(actor)
    end
    if not isEnemy then
        for _, id in ipairs(FOR_SALE[actor.recordId] or {}) do known.give[#known.give + 1] = id end
    end
    if getsBanditsCure(actor, record) then known.give[#known.give + 1] = BANDITS_CURE end
    return known
end

local cache = {} -- NPC record ID -> what decide returned

local function onCreatureActive(creature)
    local spells = types.Actor.spells(creature)
    for id, other in pairs(ENEMY_VERSION) do
        if spells[id] and records[other] then
            spells:remove(id)
            if not spells[other] then spells:add(other) end
        end
    end
end

local function onActorActive(actor)
    if actor.type == types.Creature then return onCreatureActive(actor) end
    if actor.type ~= types.NPC then return end
    local known = cache[actor.recordId]
    if not known then
        known = decide(actor, types.NPC.record(actor))
        cache[actor.recordId] = known
    end
    local spells = types.Actor.spells(actor)
    -- Every ID is checked: the engine may have given some itself (spells ESC leaves vanilla).
    for _, id in ipairs(known.give) do
        if not spells[id] then spells:add(id) end
    end
    -- What the engine picked, hand-written spell lists, and people met with an older ESC.
    local allowed, forbidden = known.allowed, known.forbidden
    if not allowed and not forbidden then return end
    local remove = {}
    for _, spell in ipairs(spells) do
        local id = spell.id
        if allowed and OLD_SPELLS[id] and not allowed[id] or forbidden and forbidden[id] then
            remove[#remove + 1] = id
        end
    end
    for _, id in ipairs(remove) do
        spells:remove(id)
        local other = forbidden and INSTEAD[id]
        if other and records[other] and not forbidden[other] and not spells[other] then spells:add(other) end
    end
end

return {
    engineHandlers = {
        onActorActive = onActorActive,
    },
}
