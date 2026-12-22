-- Gives the spells of Devilish Elemental Spells (3.6.8) ESC's names, costs and damage.
--
-- Devilish only turns a spell into its own version if the spell has a single effect. ESC's fire and
-- frost have two (the hit, and the burn or chill after it), so Devilish skips them; the shock spells it
-- does turn get its own names, costs and damage. This script runs after Devilish. It shows Devilish the
-- hit alone, lets Devilish's own code do the turning, and then writes ESC's values into the result.
-- linger.lua adds the burn or chill when the spell lands.

local content = require('openmw.content')
local spells, effects = content.spells.records, content.magicEffects.records
local RANGE, TYPE = content.RANGE, content.spells.TYPE

if not effects['detd_lightning_bolt_aim'] then
    print('[ESC] The patch for Devilish Elemental Spells must load after Devilish Elemental Spells. It does nothing now.')
    return {}
end
if not (spells['fireball'] and spells['fireball'].name:sub(1, 2) == '[D') then
    print("[ESC] The patch for Devilish Elemental Spells needs 'ESC - Every Spell Counts.ESP'. It does nothing now.")
    return {}
end

local DATA = require('scripts.ESC_Devilish.spells')
local settings = require('scripts.detaildevil.shock_settings.startup')
local fireTiers = require('scripts.detaildevil.fire.tiers')
local iceTiers = require('scripts.detaildevil.ice_lance.tiers')
local channels = require('scripts.detaildevil.lightning_bolt.spells').byId

local DAMAGE = { fire = 'firedamage', ice = 'frostdamage', shock = 'shockdamage' }
local LABEL = { fire = 'Fire Damage ', ice = 'Frost Damage ', shock = 'Shock Damage ' }
local SECONDS = 4 -- how long Devilish's streams last; they hit once per second

-- Devilish's damage sliders keep working.
local function scaled(kind, n) return math.floor(n * settings.get(kind .. 'Damage') / 100 + 0.5) end

local function range(low, high) return low == high and tostring(low) or low .. '-' .. high end

local function payload(id, name, kind, duration, low, high)
    spells[id] = {
        name = name, type = TYPE.Spell, cost = 0, isAutocalc = false, starterSpellFlag = false,
        effects = { {
            id = DAMAGE[kind], range = RANGE.Touch, area = 0, duration = duration, magnitudeMin = low, magnitudeMax = high,
        } },
    }
end

-- 1. Show Devilish the hit alone, and let it turn the fire and frost spells.
for id, new in pairs(DATA) do
    if new.linger and settings.enabled(new.kind) then
        local hit = new.hit
        spells[id] = {
            template = spells[id],
            effects = { {
                id = DAMAGE[new.kind], range = RANGE.Target, area = hit.area, duration = hit.duration,
                magnitudeMin = hit.low, magnitudeMax = hit.high,
            } },
        }
    end
end
-- This one is already done, and a second time would apply the frost slider twice.
local fist = spells['thunder fist']
local low, high = fist and fist.effects[1].magnitudeMin, fist and fist.effects[1].magnitudeMax
require('scripts.detaildevil.fire.load')
require('scripts.detaildevil.ice_lance.load')
if fist and spells['thunder fist'].effects[1].magnitudeMax ~= high then
    local e = spells['thunder fist'].effects[1]
    spells['thunder fist'] = {
        template = spells['thunder fist'],
        effects = { { id = e.id, range = e.range, area = e.area, duration = e.duration, magnitudeMin = low, magnitudeMax = high } },
    }
end

-- 2. ESC's names, costs and damage.
for id, new in pairs(DATA) do
    if settings.enabled(new.kind) then
        spells[id].name = new.name
        spells[id].cost = new.cost

        local tail = ''
        if new.linger then
            local l = new.linger
            local least, most = scaled(new.kind, l.low), scaled(new.kind, l.high)
            payload('esc_devilish_' .. id, new.name, new.kind, l.duration, least, most)
            tail = ' (then ' .. range(least, most) .. ' for ' .. l.duration .. ' s)'
        end

        -- Where Devilish keeps the damage of this spell, and the effect that the player reads in the menus.
        local fire, wind, splinter, channel = fireTiers[id], iceTiers.wind[id], iceTiers.splinters[id], channels[id]
        local stream, aim
        if fire then
            stream, aim = fire.stream and 'detd_fire_' .. fire.key .. '_hit', 'detd_fire_' .. fire.key .. '_aim'
        elseif wind then
            stream, aim = 'detd_gust_damage' .. wind.suffix, 'detd_gust_aim' .. wind.suffix
        elseif splinter then
            aim = 'detd_splinter_aim' .. splinter.suffix
        elseif channel then
            stream, aim = channel.channelDamage, channel.aim
        end

        if stream then
            -- The same total as ESC's spell, spread over the seconds of the stream.
            local hit = new.hit
            local least = math.max(1, scaled(new.kind, hit.low * hit.duration / SECONDS))
            local most = math.max(least, scaled(new.kind, hit.high * hit.duration / SECONDS))
            payload(stream, new.name, new.kind, channel and SECONDS or 1, least, most)
            if effects[aim] then
                effects[aim].name = LABEL[new.kind] .. range(least, most) .. ' pts per second' .. tail
                effects[aim].description = 'A stream that lasts four seconds and hits once per second.'
            end
        elseif aim and effects[aim] then
            effects[aim].name = effects[aim].name .. tail
        end
    end
end

return {}
