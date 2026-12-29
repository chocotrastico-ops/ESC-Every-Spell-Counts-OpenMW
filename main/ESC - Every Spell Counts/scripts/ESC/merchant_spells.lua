-- ESC - Every Spell Counts: the spells that ESC adds to people who already sell spells. EDIT THIS FILE to change
-- that; npc_spells.lua reads it.
--
-- Remmy's rule (docs/DECISIONS.md, decision 40): only people who are spell merchants already, and the merchant's own rank in
-- the guild or the Temple decides how strong the spells are. The player's rank is never checked.
--
-- Each group: every one of these merchants sells every one of these spells, on top of what they sell in vanilla.
-- Write the IDs in small letters. openmw.log names a spell or a merchant that the game doesn't know. A merchant may stand in more than one group. A spell that you take out of a group
-- stays with that merchant in saves where the player has met them.

return {
    -- FIRE, FROST, SHOCK AND POISON
    -- Tiers 1 and 2, with the fists and the Black spells. Balmora and Wolverine Hall, rank 1 in the Mages Guild.
    { merchants = { 'estirdalin', 'marayn dren', 'uleni heleran' }, spells = {
        'fire bite', 'fireball', -- Minor Fire Bite, Minor Flamebolt
        'esc_lesser_fire_bite', 'fireball_large', 'firefist', -- Lesser Fire Bite, Lesser Flamebolt, Firefist
        'frostbite', 'frostball', -- Minor Frostbite, Minor Frost Bolt
        'esc_lesser_frostbite', 'frostball_large', 'frostfist', -- Lesser Frostbite, Lesser Frost Bolt, Frostfist
        'shock', 'spark', -- Minor Shockbite, Minor Lightning Bolt
        'esc_lesser_shockbite', 'shockball', 'stormhand', -- Lesser Shockbite, Lesser Lightning Bolt, Stormfist
        'poisonous touch', 'poison', -- Minor Viperbite, Minor Viperbolt
        'esc_lesser_viperbite', 'esc_netch_sting', -- Lesser Viperbite, Lesser Viperbolt
        'black hand', 'esc_black_bolt',
    } },
    -- Tier 3, with its gimmicks and Toxic Cloud. Caldera (Mages Guild) and Sadrith Mora (Telvanni), rank 2.
    { merchants = { 'medila indaren', 'urtiso faryon' }, spells = {
        'esc_fire_bite', 'flamebolt', 'fire storm', 'cruel firebloom', -- Fire Bite, Flamebolt, Fireball, Scorch
        'esc_frostbite', 'frost bolt', 'frost storm', 'esc_numbing_cold', -- Frostbite, Frost Bolt, Frostball, Numbing Cold
        'shockbite', 'lightning bolt', 'shockball_large', 'esc_static_shock', -- Shockbite, Lightning Bolt, Shockball, Static Shock
        'viperbite', 'poisonbloom', 'esc_toxic_cloud', -- Viperbite, Viperbolt, Toxic Cloud
    } },
    -- Tier 4, with the Blasts and the three mixes with poison. Ald-ruhn, rank 4 in the Mages Guild.
    { merchants = { 'heem_la' }, spells = {
        'esc_greater_fire_bite', 'esc_greater_flamebolt', 'esc_greater_fireball', 'esc_greater_fireblast',
        'esc_greater_frostbite', 'esc_greater_frost_bolt', 'esc_greater_frostball', 'esc_greater_frostblast',
        'esc_greater_shockbite', 'esc_greater_lightning_bolt', 'shockbloom', 'lightning storm', -- ..., Greater Shockball, Greater Shockblast
        'deadly poison', 'viperbolt', -- Greater Viperbite, Greater Viperbolt
        'esc_pyrolysis', 'esc_cryolysis', 'esc_electrolysis',
    } },
    -- Tier 5, with its gimmicks and Dire Toxic Cloud. Salver Lleran in Vivec (Telvanni, rank 5), Malven Romori in Vivec (Mages Guild, rank 7).
    { merchants = { 'salver lleran', 'malven romori' }, spells = {
        'esc_dire_fire_bite', 'esc_dire_flamebolt', 'esc_dire_fireball', 'esc_immolate',
        'esc_dire_frostbite', 'esc_dire_frost_bolt', 'esc_dire_frostball', 'esc_flash_freeze',
        'esc_dire_shockbite', 'esc_dire_lightning_bolt', 'esc_dire_shockball', 'esc_overload',
        'esc_dire_viperbite', 'esc_dire_viperbolt', 'poison_powerful', -- ..., Dire Toxic Cloud
    } },
    -- Tier 6, with the Blasts, Enemies Explode and the Daedric Black spells.
    { merchants = { 'malven romori' }, spells = {
        'esc_daedric_fire_bite', 'esc_daedric_flamebolt', 'esc_daedric_fireball', "god's fire", 'esc_enemies_explode', -- ..., Daedric Fireblast
        'esc_daedric_frostbite', 'esc_daedric_frost_bolt', 'esc_daedric_frostball', "god's frost", -- ..., Daedric Frostblast
        'esc_daedric_shockbite', 'esc_daedric_lightning_bolt', 'esc_daedric_shockball', 'esc_daedric_shockblast',
        'potent poison', 'esc_daedric_viperbolt', -- Daedric Viperbite
        'esc_daedric_black_hand', 'esc_daedric_black_bolt',
    } },

    -- DAMAGE HEALTH
    -- Tiers 1 to 3. Suran, rank 1 in the Temple.
    { merchants = { 'elynu saren' }, spells = {
        'spirit knife', 'esc_minor_heartbolt', -- Minor Heartbite
        'heartbite', 'test_spell', -- Lesser Heartbite, Lesser Heartbolt
        'esc_heartbite', 'daedric bite', -- Heartbolt
    } },
    -- Tier 4. Ald-ruhn, rank 4 in the Temple.
    { merchants = { 'folvys andalor' }, spells = { 'esc_greater_heartbite', 'esc_greater_heartbolt' } },
    -- Tiers 5 and 6. Vivec's High Fane, rank 6 in the Temple.
    { merchants = { 'dileno lloran' }, spells = {
        'esc_dire_heartbite', 'esc_dire_heartbolt', 'esc_daedric_heartbite', 'esc_daedric_heartbolt', "vivec's_wrath",
    } },

    -- HEALING AND FATIGUE
    -- Restore Fatigue, tiers 1 to 3, and the heals for others. Balmora, Vivec, Gnisis and Ald-ruhn, rank 4 in the Temple.
    { merchants = { 'llathyno hlaalu', 'danso indules', 'mehra drora', 'folvys andalor' }, spells = {
        'esc_catch_breath', 'rest of st. merris', 'esc_second_wind', 'esc_vigor_surge', 'esc_stamina', 'esc_tireless',
        'heal companion', 'great heal companion', 'sp_rangedheal', -- ..., Healing Word
    } },
    { merchants = { 'folvys andalor' }, spells = { 'esc_endless_march', 'esc_greater_hearth_heal' } },
    { merchants = { 'dileno lloran' }, spells = { 'esc_veloths_mercy' } },
    -- Absorb Health by touch and from a distance: people who sell Absorb Health already.
    { merchants = { 'aunius autrus', 'felara andrethi' }, spells = { 'esc_blood_tithe', 'absorb health [ranged]' } },

    -- RESISTANCES AND ELEMENTAL SHIELDS, the first step: hard to find in vanilla
    -- Resist Fire, Frost and Shock: one healer each in Balmora, Ald-ruhn, Pelagiad, Suran, Vivec and Vos.
    { merchants = { 'sharn gra-muzgob', 'lloros sarano', 'ygfa', 'elynu saren', 'idonea munia', 'eldrilu dalen' }, spells = {
        'resist fire', 'resist frost', 'resist shock',
    } },
    { merchants = { 'scelian plebo' }, spells = { 'resist shock' } }, -- sells the other two already
    -- Fire, Frost and Shock Barrier. The Mages Guild in Balmora, Ald-ruhn and Caldera.
    { merchants = { 'marayn dren', 'orrent geontene', 'medila indaren' }, spells = { 'fire barrier', 'frost barrier', 'shock barrier' } },
    { merchants = { 'malven romori' }, spells = { 'shock barrier' } }, -- sells the other two already

    -- SPELLS THAT NOBODY SOLD (decision 42). Each goes to somebody who sells the other steps of its ladder already.
    { merchants = { 'fanildil' }, spells = { 'great resist shock' } }, -- Ebonheart; sells the ones for fire and frost
    { merchants = { 'nerile andaren' }, spells = { 'fortify alchemy skill', 'assured unseen wisdom' } }, -- Mournhold, rank 5 in the Temple
    { merchants = { 'estirdalin' }, spells = { 'noise', 'cruel earwig' } }, -- Balmora; sells Earwig

    -- WEAKNESSES, three tiers each: whoever sold an old one sells the new ones
    { merchants = {
        'ervona barys', 'elynu saren', 'eraamion', 'estoril', 'marayn dren', 'mertisi andavel', 'urtiso faryon', 'tinaso alan',
    }, spells = {
        'weakness to fire', 'esc_weakness_to_fire_2', 'dire weakness to fire',
        'weakness to frost', 'esc_weakness_to_frost_2', 'dire weakness to frost',
        'weakness to shock', 'esc_weakness_to_shock_2', 'dire weakness to shock',
        'esc_weakness_to_elements_1', 'esc_weakness_to_elements_2', 'esc_weakness_to_elements_3', -- fire, frost and shock in one
        'weakness to magicka', 'esc_weakness_to_magicka_2', 'dire weakness to magicka',
        'weakness to poison', 'esc_weakness_to_poison_2', 'dire weakness to poison',
    } },
    { merchants = { 'malven romori' }, spells = {
        'weakness to fire', 'esc_weakness_to_fire_2', 'dire weakness to fire',
        'esc_weakness_to_elements_1', 'esc_weakness_to_elements_2', 'esc_weakness_to_elements_3',
    } },
    { merchants = { 'felen maryon' }, spells = { 'weakness to magicka', 'esc_weakness_to_magicka_2', 'dire weakness to magicka' } },
    { merchants = { 'salam andrethi' }, spells = { 'weakness to poison', 'esc_weakness_to_poison_2', 'dire weakness to poison' } },
}
