#ifndef ASTERRA_STARTER_SETS_H
#define ASTERRA_STARTER_SETS_H

/*
 * Pokémon Eclipse / Asterra — multi-generation starter data (Gen I–IX).
 *
 * National Dex species IDs. FireRed base ROM only ships Gen I fully;
 * Gen II–IX require species expansion before they can be given in-game.
 * The generation menu and rival counter logic use this table for all gens.
 */

typedef unsigned short AsterraSpecies;

typedef struct
{
    AsterraSpecies grass;
    AsterraSpecies fire;
    AsterraSpecies water;
} AsterraStarterSet;

enum AsterraStarterGeneration
{
    ASTERRA_GEN_I = 0,
    ASTERRA_GEN_II,
    ASTERRA_GEN_III,
    ASTERRA_GEN_IV,
    ASTERRA_GEN_V,
    ASTERRA_GEN_VI,
    ASTERRA_GEN_VII,
    ASTERRA_GEN_VIII,
    ASTERRA_GEN_IX,
    ASTERRA_STARTER_GENERATION_COUNT
};

/* National Dex numbers: Grass / Fire / Water per generation */
static const AsterraStarterSet gAsterraStarterSets[ASTERRA_STARTER_GENERATION_COUNT] =
{
    { 1,   4,   7   }, /* I   Bulbasaur, Charmander, Squirtle */
    { 152, 155, 158 }, /* II  Chikorita, Cyndaquil, Totodile */
    { 252, 255, 258 }, /* III Treecko, Torchic, Mudkip */
    { 387, 390, 393 }, /* IV  Turtwig, Chimchar, Piplup */
    { 495, 498, 501 }, /* V   Snivy, Tepig, Oshawott */
    { 650, 653, 656 }, /* VI  Chespin, Fennekin, Froakie */
    { 722, 725, 728 }, /* VII Rowlet, Litten, Popplio */
    { 810, 813, 816 }, /* VIII Grookey, Scorbunny, Sobble */
    { 906, 909, 912 }  /* IX  Sprigatito, Fuecoco, Quaxly */
};

static const char * const gAsterraStarterGenLabels[ASTERRA_STARTER_GENERATION_COUNT] =
{
    "Gen I   (Kanto)",
    "Gen II  (Johto)",
    "Gen III (Hoenn)",
    "Gen IV  (Sinnoh)",
    "Gen V   (Unova)",
    "Gen VI  (Kalos)",
    "Gen VII (Alola)",
    "Gen VIII(Galar)",
    "Gen IX  (Paldea)"
};

/* 0 = grass, 1 = fire, 2 = water within a set */
static inline AsterraSpecies AsterraGetStarterSpecies(
    enum AsterraStarterGeneration generation,
    unsigned char typeIndex)
{
    if (generation >= ASTERRA_STARTER_GENERATION_COUNT || typeIndex >= 3)
        return 0;
    return (&gAsterraStarterSets[generation].grass)[typeIndex];
}

#endif /* ASTERRA_STARTER_SETS_H */
