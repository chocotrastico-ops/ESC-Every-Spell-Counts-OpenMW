-- Spawns NPCs in groups and prints the spells each one knows, four of its skills and what it sells.
-- Without ESC only the auto-stat NPCs, with it all of them, because ESC's rules are for the others too.
-- PART and PARTS split the list, so several copies of the game can share the work.
local world = require('openmw.world')
local core = require('openmw.core')
local types = require('openmw.types')
local util = require('openmw.util')

local part = require('scripts.esc_test.part')

local GROUP = 60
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

local frame, nextId, wait = 0, 1, 0
local live = {}

local function spawnGroup()
    local player = world.players[1]
    for i = nextId, math.min(nextId + GROUP - 1, #ids) do
        local ok, npc = pcall(world.createObject, ids[i], 1)
        if ok then
            -- Like a person from an older save, who still has a curse and an extra spell: ESC must take them away.
            if withEsc and types.NPC.record(npc).isAutocalc then
                types.Actor.spells(npc):add('blood curse: fatigue')
                types.Actor.spells(npc):add('touchdrain conjuration')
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
    local spells = {}
    for _, spell in ipairs(types.Actor.spells(npc)) do
        if spell.type == core.magic.SPELL_TYPE.Spell then spells[#spells + 1] = spell.id end
    end
    table.sort(spells)
    local offers, skills = types.NPC.record(npc).servicesOffered, types.NPC.stats.skills
    print('[ESC test] NPC ' .. table.concat({
        npc.recordId, table.concat(spells, ','),
        skills.restoration(npc).base, skills.destruction(npc).base, skills.alteration(npc).base, skills.illusion(npc).base,
        offers.Spells and 'spells' or offers.Barter and 'goods' or '',
    }, '|'))
end

return {
    engineHandlers = {
        onUpdate = function()
            frame = frame + 1
            if frame < 5 then return end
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
                report(npc)
                npc:remove()
            end
            live = {}
        end,
    },
}
