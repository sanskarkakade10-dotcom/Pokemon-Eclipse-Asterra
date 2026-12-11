# Pokémon Eclipse — Game Design

## Vision

Pokémon Eclipse is a new adventure built on the FireRed gameplay foundation but designed around an original region, story and progression.

The goal is to preserve the strengths of Generation III while adding a broader Pokémon ecosystem (Gen 1–9), stronger narrative identity, modern quality-of-life features, and expanded battle systems (Mega Evolution, Dynamax/Gigantamax, Z-Moves) expressed through Asterra's unique Eclipse Cycle.

## Core gameplay

- Traditional turn-based Pokémon battles.
- Exploration-driven progression across the official Asterra Region map.
- Eight regional Gym challenges, followed by an Elite Four and Champion.
- Optional side quests and post-game exploration.
- Wild Pokémon and trainer teams designed around Asterra's regional ecology, drawing from Gen 1–9 species.

## Starter philosophy

The classic Kanto starters are not discarded. Bulbasaur, Charmander and Squirtle remain the iconic foundation.

The planned starter selector expands this into generation-based pools. The player chooses a generation/pool and then selects a starter from that pool. Nova receives a suitable counter based on the player's selection and treats the choice as a competitive challenge.

Target pools expand over development:

- Generation I — Bulbasaur / Charmander / Squirtle
- Generation II — Chikorita / Cyndaquil / Totodile
- Generation III — Treecko / Torchic / Mudkip
- Later generations added as the species data system supports them.

## Expanded battle systems

These systems are planned as original Asterra implementations tied to the Eclipse Cycle (not direct copies of later-generation mechanics):

- **Mega Evolution**: Available mid-to-late game via Eclipse-influenced Mega Stones. Changes forms and stats under specific conditions.
- **Dynamax / Gigantamax**: Regional phenomenon linked to Eclipse energy. Certain areas or events allow temporary size/power boosts. Gigantamax forms are unique to Asterra lore.
- **Z-Moves**: Eclipse-powered one-time attacks unlocked through story progression or rare items. Distinct from Alola implementations.

Implementation will require engine extensions beyond base FireRed; design documents and data tables will precede full engine work.

## Eclipse system

The Eclipse Cycle is the game's central world mechanic. Story events, legendary Pokémon and certain areas will be tied to eclipse phases.

Potential future gameplay uses include:

- special encounters
- altered Pokémon forms
- hidden areas
- time/event-based NPC behavior
- unique Team Umbra operations
- triggers for Mega, Dynamax, or Z-Move availability

## Sprite and asset pipeline

- Pokémon sprites: Sourced from public resources at https://msikma.github.io/pokesprite/overview/dex-gen7.html (and expanded dex views) and https://pokeapi.github.io/sprites/bulk.html. Converted and adapted for GBA via the graphics pipeline.
- Character sprites (player, Nova, Lyra, Gym Leaders, Team Umbra, NPCs): Newly created original designs. Do not reuse or closely resemble FireRed/LeafGreen character sprites. Maintain consistent pixel style with the region map.

## Design rule

A feature should be implemented as a real game mechanic whenever practical. Cosmetic text changes are useful for prototypes but should not be mistaken for finished gameplay systems. All story elements must remain original to Asterra and the Eclipse Cycle.
