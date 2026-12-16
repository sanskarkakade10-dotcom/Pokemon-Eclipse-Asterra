#ifndef ASTERRA_ECLIPSE_SYSTEMS_H
#define ASTERRA_ECLIPSE_SYSTEMS_H

/*
 * Eclipse battle systems and Journey-inspired QoL flags for Pokémon Eclipse: Asterra.
 *
 * These are original Asterra expressions. They are installed into the pret tree by
 * tools/apply_asterra_overlay.sh but are not linked into vanilla pokefirered yet:
 * Mega / Dynamax / Gigantamax / Z-Move battle engines need an expanded base.
 * Adapted ideas from journey-v1.0.3.gba (wild scaling toggle, following Pokémon,
 * fast travel, reusable field moves) stay Asterra-named and story-specific.
 *
 * Nova never assists the player. Rival flags only record competitive encounters.
 */

enum AsterraEclipseSystem
{
    ASTERRA_ECLIPSE_RESONANCE = 0,    /* Mega-style, item: Eclipse Stone */
    ASTERRA_ECLIPSE_AMPLIFICATION,    /* Dynamax / Gigantamax-style, 3 turns */
    ASTERRA_ECLIPSE_GIGANTAMAX,       /* Amplification form with a signature attack */
    ASTERRA_ECLIPSE_CATALYST,         /* Z-Move-style, one charged attack */
    ASTERRA_ECLIPSE_SYSTEM_COUNT
};

enum AsterraJourneyQol
{
    ASTERRA_QOL_WILD_SCALING = 0,     /* Options toggle; does not touch legendaries */
    ASTERRA_QOL_ECLIPSE_COMPANION,    /* lead Pokémon follows */
    ASTERRA_QOL_TOWN_MAP_WARP,        /* visited cities/routes */
    ASTERRA_QOL_FIELD_MOVE_KEY_ITEM,  /* Escape Rope style; no HM slaves */
    ASTERRA_QOL_DAY_NIGHT_ECLIPSE,    /* dusk / eclipse encounter shift */
    ASTERRA_QOL_COUNT
};

/* Nova is a rival, not an ally. These flags must never unlock help, heals, or gifts. */
enum AsterraNovaFlag
{
    ASTERRA_NOVA_MET = 0,
    ASTERRA_NOVA_LAB_BATTLE,
    ASTERRA_NOVA_ROUTE1_RACE,
    ASTERRA_NOVA_REFUSED_HELP,
    ASTERRA_NOVA_FLAG_COUNT
};

#endif /* ASTERRA_ECLIPSE_SYSTEMS_H */
