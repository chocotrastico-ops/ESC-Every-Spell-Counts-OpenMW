-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the lines marked ESC.
local Opt=require('scripts.detaildevil.shock_settings.startup')
if not Opt.enabled('fire') then return {} end
local function scaled(n) return math.floor(n*Opt.get('fireDamage')*.01+.5) end
local c=require('openmw.content')
local records,fx=c.spells.records,c.magicEffects.records
local channels=require('scripts.detaildevil.lightning_bolt.spells')
local function marker(base,name,text)
    local silent='detd_frost_silent'
    return {icon=fx.firedamage.icon,template=fx[base],name=name,description=text,castSound=silent,hitSound=silent,areaSound=silent,boltSound=silent}
end
local Damage=require('scripts.detaildevil.spell_damage')
local function payload(k,t,range,area,d)
    local unscaled=k=='detd_fire_floor'
    local lo=d and d.lo or unscaled and t.lo or scaled(t.lo)
    local hi=d and d.hi or unscaled and t.hi or scaled(t.hi)
    local burn=k:match('_hit$') and Damage.linger('firedamage',range,lo,hi,d and d.duration or 4) or nil -- ESC
    records[k]={type=c.spells.TYPE.Spell,name=t.name,cost=0,isAutocalc=false,starterSpellFlag=false,
        effects={{id='firedamage',range=range,area=area,duration=d and d.duration or 1,magnitudeMin=lo,magnitudeMax=hi},burn}} -- ESC
end
for id,t in pairs(require('scripts.detaildevil.fire.tiers')) do
    local old=records[id]
    local e=old and old.effects and old.effects[1]
    if e and #old.effects==1 and e.id=='firedamage' and e.range==c.RANGE.Target then
        local k='detd_fire_'..t.key
        local d=not t.stream and Damage.read(e,Opt.get('fireDamage'))
        local text=t.stream and ('Channel fire for four seconds, dealing '..t.lo..' fire damage per second.')
            or Damage.label('Fire Damage',d)
        local after=Damage.after('firedamage',d and d.lo or scaled(t.lo),d and d.hi or scaled(t.hi),d and d.duration or 4) -- ESC
        fx[k..'_mark']=marker(channels.mark,d and "Casting" or t.name,text)
        fx[k..'_aim']=marker(channels.aim,(d and text or ('Fire Damage '..scaled(t.lo)..' pts'))..after,text) -- ESC
        if Opt.enabled('npcCast') then
        records[id]={template=old,name=t.name,cost=old.cost,isAutocalc=false,alwaysSucceedFlag=true,
            effects={{id=k..'_aim',range=c.RANGE.Target,area=0,duration=d and d.duration or 4,magnitudeMin=1,magnitudeMax=1}}}
        end
        payload(k..'_hit',t,c.RANGE.Touch,0,d)
        if d then payload(k..'_burst',t,c.RANGE.Target,d.area,d) end
    end
end
payload('detd_fire_floor',{name='Burning Ground',lo=Opt.get('floorDamage'),hi=Opt.get('floorDamage')},c.RANGE.Touch,0)
return {}
