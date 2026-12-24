-- Applies every spell with a hand-set cost (auto-calc off) to an NPC, once.
-- That is every ESC spell, plus the vanilla ones that never had auto-calc.
local world = require('openmw.world')
local core = require('openmw.core')
local types = require('openmw.types')
local util = require('openmw.util')

local frame, target, applied, failed, nextSpell = 0, nil, 0, 0, 1
local spells = {}
for _, spell in ipairs(core.magic.spells.records) do
    if spell.type == core.magic.SPELL_TYPE.Spell and not spell.isAutocalc then
        spells[#spells + 1] = spell
        print('[ESC test] NAME ' .. spell.id .. '|' .. spell.name)
        local numbers = { spell.cost }
        for i, e in ipairs(spell.effects) do
            numbers[i + 1] = string.format('%s,%d,%d,%d,%d', e.id, e.magnitudeMin, e.magnitudeMax, e.duration, e.area)
        end
        if spell.alwaysSucceedFlag then print('[ESC test] ALWAYS ' .. spell.id .. '|') end
        print('[ESC test] NUMBERS ' .. spell.id .. '|' .. table.concat(numbers, ';'))
    end
end

return {
    engineHandlers = {
        onUpdate = function()
            frame = frame + 1
            local player = world.players[1]
            if frame == 5 then
                target = world.createObject('imperial guard', 1)
                target:teleport(player.cell, player.position + util.vector3(300, 0, 30))
            end
            if frame < 10 then return end
            for i = nextSpell, math.min(nextSpell + 19, #spells) do
                local effects = {}
                for k = 1, #spells[i].effects do effects[k] = k - 1 end
                local ok, err = pcall(function()
                    types.Actor.activeSpells(target):add({ id = spells[i].id, effects = effects, caster = player })
                end)
                if ok then
                    applied = applied + 1
                else
                    failed = failed + 1
                    print('[ESC test] FAIL ' .. spells[i].id .. ': ' .. tostring(err))
                end
            end
            nextSpell = nextSpell + 20
            if nextSpell > #spells + 100 then -- a few more frames, so that the last ones take effect
                print(string.format('[ESC test] SPELLS applied %d, failed %d', applied, failed))
                print('[ESC test] DONE ' .. #spells)
                core.quit()
            end
        end,
    },
}
