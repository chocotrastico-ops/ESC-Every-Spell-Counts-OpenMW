-- Helper on people and the player: starts fights, draws a weapon, sets health and jumps, which only local scripts can do.
local self = require('openmw.self')
local I = require('openmw.interfaces')
local core = require('openmw.core')
local types = require('openmw.types')

local jumping = 0 -- frames left

return {
    engineHandlers = {
        onUpdate = function()
            if jumping == 0 then return end
            jumping = jumping - 1
            self.controls.jump = jumping > 0
        end,
    },
    eventHandlers = {
        EscTestJump = function() jumping = 10 end,
        EscTestSetHealth = function(data)
            local health = types.Actor.stats.dynamic.health(self)
            if data.base then health.base = data.base end
            health.current = data.current
        end,
        EscTestDraw = function() types.Actor.setStance(self, types.Actor.STANCE.Weapon) end,
        EscTestFight = function(data)
            I.AI.startPackage({ type = 'Combat', target = data.target, cancelOther = true })
        end,
        EscTestAskPackage = function(data)
            local package = I.AI.getActivePackage()
            core.sendGlobalEvent('EscTestPackage', { key = data.key, package = package and package.type or 'none' })
        end,
    },
}
