-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the line marked ESC.
local Opt=require('scripts.detaildevil.shock_settings.shared')
local core=require('openmw.core')
local world=require('openmw.world')
local types=require('openmw.types')
local Actor=types.Actor
local I=require('openmw.interfaces')
local tiers=require('scripts.detaildevil.fire.tiers')
local stream='sound/detaildevil/fire_stream.wav'
local charge='sound/fx/magic/firec.wav'
local live={}
local lighting=require('scripts.detaildevil.fire.light_world')
local function floor(d)
    local pc=d.target==world.players[1]
    if not Opt.ground('fire') or not Opt.reacts(pc) or not Opt.enabled(pc and 'floorPC' or 'floorNPC') or Opt.get('floorDamage')==0 then return end
    local a=d.target
    if not a or not a:isValid() or not a.enabled or Actor.isDead(a) or (a.position-d.position):length()>104 then return end
    local c=d.caster
    if not c or not c:isValid() or not a.cell:isInSameSpace(c) then c=a end
    Actor.activeSpells(a):add{id='detd_fire_floor',effects={0},caster=c,stackable=false,
        ignoreReflect=true,ignoreSpellAbsorption=true,ignoreResistances=false}
    world.players[1]:sendEvent('DETD_Fire_Burn',{target=a,duration=2.1,ground=true})
end
local function valid(a)
    return a and a:isValid() and a.enabled and a.cell
end
local function sound(path,a,volume,pitch)
    pcall(Opt.sound,path,a,{volume=volume,pitch=pitch or 1,loop=false})
end
local function cast(d)
    local t,c,p=tiers[d.spellId],d.caster,world.players[1]
    if not t or not valid(c) or not valid(p) or not p.cell:isInSameSpace(c) then return end
    if not t.stream and not d.mix and not d.electric then
        local burst=core.magic.spells.records['detd_fire_'..t.key..'_burst']
        if burst then d.area=burst.effects[1].area end
    end
    if d.electric then
        if d.phase=='release' then sound('sound/detaildevil/shock_snap.wav',c,.55,1.15) end
        p:sendEvent('DETD_Fire_Visual',d)
        return
    end
    if d.phase=='cancel' then
        pcall(core.sound.stopSoundFile3d,t.stream and stream or charge,c)
        live[c.id]=nil
    elseif Actor.isDead(c) then return
    elseif d.phase=='charge' then sound(charge,c,0.8)
    elseif d.phase=='release' then
        if t.stream then
            sound(stream,c,1)
            live[c.id]={obj=c,request=d.request,stop=core.getSimulationTime()+4.1}
        else
            pcall(core.sound.stopSoundFile3d,charge,c)
            sound('sound/fx/magic/firet.wav',c,0.85)
        end
    end
    p:sendEvent('DETD_Fire_Visual',d)
end
local function impact(d)
    local c,a,p,t=d.caster,d.target,world.players[1],tiers[d.spellId]
    if not t or not valid(c) or not valid(p) or not p.cell:isInSameSpace(c) then return end
    local key='detd_fire_'..t.key
    local direct=valid(a) and a~=c and Actor.objectIsInstance(a) and c.cell:isInSameSpace(a) and not Actor.isDead(a)
    if d.mix then I.DETD_Mixed.hit(d.mix,'fire',d,d.tick)
    elseif direct then
        Actor.activeSpells(a):add{id=key..'_hit',effects=d.first and {0,1} or {0},caster=c,stackable=true, -- ESC
            ignoreReflect=false,ignoreSpellAbsorption=false,ignoreResistances=false}
        if d.first and a~=p and not Actor.isDead(c) then a:sendEvent('DETD_Splinter_Attack',{caster=c}) end
        if d.credit and c==p then c:sendEvent('DETD_Ice_Credit',{}) end
    end
    if t.stream then return end
    pcall(core.sound.stopSoundFile3d,'sound/fx/magic/firet.wav',c)
    local distance=(p.position-d.position):length()
    sound('sound/detaildevil/fire_burst.wav',direct and a or p,direct and 1 or math.min(1,580/math.max(1,distance)),1.12-t.radius*.013)
    if d.mix then return end
    local ignore={[c.id]=true}
    if direct then ignore[a.id]=true end
    if I.SpellCasting and I.SpellCasting.explodeSpell then
        I.SpellCasting.explodeSpell({id=key..'_burst',caster=c},{position=d.position,range=core.magic.RANGE.Target,ignore=ignore})
    end
end
local function update()
    lighting.tick()
    if not next(live) then return end
    local now=core.getSimulationTime()
    for id,s in pairs(live) do
        if not valid(s.obj) or Actor.isDead(s.obj) or now>=s.stop then
            if s.obj:isValid() then pcall(core.sound.stopSoundFile3d,stream,s.obj) end
            live[id]=nil
        end
    end
end
return {interfaceName='DETD_FireDelivery',interface={cast=cast},eventHandlers={DETD_FireLights=lighting.sync,DETD_Fire_Floor=floor,DETD_Fire_Cast=cast,DETD_Fire_Impact=impact},engineHandlers={onUpdate=update,onSave=lighting.save,onLoad=function(data) live={};lighting.load(data) end}}
