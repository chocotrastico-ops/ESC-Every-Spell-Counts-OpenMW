-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the lines marked ESC.
local Opt=require('scripts.detaildevil.shock_settings.shared')
local tiers=require('scripts.detaildevil.ice_lance.tiers')
local frostImpact=require('scripts.detaildevil.frostbite.impact')
local core=require('openmw.core')
local world=require('openmw.world')
local Actor=require('openmw.types').Actor
local I=require('openmw.interfaces')
-- Only live freezes enter this transient index. Corpse activation stays available.
local frozenActors={}
local function frozenSpeech(d)
    if d.target then frozenActors[d.target.id]=d.held or nil end
end
local function checkFrozen(obj)
    if frozenActors[obj.id] and not Actor.isDead(obj) then return false end
end
if I.Activation and I.Activation.addHandlerForType then
    local types=require('openmw.types')
    I.Activation.addHandlerForType(types.NPC,checkFrozen)
    I.Activation.addHandlerForType(types.Creature,checkFrozen)
end
local directIds={'detd_shard_hit_1','detd_shard_hit_2','detd_shard_hit_3'}
local function valid(obj)
    return obj and obj:isValid() and obj.enabled and obj.cell
end
local frost='sound/fx/magic/frst'
local function cast(data)
    local player,caster=world.players[1],data.caster
    if not valid(player) or not valid(caster) or not player.cell:isInSameSpace(caster) then return end
    if data.gust then
        local wind='sound/detaildevil/frost_gust.wav'
        if data.phase=='cancel' then
            pcall(core.sound.stopSoundFile3d,wind,caster)
        elseif data.phase=='release' and not Actor.isDead(caster) then
            pcall(Opt.sound,wind,caster,{volume=0.95,loop=false})
        end
    elseif data.phase=='charge' then
        pcall(Opt.sound,frost..'c.wav',caster,{volume=0.78})
    elseif data.phase=='cancel' then
        pcall(core.sound.stopSoundFile3d,frost..'c.wav',caster)
    elseif data.phase=='release' then
        if Actor.isDead(caster) then return end
        pcall(Opt.sound,frost..'t.wav',caster,{volume=0.9,loop=false})
    end
    player:sendEvent('DETD_Ice_Visual',data)
end
local function impact(data)
    local caster,target,pos=data.caster,data.target,data.position
    if not valid(caster) or not pos then return end
    local player=world.players[1]
    if not valid(player) or not player.cell:isInSameSpace(caster) then return end
    local direct=valid(target) and target~=caster and Actor.objectIsInstance(target)
        and caster.cell:isInSameSpace(target) and not Actor.isDead(target)
    pcall(core.sound.stopSoundFile3d,frost..'t.wav',caster)
    if not direct then
        local volume=math.min(1,450/math.max(1,(player.position-pos):length()))
        pcall(Opt.sound,frost..'a.wav',player,{volume=volume})
    end
    if data.mix then
        I.DETD_Mixed.hit(data.mix,'ice',data,data.shard)
        if direct then
            if data.first then frostImpact(player,target,true,math.random()*80,pos) end
            pcall(Opt.sound,frost..'h.wav',target,{volume=1})
        end
        return
    end
    local id=directIds[data.shard]
    if not id then return end
    local tier=tiers.splinters[data.spellId]
    if not tier then return end
    local suffix=tier.suffix
    local info={id='detd_splinter_'..string.format('%d',data.shard)..suffix,caster=caster}
    local ignore={[caster.id]=true}
    if direct then
        ignore[target.id]=true
        Actor.activeSpells(target):add{id=id..suffix,effects=data.first and {0,1} or {0},caster=caster,stackable=true, -- ESC
            ignoreReflect=false,ignoreSpellAbsorption=false,ignoreResistances=false}
        if data.first then
            if target~=player and not Actor.isDead(caster) then
                target:sendEvent('DETD_Splinter_Attack',{caster=caster})
            end
            frostImpact(player,target,true,math.random()*80,pos)
        end
        if data.credit and player==caster then caster:sendEvent('DETD_Ice_Credit',{}) end
        pcall(Opt.sound,frost..'h.wav',target,{volume=1.0})
    end
    if I.SpellCasting and I.SpellCasting.explodeSpell then
        I.SpellCasting.explodeSpell(info,{position=pos,range=core.magic.RANGE.Target,ignore=ignore})
    end
end
local function chill(data)
    local player,caster,target=world.players[1],data.caster,data.target
    if not valid(player) or not valid(caster) or not valid(target) or caster==target
       or not player.cell:isInSameSpace(caster) or not caster.cell:isInSameSpace(target)
       or not Actor.objectIsInstance(target) or Actor.isDead(target) or Actor.isDead(caster) then return end
    local tier=tiers.wind[data.spellId]
    if not tier then return end
    if data.mix then
        I.DETD_Mixed.hit(data.mix,'ice',data,data.tick)
        if data.first then frostImpact(player,target,true,data.seed,data.position) end
        return
    end
    Actor.activeSpells(target):add{id='detd_gust_damage'..tier.suffix,effects=data.first and {0,1} or {0},caster=caster,stackable=true, -- ESC
        ignoreReflect=false,ignoreSpellAbsorption=false,ignoreResistances=false}
    if data.first then frostImpact(player,target,true,data.seed,data.position) end
    if data.credit and player==caster then caster:sendEvent('DETD_Ice_Credit',{}) end
end
local supports={}
local lift=require('openmw.util').vector3(0,0,1.5)
local function syncSupports(layout)
    local player=world.players[1]
    if not player or not player.cell then layout={} end
    for id,obj in pairs(supports) do
        if not layout[id] or not obj:isValid() then
            if obj:isValid() then obj:remove() end
            supports[id]=nil
        end
    end
    for id,anchor in pairs(layout) do
        if not supports[id] then
            local obj=world.createObject('detd_ice_raft')
            obj:teleport(player.cell,anchor+lift)
            supports[id]=obj
        end
    end
end
return {interfaceName='DETD_IceDelivery',interface={cast=cast},engineHandlers={onSave=function() return supports end,onLoad=function(data) supports=data or {};frozenActors={} end},eventHandlers={DETD_IceSupports=syncSupports,DETD_FrozenSpeech=frozenSpeech,DETD_Ice_Chill=chill,DETD_Ice_Cast=cast,DETD_Ice_Impact=impact}}
