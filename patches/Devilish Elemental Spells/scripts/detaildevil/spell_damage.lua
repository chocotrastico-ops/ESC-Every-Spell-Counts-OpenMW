-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the two functions before the end.
-- Read the winning effect before the spell is replaced by cast markers.
local M={}
function M.read(effect,percent)
    local function scaled(n) return math.floor(n*percent/100+.5) end
    return {lo=scaled(effect.magnitudeMin),hi=scaled(effect.magnitudeMax),
        area=effect.area or 0,duration=effect.duration or 1}
end
function M.part(n,i,count)
    return math.floor(n*i/count+.5)-math.floor(n*(i-1)/count+.5)
end
function M.label(kind,d)
    local range=d.lo==d.hi and tostring(d.lo) or (d.lo..'-'..d.hi)
    return kind..' '..range..' pts'..(d.area>0 and (' in '..d.area..' ft') or '')
end
-- ESC: fire burns on for 20% of the hit over 5 s, frost lingers for 10% over 3 s, at least 1 per second.
function M.linger(id,range,lo,hi,seconds)
    local share,duration=.1,3
    if id=='firedamage' then share,duration=.2,5 end
    local function part(n) return math.max(1,math.floor(n*seconds*share/duration+.5)) end
    return {id=id,range=range,area=0,duration=duration,magnitudeMin=part(lo),magnitudeMax=part(hi)}
end
function M.after(id,lo,hi,seconds)
    local e=M.linger(id,nil,lo,hi,seconds)
    return ', then '..(e.magnitudeMin==e.magnitudeMax and '' or e.magnitudeMin..'-')..e.magnitudeMax..' for '..e.duration..' s'
end
return M
