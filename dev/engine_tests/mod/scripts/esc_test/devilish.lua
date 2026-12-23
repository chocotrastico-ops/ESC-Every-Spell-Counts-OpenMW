-- For the patch in "patches/Devilish Elemental Spells": prints the spells it changes (run.py compares them with
-- ESC.json), then lands each one on a person who stands next to another. Devilish's streams and splinters
-- may miss, so a spell gets five tries.
local part = require('scripts.esc_test.part')
local world = require('openmw.world')
local core = require('openmw.core')
local types = require('openmw.types')
local util = require('openmw.util')
local Actor = types.Actor
local records = core.magic.spells.records

local JUMPS = { 'spark', 'shockball', 'wild shockbloom', 'shockball_large', 'smite the ungodly', 'dire shockball' }
local ids = {
    'fireball', 'cruel firebloom', 'fireball_large', 'fire storm', "god's fire",
    'frostball', 'frostball_large', 'frost bolt', 'frost storm', 'frostbloom', "god's frost",
    'firebloom', 'shock', 'shocking touch', 'shockbite', 'lightning bolt', 'lightning storm', 'shockbloom', "god's spark",
}
local jumps = {}
for _, id in ipairs(JUMPS) do ids[#ids + 1], jumps[id] = id, true end
local LINGER = { firedamage = 5, frostdamage = 3 }
local lingers = {} -- the spells whose burn or chill Devilish's files add
for n = 1, 11 do lingers[ids[n]] = true end

local function check(ok, text) print('[ESC test] ' .. (ok and 'PASS ' or 'FAIL ') .. text) end

local function wait(seconds)
    local stop = core.getSimulationTime() + seconds
    while core.getSimulationTime() < stop do coroutine.yield() end
end

local function show(id)
    local spell = records[id]
    print(('[ESC test] SPELL %s|%s|%d|%s'):format(id, spell.name, spell.cost, core.magic.effects.records[spell.effects[1].id].name))
end

local function spawn(id, x, y)
    local player = world.players[1]
    local npc = world.createObject(id, 1)
    npc:teleport(player.cell, player.position + util.vector3(x, y, 30), util.transform.rotateZ(x < 0 and math.pi / 2 or -math.pi / 2))
    return npc
end

-- Lands the spell once. Returns the health the target lost, how often it burned on or lingered, and whether
-- the lightning jumped to the other person.
local function land(id)
    local caster, target, other = spawn('fargoth', -200, 0), spawn('imperial guard', 200, 0), spawn('imperial guard', 200, 150)
    local health = Actor.stats.dynamic.health
    wait(1)
    for _, npc in ipairs({ target, other }) do npc:sendEvent('EscTestSetHealth', { base = 5000, current = 5000 }) end
    while health(target).current < 4999 or health(other).current < 4999 do coroutine.yield() end
    Actor.activeSpells(target):add({ id = id, effects = { 0 }, caster = caster })
    local jumped, seen, lingered = false, {}, 0
    local stop = core.getSimulationTime() + 8
    while core.getSimulationTime() < stop do
        for _, spell in pairs(Actor.activeSpells(target)) do
            for _, e in pairs(spell.effects) do
                if spell.id:sub(1, 5) == 'detd_' and e.duration == LINGER[e.id] and not seen[spell.activeSpellId] then
                    seen[spell.activeSpellId], lingered = true, lingered + 1
                end
            end
        end
        for _, spell in pairs(Actor.activeSpells(other)) do
            jumped = jumped or spell.id:sub(1, 10) == 'detd_jump_'
        end
        coroutine.yield()
    end
    local lost = 5000 - health(target).current
    for _, npc in ipairs({ caster, target, other }) do npc:remove() end
    wait(0.2)
    return lost, lingered, jumped
end

local run = coroutine.create(function()
    wait(1)
    if part.part == 0 then
        for _, id in ipairs(ids) do show(id) end
        show('fireball_bar_uni')
        show('brittlewind')
        -- ESC's burn must not make a stream of a spell whose hit is short.
        local plan = require('scripts.detaildevil.mixed.plan')
        for id, stream in pairs({ flamebolt = false, ["almalexia's wrath"] = false, firebloom = true, brittlewind = true }) do
            check(plan(records[id]).channel == stream, id .. (stream and ' is a stream' or ' is no stream'))
        end
    end
    world.players[1]:sendEvent('EscTestSetHealth', { base = 1e6, current = 1e6 })
    world.setSimulationTimeScale(3)
    for i = part.part + 1, #ids, part.parts do
        local id, tries, hurt, lingered, jumped = ids[i], 0, 0, 0, false
        repeat
            tries = tries + 1
            local lost, linger, jump = land(id)
            hurt, lingered, jumped = math.max(hurt, lost), math.max(lingered, linger), jumped or jump
        until hurt > 0 and (jumped or not jumps[id]) or tries == 5
        print(('[ESC test] HIT %s|%.1f'):format(id, hurt))
        if lingers[id] then check(lingered == 1, id .. ' burns on or lingers once: ' .. lingered) end
        if jumps[id] then check(jumped, id .. ' jumps to the next person') end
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
