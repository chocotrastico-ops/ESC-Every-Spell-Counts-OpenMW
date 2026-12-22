-- Prints every scroll's price and effects as the game sees them (run.py compares them with
-- ESC.json), applies every scroll once, and checks what the scrolls that depend most on the
-- engine's rules do to people. Resistances are on, as in play.
local world = require('openmw.world')
local core = require('openmw.core')
local types = require('openmw.types')
local util = require('openmw.util')
local Actor = types.Actor

local FIGHTERS = {
    'hamvir', 'bilen velothril', 'balynu teran', 'hathei', 'arven nalyn', 'avon ravel',
    'brevasu heran', 'norus marvel', 'mazorn gro-gar', 'arbene gernis', 'jolding', 'iingail',
}
local CALM = {
    'drores arvel', 'miner_03', 'malven romori', 'bradil elarven', 'geel_lah', 'ushamph gro-shamub',
    'naspis apinia', 'mevil molor', 'arvama rathri', 'agrippina herennia', 'urene arvel', 'telis salvani',
}

local packages = {}

local function check(ok, name, detail)
    print(string.format('[ESC test] %s %s: %s', ok and 'PASS' or 'FAIL', name, detail))
end

local function wait(seconds)
    local stop = core.getSimulationTime() + seconds
    while core.getSimulationTime() < stop do coroutine.yield() end
end

local function spawn(id, x, y, z)
    local player = world.players[1]
    local npc = world.createObject(id, 1)
    npc:teleport(player.cell, player.position + util.vector3(x, y, z or 30))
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

local function effectsOf(id) return core.magic.enchantments.records[types.Book.record(id).enchant].effects end

local function read(target, id, caster)
    local effects = {}
    for i = 1, #effectsOf(id) do effects[i] = i - 1 end
    Actor.activeSpells(target):add({ id = id, effects = effects, caster = caster })
end

local function health(npc) return Actor.stats.dynamic.health(npc).current end

local function remove(group)
    for _, npc in ipairs(group) do npc:remove() end
    wait(0.3)
end

local function inCombat(group, key)
    for i, npc in ipairs(group) do npc:sendEvent('EscTestAskPackage', { key = key .. i }) end
    wait(0.5)
    local count = 0
    for i = 1, #group do
        if packages[key .. i] == 'Combat' then count = count + 1 end
    end
    return count
end

-- The guard reads every scroll himself: with the player as the caster, Reflect could make the
-- player invisible, and the later tests would fail.
local function testRecords()
    local target = spawn('imperial guard', 300, 0)
    wait(0.3)
    local applied, failed = 0, 0
    for _, book in ipairs(types.Book.records) do
        if book.isScroll and book.enchant then
            local words = {}
            for i, e in ipairs(effectsOf(book.id)) do
                words[i] = string.format('%s,%d,%d,%d,%d', e.id, e.magnitudeMin, e.magnitudeMax, e.duration, e.area)
            end
            print(string.format('[ESC test] SCROLL %s|%d|%s', book.id, book.value, table.concat(words, ';')))
            local ok, err = pcall(read, target, book.id, target)
            if ok then applied = applied + 1 else
                failed = failed + 1
                print('[ESC test] FAIL ' .. book.id .. ': ' .. tostring(err))
            end
            coroutine.yield()
        end
    end
    wait(1)
    check(failed == 0, 'Every scroll can be applied', applied .. ' applied, ' .. failed .. ' failed')
    remove({ target })
end

local function testHealing()
    local npc = spawn('imperial guard', 300, 0)
    wait(0.3)
    npc:sendEvent('EscTestSetHealth', { base = 200, current = 20 })
    wait(0.2)
    local before = health(npc)
    read(npc, 'sc_healing', npc)
    wait(1.2)
    local after = health(npc)
    check(math.abs(after - before - 100) < 3, 'Healing heals 100 within a second', string.format('%.0f, then %.0f', before, after))
    remove({ npc })
end

local function testGreyDeath(player)
    local weak, strong = {}, {}
    for i = 1, 8 do
        weak[i] = spawn('imperial guard', 250 * i, 200)
        strong[i] = spawn('imperial guard', 250 * i, -200)
    end
    wait(0.5)
    for i = 1, 8 do
        weak[i]:sendEvent('EscTestSetHealth', { current = 25 })
        strong[i]:sendEvent('EscTestSetHealth', { base = 100, current = 100 })
    end
    wait(0.3)
    for i = 1, 8 do read(weak[i], 'sc_greydeath', player) read(strong[i], 'sc_greydeath', player) end
    wait(1)
    local killed, wrong = 0, 0
    for i = 1, 8 do
        if Actor.isDead(weak[i]) then killed = killed + 1 end
        if Actor.isDead(strong[i]) then wrong = wrong + 1 end
    end
    check(killed >= 5 and wrong == 0, 'Grey Death finishes the weak and spares the healthy',
        killed .. ' of 8 with 25 health died, ' .. wrong .. ' of 8 with 100')
    remove(weak)
    remove(strong)
end

local function testInstigator(player)
    local group = spawnRing(CALM, 150)
    wait(1)
    local before = inCombat(group, 'calm')
    for _, npc in ipairs(group) do read(npc, 'sc_mondensinstigator', player) end
    wait(3)
    local after = inCombat(group, 'angry')
    check(before == 0 and after >= #group / 2, "Monden's Instigator makes calm people attack", after .. ' of ' .. #group)
    remove(group)
end

local function testPeaceAndFear(player)
    for _, case in ipairs({
        { 'sc_tevilspeace', "Tevil's Peace stops fights" },
        { 'sc_feldramstrepidation', "Feldram's Trepidation makes fighters run" },
    }) do
        local group = spawnRing(FIGHTERS, 350)
        wait(1)
        for _, npc in ipairs(group) do npc:sendEvent('EscTestFight', { target = player }) end
        wait(3)
        local fighting = inCombat(group, case[1] .. 'before')
        local from = {}
        for i, npc in ipairs(group) do
            from[i] = (npc.position - player.position):length()
            read(npc, case[1], player)
        end
        wait(9)
        if case[1] == 'sc_tevilspeace' then
            local still = inCombat(group, 'after')
            wait(5)
            check(still <= fighting / 2, case[2], string.format('%d fought, %d still fight after 9 s, %d after 14 s',
                fighting, still, inCombat(group, 'later')))
        else
            local ran = 0
            for i, npc in ipairs(group) do
                if (npc.position - player.position):length() > from[i] + 500 then ran = ran + 1 end
            end
            check(ran >= 4, case[2], ran .. ' of ' .. #group .. ' ran')
        end
        remove(group)
    end
end

local function testBurden(player)
    local group = spawnRing(FIGHTERS, 2500)
    wait(1)
    for _, npc in ipairs(group) do
        npc:sendEvent('EscTestFight', { target = player })
        read(npc, 'sc_fadersleadenflesh', player)
    end
    wait(1)
    local from = {}
    for i, npc in ipairs(group) do from[i] = npc.position end
    wait(8)
    local held = 0
    for i, npc in ipairs(group) do
        if (npc.position - from[i]):length() < 30 then held = held + 1 end
    end
    check(held >= #group / 2, "Fader's Leaden Flesh pins people", held .. ' of ' .. #group .. ' could not move')
    remove(group)
end

-- Two groups jump equally high; only one has the scroll's Slow Fall. Who lands in the sea doesn't count.
local function testLanding(player)
    local ids = { 'imperial guard', 'imperial guard', 'imperial guard', 'imperial guard', 'imperial guard', 'imperial guard' }
    local bare, safe = spawnRing(ids, 400), spawnRing(ids, 600)
    wait(1)
    local before, ground, top = {}, {}, 0
    for i, npc in ipairs(safe) do
        read(npc, 'sc_tinurshoptoad', npc)
        Actor.activeSpells(bare[i]):add({ id = 'sc_tinurshoptoad', effects = { 0 }, caster = bare[i] })
    end
    wait(0.3)
    for i, npc in ipairs(safe) do
        before[i], ground[i] = health(npc), npc.position.z
        npc:sendEvent('EscTestJump')
        bare[i]:sendEvent('EscTestJump')
    end
    local bareBefore = health(bare[1])
    local stop = core.getSimulationTime() + 15
    while core.getSimulationTime() < stop do
        coroutine.yield()
        for i, npc in ipairs(safe) do top = math.max(top, npc.position.z - ground[i]) end
    end
    local bareLanded, bareHurt, safeLanded, safeHurt = 0, 0, 0, 0
    for i, npc in ipairs(safe) do
        if npc.position.z > 0 then
            safeLanded = safeLanded + 1
            if health(npc) < before[i] then safeHurt = safeHurt + 1 end
        end
        if bare[i].position.z > 0 then
            bareLanded = bareLanded + 1
            if health(bare[i]) < bareBefore then bareHurt = bareHurt + 1 end
        end
    end
    check(top > 500 and safeLanded > 0 and safeHurt == 0 and bareHurt > 0, "Tinur's Hoptoad lands safely",
        string.format('jumps up to %.0f high; hurt on landing: %d of %d with the scroll, %d of %d without its Slow Fall',
            top, safeHurt, safeLanded, bareHurt, bareLanded))
    remove(bare)
    remove(safe)
end

local run = coroutine.create(function()
    wait(0.5)
    local player = world.players[1]
    player:sendEvent('EscTestSetHealth', { base = 1e6, current = 1e6 })
    testRecords()
    world.setSimulationTimeScale(2)
    testHealing()
    testGreyDeath(player)
    testInstigator(player)
    testPeaceAndFear(player)
    testBurden(player)
    testLanding(player)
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
