-- For the patch in "patches/Devilish Elemental Spells": checks the 15 spells it changes, then lands each one
-- on a person who stands next to another, from the moment the spell reaches the target. Devilish's own
-- scripts do the rest, so its streams and splinters may miss; a spell gets five tries.
local part = require('scripts.esc_test.part')
local world = require('openmw.world')
local core = require('openmw.core')
local types = require('openmw.types')
local util = require('openmw.util')
local Actor = types.Actor
local records = core.magic.spells.records

local DATA = require('scripts.ESC_Devilish.spells')
local SECONDS = 4 -- Devilish's streams

local ids = {}
for id in pairs(DATA) do ids[#ids + 1] = id end
table.sort(ids)

local function check(ok, text) print('[ESC test] ' .. (ok and 'PASS ' or 'FAIL ') .. text) end

local function wait(seconds)
    local stop = core.getSimulationTime() + seconds
    while core.getSimulationTime() < stop do coroutine.yield() end
end

local function spawn(id, x, y)
    local player = world.players[1]
    local npc = world.createObject(id, 1)
    npc:teleport(player.cell, player.position + util.vector3(x, y, 30), util.transform.rotateZ(x < 0 and math.pi / 2 or -math.pi / 2))
    return npc
end

-- Casts the spell once. Returns what the target and the person beside them got: health lost, and whether
-- ESC's burn or chill arrived.
local function land(id)
    local caster, target, bystander = spawn('fargoth', -200, 0), spawn('imperial guard', 200, 0), spawn('imperial guard', 200, 60)
    local people = { target, bystander }
    local health = Actor.stats.dynamic.health
    wait(1)
    for _, npc in ipairs(people) do npc:sendEvent('EscTestSetHealth', { base = 5000, current = 5000 }) end
    while health(target).current < 4999 or health(bystander).current < 4999 do coroutine.yield() end
    Actor.activeSpells(target):add({ id = id, effects = { 0 }, caster = caster })
    local got = { {}, {} }
    local stop = core.getSimulationTime() + 12
    while core.getSimulationTime() < stop do
        for n, npc in ipairs(people) do
            for _, spell in pairs(Actor.activeSpells(npc)) do
                if spell.id == 'esc_devilish_' .. id then got[n].linger = true end
            end
        end
        coroutine.yield()
    end
    for n, npc in ipairs(people) do got[n].lost = 5000 - health(npc).current end
    for _, npc in ipairs({ caster, target, bystander }) do npc:remove() end
    wait(0.2)
    return got[1], got[2]
end

local run = coroutine.create(function()
    wait(1)
    world.players[1]:sendEvent('EscTestSetHealth', { base = 1e6, current = 1e6 })
    world.setSimulationTimeScale(3)
    for i = part.part + 1, #ids, part.parts do
        local id = ids[i]
        local new, record = DATA[id], records[id]
        check(record.name == new.name and record.cost == new.cost, id .. " has ESC's name and cost: " .. record.name .. ', ' .. record.cost)
        check(#record.effects == 1 and record.effects[1].id:sub(1, 5) == 'detd_', id .. ' is delivered by Devilish')

        -- The most it can do: the whole hit, rounded up per second for streams, and the burn or chill.
        local most = new.hit.high * new.hit.duration + SECONDS + (new.linger and new.linger.high * new.linger.duration or 0)
        local hurt, burnt, splash, tries, worst, last = false, not new.linger, false, 0, 0, 0
        local area = new.linger and new.hit.duration <= 2 -- balls and splinters; streams have no area
        repeat
            tries = tries + 1
            local target, other = land(id)
            hurt = hurt or target.lost > 0
            burnt = burnt or (target.linger and target.lost > 0)
            splash = splash or (other.lost > 0 and other.linger)
            worst, last = math.max(worst, target.lost, other.lost), target.lost
        until hurt and burnt and (splash or not area) or tries == 5
        check(hurt and worst <= most, string.format('%s hurts, at most as much as in ESC: %.0f of %d', id, last, most))
        if new.linger then check(burnt, id .. ' burns on or lingers') end
        if area then check(splash, id .. ' also hits the person beside the target') end
    end
    print('[ESC test] DONE')
    core.quit()
end)

return {
    engineHandlers = {
        onUpdate = function()
            for tag in pairs(world.getPausedTags()) do world.unpause(tag) end
            if coroutine.status(run) == 'dead' then return end
            if #world.players == 0 then return end
            local ok, err = coroutine.resume(run)
            if not ok then
                print('[ESC test] FAIL script: ' .. tostring(err))
                print('[ESC test] DONE')
                core.quit()
            end
        end,
    },
}
