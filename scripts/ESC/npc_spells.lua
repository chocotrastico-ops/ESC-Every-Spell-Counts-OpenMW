-- ESC - Every Spell Counts: gives auto-stat NPCs the spells vanilla would give them.
--
-- OpenMW only gives auto-stat NPCs spells that carry the auto-calc flag, and ESC
-- turns that flag off on the spells it changes so it can set its own costs. This
-- global script re-runs OpenMW 0.51.0's picking rules (mwmechanics/autocalcspell.cpp,
-- autoCalcNpcSpells) with vanilla's baked costs and record order, so each NPC gets
-- every spell ID it gets in vanilla. Those IDs carry ESC's effects.
-- The engine still hands out the spells ESC leaves vanilla (auto-calc on), so some
-- NPCs know a few more spells than in vanilla (docs/DECISIONS.md, decision 8).
--
-- Cost: the picking runs once per NPC record per session (cached), then each
-- activation is one table lookup and one check per picked spell. No saved data:
-- added spells are stored in the save by the engine itself.

local core = require('openmw.core')
local types = require('openmw.types')

local DATA = require('scripts.ESC.npc_spell_data')

local SCHOOLS = { 'alteration', 'conjuration', 'destruction', 'illusion', 'mysticism', 'restoration' }
local CAP_GMST = {
    alteration = 'iAutoSpellAlterationMax',
    conjuration = 'iAutoSpellConjurationMax',
    destruction = 'iAutoSpellDestructionMax',
    illusion = 'iAutoSpellIllusionMax',
    mysticism = 'iAutoSpellMysticismMax',
    restoration = 'iAutoSpellRestorationMax',
}

local DEBUG = false -- true: print each NPC type's picked spells to the console (~) and openmw.log

local gmstLoaded = false
local fNPCbaseMagickaMult, iTimesCanCast, iAttSkillMin, fAutoSpellChance
local schoolLimit = {}

local function loadGmst()
    fNPCbaseMagickaMult = core.getGMST('fNPCbaseMagickaMult')
    iTimesCanCast = core.getGMST('iAutoSpellTimesCanCast')
    iAttSkillMin = core.getGMST('iAutoSpellAttSkillMin')
    fAutoSpellChance = core.getGMST('fAutoSpellChance')
    for _, school in ipairs(SCHOOLS) do
        schoolLimit[school] = core.getGMST(CAP_GMST[school])
    end
    gmstLoaded = true
end

local ATTRIBUTES = { 'strength', 'intelligence', 'willpower', 'agility', 'speed', 'endurance', 'personality', 'luck' }

-- Rounds like the engine: halves go to the even number.
local function round(x)
    local low = math.floor(x)
    local rest = x - low
    if rest > 0.5 or (rest == 0.5 and low % 2 == 1) then return low + 1 end
    return low
end

-- Port of autoCalculateAttributes and autoCalculateSkills (mwclass/npc.cpp).
-- The stats are worked out from the NPC's record, not read from the NPC: the engine
-- picks spells before the NPC's own script runs, and the vampires' scripts then raise
-- their stats (vampire abilities, SetRestoration). Reading them gives the wrong spells.
local function autoStats(actor, record)
    local race = types.NPC.races.record(record.race)
    local class = types.NPC.classes.record(record.class)
    if not race or not class then return nil end
    local levels = types.Actor.stats.level(actor).current - 1

    local majors, minors = class.majorSkills, class.minorSkills
    local weight, skills = {}, {} -- attribute gain per level; skill values
    for _, id in ipairs(minors) do weight[id] = 0.5 end
    for _, id in ipairs(majors) do weight[id] = 1 end
    for _, id in ipairs(minors) do skills[id] = (skills[id] or 0) + 10 end
    for _, id in ipairs(majors) do skills[id] = (skills[id] or 0) + 25 end

    local gain = {}
    for _, skill in ipairs(core.stats.Skill.records) do
        local id = skill.id
        gain[skill.attribute] = (gain[skill.attribute] or 0) + (weight[id] or 0.2)
        local perLevel, bonus = weight[id] and 1 or 0.1, 5 + (race.skills[id] or 0)
        if skill.specialization == class.specialization then
            perLevel = perLevel + 0.5
            bonus = bonus + 5
        end
        skills[id] = math.min(round((skills[id] or 0) + bonus + levels * perLevel), 100)
    end

    local attrs = {}
    for _, id in ipairs(ATTRIBUTES) do
        attrs[id] = race.attributes[id][record.isMale and 'male' or 'female']
    end
    for _, id in ipairs(class.attributes) do attrs[id] = attrs[id] + 10 end
    for _, id in ipairs(ATTRIBUTES) do
        attrs[id] = math.min(round(attrs[id] + levels * (gain[id] or 0)), 100)
    end
    return attrs, skills
end

-- Port of autoCalcNpcSpells. Returns the list of picked spell IDs (may be empty).
local function pickSpells(actor, record)
    if not gmstLoaded then loadGmst() end

    local attrs, skills = autoStats(actor, record)
    if not attrs then return {} end
    local function skill(id) return skills[id] or 0 end
    local function attr(id) return attrs[id] or 0 end

    local baseMagicka = fNPCbaseMagickaMult * attr('intelligence')
    local willLuck = 0.2 * attr('willpower') + 0.1 * attr('luck')

    local racePowers = {}
    local race = types.NPC.races.record(record.race)
    if race then
        for _, id in ipairs(race.spells) do racePowers[id:lower()] = true end
    end

    local caps = {}
    for _, school in ipairs(SCHOOLS) do
        local limit = schoolLimit[school]
        caps[school] = { count = 0, limit = limit, reached = limit <= 0, minCost = math.huge, weakest = nil }
    end

    local selected = {} -- array of DATA rows, in pick order

    for i = 1, #DATA do
        local row = DATA[i]
        local cost = row.cost
        if baseMagicka >= iTimesCanCast * cost and not racePowers[row.id] then
            -- attrSkillCheck
            local ok = true
            local req = row.skills
            if req then
                for k = 1, #req do
                    if skill(req[k]) < iAttSkillMin then ok = false break end
                end
            end
            req = row.attrs
            if ok and req then
                for k = 1, #req do
                    if attr(req[k]) < iAttSkillMin then ok = false break end
                end
            end

            if ok then
                -- calcWeakestSchool
                local effects = row.effects
                local school, skillTerm
                local minChance = math.huge
                for k = 1, #effects do
                    local effect = effects[k] -- { school, cost term }
                    local s = 2 * skill(effect[1])
                    if s - effect[2] < minChance then
                        minChance = s - effect[2]
                        school = effect[1]
                        skillTerm = s
                    end
                end

                local cap = caps[school]
                if not (cap.reached and cost <= cap.minCost) then
                    -- calcAutoCastChance (the spell type is always "Spell" here)
                    local chance = row.always and 100 or (skillTerm - cost + willLuck)
                    if chance >= fAutoSpellChance then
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
        end
    end

    local ids = {}
    for k = 1, #selected do ids[k] = selected[k].id end
    return ids
end

local cache = {} -- NPC record id -> picked spell IDs

local function getPick(actor, record)
    local ids = cache[record.id]
    if not ids then
        ids = pickSpells(actor, record)
        cache[record.id] = ids
        if DEBUG then
            print(string.format('[ESC] %s (%s): %s', record.name, record.id, table.concat(ids, ', ')))
        end
    end
    return ids
end

-- CHECK MODE: runs when ESC's ESP is NOT loaded. The engine then hands out vanilla
-- spells itself, and the script only compares its own pick with what the engine gave,
-- printing MATCH or MISMATCH to the console (~) and openmw.log. Nothing is changed.
local ESP_NAME = 'esc - every spell counts.esp'
local checkMode = true
for _, file in ipairs(core.contentFiles.list) do
    if file:lower() == ESP_NAME then checkMode = false break end
end

local inData = {}
for i = 1, #DATA do inData[DATA[i].id] = true end
local checked = {}

local function check(actor, record)
    if checked[record.id] then return end
    checked[record.id] = true
    local ids = getPick(actor, record)
    local want = {}
    for k = 1, #ids do want[ids[k]] = true end
    local got, extra, missing = {}, {}, {}
    for _, spell in ipairs(types.Actor.spells(actor)) do
        local id = spell.id:lower()
        if inData[id] then
            got[id] = true
            if not want[id] then extra[#extra + 1] = id end
        end
    end
    for k = 1, #ids do
        if not got[ids[k]] then missing[#missing + 1] = ids[k] end
    end
    if #extra == 0 and #missing == 0 then
        print(string.format('[ESC check] MATCH %s (%s): %d spells', record.name, record.id, #ids))
    else
        print(string.format('[ESC check] MISMATCH %s (%s): engine-only {%s}, script-only {%s}',
            record.name, record.id, table.concat(extra, ', '), table.concat(missing, ', ')))
    end
end

local function onActorActive(actor)
    if actor.type ~= types.NPC then return end
    local record = types.NPC.record(actor)
    if not record.isAutocalc then return end

    if checkMode then return check(actor, record) end

    local ids = getPick(actor, record)
    if #ids == 0 then return end
    local spells = types.Actor.spells(actor)
    -- Every ID is checked: the engine may have given some itself (spells ESC leaves vanilla).
    for k = 1, #ids do
        if not spells[ids[k]] then spells:add(ids[k]) end
    end
end

if checkMode then
    print('[ESC] ESC ESP not loaded: CHECK MODE, comparing picks with the engine (nothing is changed)')
end

return {
    engineHandlers = {
        onActorActive = onActorActive,
    },
}
