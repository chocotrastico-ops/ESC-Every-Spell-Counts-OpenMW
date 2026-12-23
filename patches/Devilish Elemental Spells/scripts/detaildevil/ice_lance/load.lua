-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the lines marked ESC.
local Opt=require('scripts.detaildevil.shock_settings.startup')
local function scaled(n) return math.floor(n*Opt.get('iceDamage')*.01+.5) end
local content=require('openmw.content')
local records=content.spells.records
local fx=content.magicEffects.records
local channels=require('scripts.detaildevil.lightning_bolt.spells')
local silent='detd_frost_silent'
if content.sounds then
    content.sounds.records[silent]={fileName='sound/detaildevil/frost_silent.wav',volume=0,minRange=0,maxRange=1}
end
if not Opt.enabled('ice') then return {} end
if content.statics then
    content.statics.records.detd_ice_raft={model='meshes/detaildevil/detd_ice_raft.nif'}
end
local Damage=require('scripts.detaildevil.spell_damage')
local function marker(template,name,description)
    return {icon=fx.frostdamage.icon,template=fx[template],name=name,description=description,
        castSound=silent,hitSound=silent,areaSound=silent,boltSound=silent}
end
local function ranged(key,old,name,cost,mark,aim,description,d,perSecond)
    if not fx[mark] then
        fx[mark]=marker(channels.mark,d and "Casting" or name,description)
        local after=Damage.after('frostdamage',d and d.lo or scaled(perSecond),d and d.hi or scaled(perSecond),d and d.duration or 4) -- ESC
        fx[aim]=marker(channels.aim,(d and Damage.label("Frost Damage (volley)",d) or ("Frost Damage "..scaled(perSecond).." pts"))..after,description) -- ESC
    end
    if not Opt.enabled('npcCast') then return end
    records[key]={template=old,name=name,cost=cost,isAutocalc=false,alwaysSucceedFlag=true,
        effects={{id=aim,range=content.RANGE.Target,area=0,duration=d and d.duration or 4,magnitudeMin=1,magnitudeMax=1}}}
end
local tiers=require('scripts.detaildevil.ice_lance.tiers')
for _,id in ipairs({'frostbite','freezing touch','thunder fist'}) do
    local old=records[id]
    local e=old and old.effects and old.effects[1]
    if (id~='thunder fist' or Opt.get('iceDamage')~=100) and e and #old.effects==1 and e.id=='frostdamage' and e.range==content.RANGE.Touch then
        records[id]={template=old,name=id=='thunder fist' and old.name or 'Frostbite',cost=old.cost,isAutocalc=false,
            effects={{id='frostdamage',range=e.range,area=e.area,duration=e.duration,magnitudeMin=scaled(e.magnitudeMin),magnitudeMax=scaled(e.magnitudeMax)}}}
    end
end
local function splinters(id,tier)
    local name,suffix=tier.name,tier.suffix
    local old=records[id]
    local e=old and old.effects and old.effects[1]
    if not e or #old.effects~=1 or e.id~='frostdamage' or e.range~=content.RANGE.Target then return end
    local d=Damage.read(e,Opt.get('iceDamage'))
    ranged(id,old,name,old.cost,'detd_splinter_mark'..suffix,'detd_splinter_aim'..suffix,
        Damage.label('Total frost damage across three splinters:',d),d)
    if records['detd_splinter_1'..suffix] then return end
    local function payload(key,range,area,i)
        local lo=Damage.part(d.lo,i,3)
        local chill=range==content.RANGE.Touch and Damage.linger('frostdamage',range,d.lo,d.hi,d.duration) or nil -- ESC
        records[key]={name=name,type=content.spells.TYPE.Spell,cost=0,isAutocalc=false,starterSpellFlag=false,
            effects={{id='frostdamage',range=range,area=area,duration=d.duration,magnitudeMin=lo,magnitudeMax=lo+Damage.part(d.hi-d.lo,i,3)},chill}} -- ESC
    end
    for i=1,3 do
        payload('detd_splinter_'..i..suffix,content.RANGE.Target,d.area,i)
        payload('detd_shard_hit_'..i..suffix,content.RANGE.Touch,0,i)
    end
end
for id,tier in pairs(tiers.splinters) do splinters(id,tier) end
local function wind(key,name,cost,damage,suffix)
    local storm=records[key]
    local f=storm and storm.effects[1]
    if not f or #storm.effects~=1 or f.id~='frostdamage' or f.range~=content.RANGE.Target then return end
    local mark='detd_gust_mark'..suffix
    local aim='detd_gust_aim'..suffix
    ranged(key,storm,name,cost,mark,aim,
        'Spray frost up to 1067 units for four seconds. Deals '..scaled(damage)..' frost damage per second.',nil,damage)
    if records['detd_gust_damage'..suffix] then return end
    records['detd_gust_damage'..suffix]={name=name,type=content.spells.TYPE.Spell,cost=0,isAutocalc=false,starterSpellFlag=false,
        effects={{id='frostdamage',range=content.RANGE.Touch,area=0,duration=1,magnitudeMin=scaled(damage),magnitudeMax=scaled(damage)},
            Damage.linger('frostdamage',content.RANGE.Touch,scaled(damage),scaled(damage),4)}} -- ESC
end
for id,tier in pairs(tiers.wind) do wind(id,tier.name,tier.cost,tier.damage,tier.suffix) end
return {}
