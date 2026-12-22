-- Adds the two parts of ESC's fire and frost that Devilish's own hits leave out:
-- 1. the burn or chill after the hit, once per cast and victim;
-- 2. the area. Devilish asks the engine for it with a function that OpenMW 0.51 doesn't have.

local core = require('openmw.core')
local types = require('openmw.types')
local world = require('openmw.world')
local I = require('openmw.interfaces')
local Actor = types.Actor

local records = core.magic.spells.records
-- load.lua makes these only when both mods are there.
if not records['esc_devilish_fireball'] and not records['esc_devilish_frostball'] then return {} end

local fireTiers = require('scripts.detaildevil.fire.tiers')
local iceTiers = require('scripts.detaildevil.ice_lance.tiers')
local UNITS_PER_FOOT = 64 / 3

local function add(target, caster, id)
    Actor.activeSpells(target):add({ id = id, effects = { 0 }, caster = caster, stackable = true })
end

local function landed(data, burst)
    local target, caster, position = data.target, data.caster, data.position
    local lingerId = data.spellId and 'esc_devilish_' .. data.spellId
    -- "mix" is a homemade or quick-cast spell: Devilish applies all its effects itself.
    if data.mix or not lingerId or not records[lingerId] or not caster or not caster:isValid() or not caster.cell then return end

    if data.first and target and target:isValid() and target ~= caster
        and Actor.objectIsInstance(target) and not Actor.isDead(target) then
        add(target, caster, lingerId)
    end

    local record = burst and records[burst]
    if not record or not position or record.effects[1].area == 0 then return end
    local hitToo = not (I.SpellCasting and I.SpellCasting.explodeSpell) -- newer versions do the hit themselves
    local reach = record.effects[1].area * UNITS_PER_FOOT
    for _, actor in ipairs(world.activeActors) do
        if actor ~= caster and actor ~= target and actor.enabled and actor.cell and actor.cell:isInSameSpace(caster)
            and (actor.position - position):length() <= reach and not Actor.isDead(actor) then
            if hitToo then
                add(actor, caster, burst)
                if not types.Player.objectIsInstance(actor) then actor:sendEvent('DETD_Splinter_Attack', { caster = caster }) end
            end
            -- Three splinters fly per cast; only the first one brings the chill.
            if (data.shard or 1) == 1 then add(actor, caster, lingerId) end
        end
    end
end

return {
    eventHandlers = {
        DETD_Fire_Impact = function(data)
            local tier = fireTiers[data.spellId]
            landed(data, tier and not tier.stream and 'detd_fire_' .. tier.key .. '_burst')
        end,
        DETD_Ice_Impact = function(data)
            local tier = iceTiers.splinters[data.spellId]
            landed(data, tier and data.shard and string.format('detd_splinter_%d%s', data.shard, tier.suffix))
        end,
        DETD_Ice_Chill = function(data) landed(data) end,
    },
}
