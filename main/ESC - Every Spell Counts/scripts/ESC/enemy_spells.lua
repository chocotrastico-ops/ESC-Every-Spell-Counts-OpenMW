-- ESC - Every Spell Counts: which spells enemies get. EDIT THIS FILE to change that; npc_spells.lua reads it.
--
-- For everyone whose spells the game picks and who doesn't sell spells (docs/DESIGN.md, chapter 9, number 8).
-- Every school of magic has a few jobs. An enemy whose class has the school as a MAJOR skill gets one spell
-- for each of its jobs. With the school as a MINOR skill it gets one spell, for the job marked "minor".
-- Other schools give nothing.
--
-- The rows of a job go from strong to weak: { minimum skill, spell ID, spell ID, ... }. An enemy uses the first
-- row that it is good enough for and can afford. The spells in one row are equals: the enemy's name decides which one it gets,
-- always the same one, so two similar mages can differ.
--
-- Curses don't belong here: they are for the undead and the Daedra (Remmy).

return {
    -- No spell may cost more than this part of the enemy's magicka.
    costLimit = 1 / 3,

    -- The combat AI rates these above a poison spell. An enemy with Destruction as a major skill
    -- doesn't get them, because poison should come first.
    beforePoison = {
        'frost_shield', -- Cold Aura
        'fire shield', 'frost shield', 'lightning shield',
        'strong fire shield', 'strong frost shield', 'strong shock shield',
        'summon flame atronach', 'summon bonelord',
    },

    jobs = {
        -- Destruction. Every enemy with this school gets a poison. Toxic Cloud isn't here: it would hit their friends.
        { job = 'poison', school = 'destruction', minor = true, rows = {
            { 70, 'deadly poison [ranged]', 'potent poison' },
            { 60, 'deadly poison' },
            { 50, 'poisonbloom', 'viperbolt' },
            { 40, 'esc_scathebloom', 'esc_netch_sting' }, -- ESC's own, cheaper than Poisonbloom
            { 20, 'poison', 'poisonous touch' }, -- low, so that nobody with this school goes without
        } },
        { job = 'fire', school = 'destruction', rows = {
            { 50, 'flamebolt', 'firebloom' },
            { 40, 'fireball_large' },
            { 35, 'fireball', 'cruel firebloom' },
        } },
        { job = 'frost', school = 'destruction', rows = {
            { 50, 'frost bolt', 'frostbloom' },
            { 40, 'frostball_large' },
            { 35, 'frostball', 'shard' },
        } },
        { job = 'shock', school = 'destruction', rows = {
            { 50, 'lightning bolt', 'shockbloom' },
            { 40, 'shockball', 'shockball_large' },
            { 35, 'spark' },
        } },
        { job = 'wound', school = 'destruction', rows = {
            { 60, 'daedric bite' },
            { 40, 'heartbite', 'blood sacrifice', 'firefist', 'frostfist' },
            { 35, 'spirit knife', 'stormhand' },
        } },
        { job = 'weaken', school = 'destruction', rows = {
            { 65, 'sleep' },
            { 50, 'strength leech', 'enervate', 'clumsiness', 'torpor' },
        } },

        -- Alteration
        { job = 'pin down', school = 'alteration', rows = {
            { 65, 'crushing burden' },
        } },
        { job = 'elemental shield', school = 'alteration', rows = {
            { 70, 'strong fire shield', 'strong frost shield', 'strong shock shield' },
            { 50, 'fire shield', 'frost shield', 'lightning shield', 'frost_shield' },
            { 35, 'fire barrier', 'frost barrier', 'shock barrier' },
        } },
        { job = 'armor', school = 'alteration', minor = true, rows = {
            { 35, 'first barrier' },
        } },

        -- Illusion. The two Blinds add up on purpose.
        { job = 'blind', school = 'illusion', minor = true, rows = {
            { 40, 'blindself' }, -- the ranged one: vanilla's hits the caster, ESC's hits you
            { 35, 'blind', "erelvam's wild sty" },
        } },
        { job = 'second blind', school = 'illusion', rows = {
            { 50, "alad's caliginy" },
        } },
        { job = 'paralyze', school = 'illusion', rows = {
            { 70, "medusa's gaze" },
            { 60, 'scrib_paralysis' },
            { 50, 'paralysis' },
        } },
        { job = 'silence', school = 'illusion', rows = {
            { 60, 'far silence' },
            { 40, 'silence' },
        } },
        { job = 'sound', school = 'illusion', rows = {
            { 60, 'dire noise' },
            { 50, 'cruel noise' },
            { 35, 'noise' },
        } },

        -- Conjuration. An enemy can have only one summoned creature at a time.
        { job = 'summon', school = 'conjuration', minor = true, rows = {
            { 80, 'summon daedroth', 'summon storm atronach' },
            { 70, 'summon dremora', 'summon frost atronach', 'summon hunger' },
            { 60, 'summon clanfear', 'summon flame atronach', 'summon bonelord' },
            { 50, 'summon greater bonewalker' },
            { 40, 'summon scamp', 'summon skeletal minion', 'summon least bonewalker' },
            { 35, 'summon ancestral ghost' },
            { 35, 'ghost guard' },
        } },

        -- Mysticism
        { job = 'drain life', school = 'mysticism', minor = true, rows = {
            { 50, 'absorb health', 'absorb health [ranged]' },
            { 40, 'esc_blood_tithe' }, -- ESC's own, between the other two
            { 35, 'righteousness' },
        } },
        { job = 'remove effects', school = 'mysticism', rows = {
            { 40, 'dispel' },
            { 35, "almalexia's grace" },
        } },

        -- Restoration has no spell that harms you.
        { job = 'heal', school = 'restoration', minor = true, rows = {
            { 50, 'hearth heal' },
            { 35, "balyna's perfect balm", "mother's kiss", "veloth's grace", "troll's blood" },
        } },
    },
}
