# Eclipse Mechanics

Asterra expresses advanced battle systems through the Eclipse Cycle rather than importing them as-is from later generations.

## Mega Evolution → Eclipse Resonance

Certain Pokémon can enter a temporary Resonance state when holding an Eclipse Stone (or during active Eclipse phases). The visual is a localized corona / shadow flare rather than the standard Mega stone effect. Design notes:

- Limited to species that thematically fit Asterra zones.
- Duration tied to remaining Eclipse energy or a single battle.
- Story-relevant for Team Umbra experiments.

## Dynamax / Gigantamax → Eclipse Amplification

In designated Eclipse Zones (Black Eclipse Zone, certain ruins, post-game areas) a Pokémon can Amplify, growing in size and power for three turns. Gigantamax-style unique moves become Eclipse Signature attacks.

- Only available when the local Eclipse intensity is high.
- Visual: purple-black energy field matching the Black Eclipse Zone art.
- Nova and Team Umbra both research Amplification; the player encounters it as both opportunity and threat.

## Z-Moves → Eclipse Catalysts

Z-Crystals are replaced by Eclipse Catalysts — small fragments that store a single powerful Eclipse-charged attack. Using one consumes the catalyst and produces a dramatic eclipse-themed animation.

- Catalysts are found at ancient Eclipse sites.
- Team Umbra seeks to mass-produce or control them.

## Data tables

Machine-readable stubs live in `data/mechanics/eclipse_mechanics.json`.

## Implementation status

These systems are design-complete for the original story. Engine support requires pret expansions or custom ASM beyond the current FireRed base. Stubs and data tables are present; concrete battle integration will follow as the playable ROM matures.

All systems remain optional flavor until the core region, story, and Gen 1–3 playable loop are solid. They are original Asterra expressions of the Eclipse Cycle.
