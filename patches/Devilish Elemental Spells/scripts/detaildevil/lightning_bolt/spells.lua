-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the names, and the damage and magicka of the spells that last four seconds.
local M = {}
M.ids = {'lightning bolt', 'lightning storm', 'shockbloom', "god's spark"}
M.byId = {}
local names = {'[DSC5] Weak Lightning Channel', '[DSC5] Strong Lightning Channel', '[DSC6] Great Lightning Channel', '[DSC7] Divine Lightning Channel'}
local balance = {
    {cost=30, min=5, max=25, secondaryTargets=1, secondaryDamage=10, secondaryRange=300},
    {cost=30, min=5, max=25, secondaryTargets=2, secondaryDamage=15, secondaryRange=400},
    {cost=35, min=1, max=31, secondaryTargets=4, secondaryDamage=25, secondaryRange=500},
    {cost=145, min=13, max=125, secondaryTargets=5, secondaryDamage=35, secondaryRange=600},
}
M.mark = 'detd_lightning_bolt_mark'
M.aim = 'detd_lightning_bolt_aim'
for i,id in ipairs(M.ids) do
    local suffix = i == 1 and '' or '_' .. i
    M.byId[id] = {name = names[i], level=i, balance=balance[i], aim=M.aim..suffix,
        damage = 'detd_lightning_bolt_damage' .. suffix,
        channelDamage = 'detd_lightning_bolt_channel_damage' .. suffix}
end
return M
