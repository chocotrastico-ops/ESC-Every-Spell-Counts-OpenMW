-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the line marked ESC: only the first effect of an element decides if it's a stream, not the burn after it.
local Opt=require('scripts.detaildevil.shock_settings.shared')
local core=require('openmw.core')
local tiers=require('scripts.detaildevil.shock_settings.tiers')
local fire=require('scripts.detaildevil.fire.tiers')
local ice=require('scripts.detaildevil.ice_lance.tiers')
local bolt=require('scripts.detaildevil.lightning_bolt.spells')
local kinds={firedamage='fire',shockdamage='shock',frostdamage='ice'}
local short={fire='fireball',shock='fireball',ice='frostball_large'}
local long={fire='fire storm',shock='lightning bolt',ice='frost storm'}
local function classify(s)
    local id=s and s.id
    if not id or not s.effects or id:match('^detd_') or id=='fire bite' or tiers.touch[id]
        or tiers.shock[id] or tiers.chain[id] or fire[id] or ice.wind[id] or ice.splinters[id]
        or bolt.byId[id] or (s.type and s.type~=core.magic.SPELL_TYPE.Spell) then return end
    if (id:sub(1,1)=='#' or id:lower():match('^generated:')) and not Opt.enabled('custom') then return end
    local R=core.magic.RANGE
    local p={parts={},extra={},self={},touch={},groups={}}
    for _,e in ipairs(s.effects) do
        local k=kinds[e.id]
        if k and not Opt.enabled(k) then return end
        local group
        if e.range==R.Target and k then
            group=p.groups[k] or {}
            p.groups[k]=group
            if #group==0 and (e.duration or 0)>=4 then p.channel=true end -- ESC
        elseif e.range==R.Target then group=p.extra
        elseif e.range==R.Touch then group=p.touch
        elseif e.range==R.Self then group=p.self end
        if group then group[#group+1]=e end
    end
    for _,k in ipairs({'fire','shock','ice'}) do
        if p.groups[k] then p.parts[#p.parts+1]=k end
    end
    if #p.parts==0 or (#p.parts>1 and not Opt.enabled("mixed")) then return end
    p.channel=#p.parts==1 and p.channel or false
    p.visual=p.channel and long or short
    p.pose=p.visual[p.parts[1]]
    return p
end
return classify
