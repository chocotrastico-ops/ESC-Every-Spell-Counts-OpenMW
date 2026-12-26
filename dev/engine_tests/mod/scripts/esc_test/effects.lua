-- Casts the spells that depend most on the engine's rules on people and checks what happens.
-- Resistances are on, as in play. Creatures can't be tested: they have no models here.
local world = require('openmw.world')
local core = require('openmw.core')
local types = require('openmw.types')
local util = require('openmw.util')
local Actor = types.Actor

-- People who charge the player when told to fight. The first six are easier to scare.
local FIGHTERS = {
    'hamvir', 'bilen velothril', 'balynu teran', 'hathei', 'arven nalyn', 'avon ravel',
    'brevasu heran', 'norus marvel', 'mazorn gro-gar', 'arbene gernis', 'jolding', 'iingail',
}
-- Ordinary people who don't attack anyone.
local CALM = {
    'drores arvel', 'miner_03', 'malven romori', 'bradil elarven', 'geel_lah', 'ushamph gro-shamub',
    'naspis apinia', 'mevil molor', 'arvama rathri', 'agrippina herennia', 'urene arvel', 'telis salvani',
}

-- Enemies who know Blind and, by calculation, cast it first or second.
local BLINDERS = { 'arvela falas', 'felsa hleran', 'orval llaren', 'ranor dralas', 'bronosa nedalor', 'galar baren' }

local packages = {}

local function check(ok, name, detail)
    print(string.format('[ESC test] %s %s: %s', ok and 'PASS' or 'FAIL', name, detail))
end

local function wait(seconds)
    local stop = core.getSimulationTime() + seconds
    while core.getSimulationTime() < stop do coroutine.yield() end
end

local function spawn(id, x, y)
    local player = world.players[1]
    local npc = world.createObject(id, 1)
    npc:teleport(player.cell, player.position + util.vector3(x, y, 30))
    return npc
end

local function spawnRing(ids, distance)
    local group = {}
    for i, id in ipairs(ids) do
        local angle = i * 2 * math.pi / #ids
        group[i] = spawn(id, math.cos(angle) * distance, math.sin(angle) * distance)
    end
    return group
end

local function cast(target, id, caster)
    local effects = {}
    for i = 1, #core.magic.spells.records[id].effects do effects[i] = i - 1 end
    Actor.activeSpells(target):add({ id = id, effects = effects, caster = caster })
end

local function distance(npc) return (npc.position - world.players[1].position):length() end

local function distances(group)
    local result = {}
    for i, npc in ipairs(group) do result[i] = distance(npc) end
    return result
end

local function remove(group)
    for _, npc in ipairs(group) do npc:remove() end
    wait(0.3)
end

local function testFear(player)
    local group = spawnRing(FIGHTERS, 350)
    wait(1)
    for _, npc in ipairs(group) do npc:sendEvent('EscTestFight', { target = player }) end
    wait(3)
    for _, npc in ipairs(group) do cast(npc, 'demoralize humanoid', player) end
    wait(0.3)
    local before = distances(group)
    wait(9)
    local far = distances(group)
    wait(21) -- the slowest need more than 13 s to stop and walk back
    local after = distances(group)
    local ran, back = 0, 0
    for i = 1, #group do
        if far[i] > before[i] + 500 then
            ran = ran + 1
            if after[i] < far[i] - 200 then back = back + 1 end
        end
    end
    check(ran >= 3 and ran < #group, 'Demoralize Humanoid scares some fighters, not all', ran .. ' of ' .. #group .. ' ran')
    check(back == ran, 'and they come back when it ends', back .. ' of ' .. ran .. ' came back')
    remove(group)
end

local function testFrenzy(player)
    local group = spawnRing(CALM, 150)
    wait(1)
    for i, npc in ipairs(group) do npc:sendEvent('EscTestAskPackage', { key = 'before' .. i }) end
    wait(0.3)
    for _, npc in ipairs(group) do cast(npc, 'frenzying touch', player) end
    wait(3)
    for i, npc in ipairs(group) do npc:sendEvent('EscTestAskPackage', { key = 'after' .. i }) end
    wait(0.5)
    local before, after = 0, 0
    for i = 1, #group do
        if packages['before' .. i] == 'Combat' then before = before + 1 end
        if packages['after' .. i] == 'Combat' then after = after + 1 end
    end
    check(before == 0 and after >= #group / 2, 'Frenzying Touch makes calm people attack',
        after .. ' of ' .. #group .. ' attacked (' .. before .. ' before the spell)')
    remove(group)
end

local function testBurden(player)
    local guard = spawn('imperial guard', 3000, 0)
    wait(1)
    guard:sendEvent('EscTestFight', { target = player })
    cast(guard, 'crushing burden', player)
    wait(1)
    local start = distance(guard)
    wait(12)
    local held = distance(guard)
    wait(8)
    local free = distance(guard)
    check(math.abs(held - start) < 20 and free < held - 100, 'Crushing Burden holds a guard, then lets go',
        string.format('distance %.0f, %.0f while held, %.0f after', start, held, free))
    remove({ guard })
end

-- In a fight, enemies who know Blind must cast it once on a player with a weapon in hand, then do something else.
-- Without the game's own models a bolt hits nothing, so the test applies Blind when an enemy pays for it.
local function testBlind(player)
    player:sendEvent('EscTestDraw')
    local blinders, blinded, again = 0, 0, 0
    for _, id in ipairs(BLINDERS) do
        local npc = spawn(id, 600, 0)
        wait(0.5)
        npc:sendEvent('EscTestFight', { target = player })
        local magicka, casts = Actor.stats.dynamic.magicka(npc), 0
        local before, stop = magicka.current, core.getSimulationTime() + 15
        while core.getSimulationTime() < stop do
            coroutine.yield()
            local spell = Actor.getSelectedSpell(npc)
            if magicka.current < before - 0.5 and spell and spell.id == 'blindself' then
                casts = casts + 1
                cast(player, spell.id, npc)
            end
            before = magicka.current
        end
        if casts > 0 then blinders = blinders + 1 end
        if Actor.activeEffects(player):getEffect('blind').magnitude >= 40 then blinded = blinded + 1 end
        if casts > 1 then again = again + 1 end
        remove({ npc })
    end
    -- Like most harmful magic, it can be resisted in part, so not every cast blinds by the full 40.
    check(blinders == #BLINDERS and again == 0 and blinded >= #BLINDERS / 3, 'Enemies cast Blind on the player, once',
        string.format('%d of %d did within 15 s, %d hit with full strength, %d repeated it too soon', blinders, #BLINDERS, blinded, again))
end

local function testLoans()
    local health = spawn('fargoth', 300, 0)
    local magicka = spawn('fargoth', -300, 0)
    wait(0.5)
    health:sendEvent('EscTestSetHealth', { current = 30 })
    wait(0.2)
    local magickaBefore = Actor.stats.dynamic.magicka(magicka).current
    cast(health, 'vitality', health)
    cast(magicka, 'powerwell', magicka)
    wait(0.3)
    local lent = Actor.stats.dynamic.health(health).current
    local magickaLent = Actor.stats.dynamic.magicka(magicka).current
    world.setSimulationTimeScale(60)
    wait(310)
    world.setSimulationTimeScale(3)
    local final = Actor.stats.dynamic.health(health).current
    local magickaFinal = Actor.stats.dynamic.magicka(magicka).current
    check(lent > 50 and final > 0 and not Actor.isDead(health), 'Vitality does not kill at 30 health',
        string.format('30, then %.0f, then %.0f', lent, final))
    check(magickaLent > magickaBefore + 45 and magickaFinal < magickaLent - 45, 'Powerwell lends magicka and takes it back',
        string.format('%.0f, then %.0f, then %.0f', magickaBefore, magickaLent, magickaFinal))
end

local run = coroutine.create(function()
    wait(0.5)
    local player = world.players[1]
    player:sendEvent('EscTestSetHealth', { base = 1e6, current = 1e6 })
    world.setSimulationTimeScale(3)
    testFear(player)
    testFrenzy(player)
    testBurden(player)
    testBlind(player)
    testLoans()
    print('[ESC test] DONE')
    core.quit()
end)

return {
    engineHandlers = {
        onUpdate = function()
            for tag in pairs(world.getPausedTags()) do world.unpause(tag) end
            if coroutine.status(run) == 'dead' then return end
            local ok, err = coroutine.resume(run)
            if not ok then
                print('[ESC test] FAIL script: ' .. tostring(err))
                print('[ESC test] DONE')
                core.quit()
            end
        end,
    },
    eventHandlers = {
        EscTestPackage = function(data) packages[data.key] = data.package end,
    },
}
