#ifndef ASTERRA_RIVAL_LOGIC_H
#define ASTERRA_RIVAL_LOGIC_H

#include "starter_sets.h"

/*
 * Nova always picks the type that beats the player's choice:
 *   grass(0) beaten by fire(1)
 *   fire(1)  beaten by water(2)
 *   water(2) beaten by grass(0)
 *
 * Index math: rivalIndex = (playerIndex + 1) % 3  for type advantage,
 * or (playerIndex + 2) % 3 for classic FireRed "counters by cycle".
 * Asterra uses type advantage so Nova feels competitively sharp.
 */
static inline unsigned char AsterraGetRivalStarterIndex(unsigned char playerIndex)
{
    return (unsigned char)((playerIndex + 1) % 3);
}

static inline AsterraSpecies AsterraGetRivalStarter(
    enum AsterraStarterGeneration generation,
    unsigned char playerIndex)
{
    if (generation >= ASTERRA_STARTER_GENERATION_COUNT || playerIndex >= 3)
        return 0;

    return AsterraGetStarterSpecies(generation, AsterraGetRivalStarterIndex(playerIndex));
}

#endif /* ASTERRA_RIVAL_LOGIC_H */
