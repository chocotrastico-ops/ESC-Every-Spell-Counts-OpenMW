-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the names.
local M = {}
M.touch={frostbite=true,['freezing touch']=true,['thunder fist']=true}
M.shock = {
    shock = {name='[DST1] Weak Shock', lo=1, hi=15, cost=3, duration=1.25, glow=0.76, fall=0},
    ['shocking touch'] = {name='[DST2] Strong Shock', lo=10, hi=24, cost=6, duration=1.65, glow=1, fall=15},
    shockbite = {name='[DST4] Great Shock', lo=55, hi=85, cost=28, duration=2.5, glow=1.28, fall=50},
}
local function chain(name,lo,hi,cost,limit,range,duration,suffix)
    return {name=name,lo=lo,hi=hi,cost=cost,limit=limit,range=range,duration=duration,
        damageId='detd_chain_damage_'..suffix}
end
local normal=chain('[DSJ3] Chain Lightning',8,26,14,3,400,1.5,'normal')
local strong=chain('[DSJ4] Strong Chain Lightning',12,32,20,4,450,1.65,'strong')
M.chain = {
    spark=chain('[DSJ2] Weak Chain Lightning',2,20,7,2,300,1.25,'weak'),
    shockball=normal, ['wild shockbloom']=chain('[DSJ~] Wild Chain Lightning',8,26,14,3,400,1.5,'normal'),
    shockball_large=strong, ['shockball large']=strong, ['smite the ungodly']=chain('[DSJ3] Smiting Chain Lightning',12,32,20,4,450,1.65,'strong'),
    ['dire shockball']=chain('[DSJ4] Great Chain Lightning',24,42,32,5,500,2,'great'),
}
function M.jumpId(id)
    return 'detd_jump_'..id:gsub(' ','__')
end
return M
