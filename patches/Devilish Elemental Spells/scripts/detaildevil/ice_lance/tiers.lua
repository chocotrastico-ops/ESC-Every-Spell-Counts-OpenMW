-- From Devilish Elemental Spells 3.6.8 by DetailDevil, who allows it. ESC only changes the names, and the damage and magicka of the spells that last four seconds.
local lesser={name='[DFrV1] Lesser Ice Splinters',suffix='_lesser'}
return {
    splinters={
        frostball=lesser, shard={name='[DFrV1] Ice Shards',suffix="_shard"},
        frostball_large={name='[DFrV2] Ice Splinters',suffix=''},
        ['frost bolt']={name='[DFrV2] Great Ice Splinters',suffix='_great'},
    },
    wind={
        ['frost storm']={name='[DFrC3] Ice Wind',cost=25,damage=14,fall=0.6,suffix='_base'},
        frostbloom={name='[DFrC3] Strong Ice Wind',cost=25,damage=16,fall=1,suffix=''},
        ["god's frost"]={name='[DFrC4] Great Ice Wind',cost=135,damage=89,fall=1.5,suffix='_great'},
    },
}
