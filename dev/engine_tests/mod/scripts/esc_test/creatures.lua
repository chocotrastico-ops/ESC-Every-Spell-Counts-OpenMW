-- Spawns the creatures that ESC or a patch changes, several of each, and prints their magicka and spells.
-- Several, because the diseases of some of them drain a random amount.
local world = require('openmw.world')
local core = require('openmw.core')
local types = require('openmw.types')
local util = require('openmw.util')

local COPIES = 8
local ids = require('scripts.esc_test.creature_ids')
local frame, live = 0, {}

return {
    engineHandlers = {
        onUpdate = function()
            frame = frame + 1
            if frame == 5 then
                local player = world.players[1]
                for i = 1, #ids * COPIES do
                    local creature = world.createObject(ids[(i - 1) % #ids + 1], 1)
                    creature:teleport(player.cell, player.position
                        + util.vector3(math.cos(i) * (400 + i), math.sin(i) * (400 + i), 200))
                    live[i] = creature
                end
            elseif frame == 15 then -- its diseases have worked by now
                for _, creature in ipairs(live) do
                    local spells = {}
                    for _, spell in ipairs(types.Actor.spells(creature)) do
                        if spell.type == core.magic.SPELL_TYPE.Spell then
                            spells[#spells + 1] = spell.id .. '=' .. spell.cost
                        end
                    end
                    print(string.format('[ESC test] CREATURE %s|%.1f|%s', creature.recordId,
                        types.Actor.stats.dynamic.magicka(creature).current, table.concat(spells, ',')))
                end
                print('[ESC test] DONE ' .. #ids)
                core.quit()
            end
        end,
    },
}
