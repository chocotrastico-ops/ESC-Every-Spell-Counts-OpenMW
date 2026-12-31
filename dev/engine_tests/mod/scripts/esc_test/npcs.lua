-- Spawns NPCs in groups and prints the spells each one knows, its magic skills, its magicka and what it sells.
-- Without ESC only the auto-stat NPCs, with it all of them, because ESC's rules are for the others too.
-- With ESC it also prints what enemy_spells.lua and merchant_spells.lua say, as the game reads them.
-- PART and PARTS split the list, so several copies of the game can share the work.
local world = require('openmw.world')
local core = require('openmw.core')
local types = require('openmw.types')
local util = require('openmw.util')

local part = require('scripts.esc_test.part')

local GROUP = 60
local SCHOOLS = { 'destruction', 'alteration', 'illusion', 'conjuration', 'mysticism', 'restoration' }
-- What a person from an older save may still know: a curse, spells that the game or an older ESC picked, ESC's old Regenerate,
-- and an Absorb Health that is only for sale now.
local OLD = { 'blood curse: fatigue', 'touchdrain conjuration', 'frost_shield', 'viperbolt', 'rapid regenerate', 'esc_blood_tithe' }
-- Creatures. The test gives them all the spells of enemyVersion. A Hunger knows Paralysis in the game itself, and the
-- last three know such a spell in Tamriel Rebuilt.
local CREATURES = { 'rat', 'hunger', 't_dae_cre_devourer_01', 'tr_worm_king_lich', 'tr_m4_bal_vasrutha' }
local ids = {}
local withEsc = core.magic.spells.records.esc_bandits_cure ~= nil
do
    local n = 0
    for _, record in ipairs(types.NPC.records) do
        if (record.isAutocalc or withEsc) and record.id ~= 'player' then
            n = n + 1
            if n % part.parts == part.part then ids[#ids + 1] = record.id end
        end
    end
end

local function printTables()
    local enemy, records = require('scripts.ESC.enemy_spells'), core.magic.spells.records
    print('[ESC test] TABLE ' .. enemy.costLimit .. '|' .. table.concat(enemy.beforePoison, ';'))
    for _, job in ipairs(enemy.jobs) do
        for _, row in ipairs(job.rows) do
            local spells = {}
            for i = 2, #row do
                local spell = records[row[i]]
                spells[#spells + 1] = row[i] .. '=' .. (spell and spell.cost or 'none')
            end
            print('[ESC test] ROW ' .. table.concat({
                job.job, job.school, job.minor and 'minor' or '', row[1], table.concat(spells, ';'),
            }, '|'))
        end
    end
    local rules = enemy.handWritten
    for _, id in ipairs(rules.never) do print('[ESC test] NEVER ' .. id) end
    for id, other in pairs(rules.instead) do print('[ESC test] NEVER ' .. id .. '|' .. other) end
    for id, other in pairs(enemy.enemyVersion) do print('[ESC test] NEVER ' .. id .. '|' .. other) end
    for id, school in pairs(rules.expertsOnly) do print('[ESC test] EXPERT ' .. id .. '|' .. school .. '|' .. rules.expertSkill) end
    for _, group in ipairs(require('scripts.ESC.merchant_spells')) do
        for _, merchant in ipairs(group.merchants) do
            print('[ESC test] SELLS ' .. merchant .. '|' .. table.concat(group.spells, ';'))
        end
    end
end

local frame, nextId, wait = 0, 1, 0
local live, creatures = {}, {}

-- Creatures only exist in the first copy of the game, during the first frames.
local function spawnCreatures()
    local player = world.players[1]
    for i, id in ipairs(CREATURES) do
        if types.Creature.records[id] then
            -- a copy with the model of a person: something without a model never becomes active
            local copy = world.createRecord(types.Creature.createRecordDraft({
                template = types.Creature.records[id], model = 'meshes/BasicPlayer.dae',
            }))
            local creature = world.createObject(copy.id, 1)
            for other in pairs(require('scripts.ESC.enemy_spells').enemyVersion) do types.Actor.spells(creature):add(other) end
            creature:teleport(player.cell, player.position + util.vector3(300 * i, 300, 200))
            creatures[creature] = id
        end
    end
end

local function checkCreatures()
    for creature, name in pairs(creatures) do
        local spells = types.Actor.spells(creature)
        for id, other in pairs(require('scripts.ESC.enemy_spells').enemyVersion) do
            if spells[id] or not spells[other] then
                print('[ESC test] FAIL ' .. name .. ': knows ' .. id .. ' or lacks ' .. other)
            end
        end
        print('[ESC test] SWAPPED ' .. name)
        creature:remove()
    end
end

local function spawnGroup()
    local player = world.players[1]
    for i = nextId, math.min(nextId + GROUP - 1, #ids) do
        local ok, npc = pcall(world.createObject, ids[i], 1)
        if ok then
            -- Like a person from an older save: ESC must take these away.
            if withEsc and types.NPC.record(npc).isAutocalc then
                for _, id in ipairs(OLD) do types.Actor.spells(npc):add(id) end
            end
            local angle, distance = (i - nextId) * 0.6, 400 + i - nextId
            npc:teleport(player.cell, player.position
                + util.vector3(math.cos(angle) * distance, math.sin(angle) * distance, 200))
            live[#live + 1] = npc
        else
            print('[ESC test] FAIL ' .. ids[i] .. ': ' .. tostring(npc))
        end
    end
    nextId = nextId + GROUP
end

local function report(npc)
    local spells, isVampire = {}, false
    for _, spell in ipairs(types.Actor.spells(npc)) do
        isVampire = isVampire or spell.id:find('vamp', 1, true) ~= nil
        if spell.type == core.magic.SPELL_TYPE.Spell then spells[#spells + 1] = spell.id end
    end
    table.sort(spells)
    local record = types.NPC.record(npc)
    local class, ranks = types.NPC.classes.record(record.class), {}
    for _, skill in ipairs(class.minorSkills) do ranks[skill] = 'minor' end
    for _, skill in ipairs(class.majorSkills) do ranks[skill] = 'major' end
    local schools = {}
    for i, school in ipairs(SCHOOLS) do
        schools[i] = school .. '=' .. types.NPC.stats.skills[school](npc).base .. '=' .. (ranks[school] or '')
    end
    local powers = {}
    for i, id in ipairs(types.NPC.races.record(record.race).spells) do powers[i] = id:lower() end
    local offers, dynamic = record.servicesOffered, types.Actor.stats.dynamic
    print('[ESC test] NPC ' .. table.concat({
        npc.recordId, table.concat(spells, ','), table.concat(schools, ','),
        dynamic.magicka(npc).base + dynamic.magicka(npc).modifier,
        table.concat(powers, ','), record.isAutocalc and 'auto' or 'by hand',
        offers.Spells and 'spells' or offers.Barter and 'goods' or '', (isVampire or not npc.enabled) and 'unsure' or '',
    }, '|'))
end

return {
    engineHandlers = {
        onUpdate = function()
            frame = frame + 1
            if frame < 5 then return end
            if frame == 5 and withEsc then
                printTables()
                if part.part == 0 then spawnCreatures() end
            end
            if frame == 12 then checkCreatures() end
            if #live == 0 then
                if nextId > #ids then
                    print('[ESC test] DONE ' .. #ids)
                    core.quit()
                    return
                end
                spawnGroup()
                wait = 3 -- frames, so that every script on the NPC has run
                return
            end
            wait = wait - 1
            if wait > 0 then return end
            for _, npc in ipairs(live) do
                local ok, problem = pcall(report, npc)
                if not ok then print('[ESC test] FAIL ' .. npc.recordId .. ': ' .. tostring(problem)) end
                npc:remove()
            end
            live = {}
        end,
    },
}
