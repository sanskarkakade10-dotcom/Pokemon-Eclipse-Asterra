# Development Roadmap

## v0.1 — Foundation

**Status: complete**

- Repository created, story/characters/design documented.

## Map design (official pixel map)

**Status: complete (source of truth)**

- Full Asterra geography in `docs/ASTERRA_REGION.md` and `data/maps/asterra_map_headers.json`. Derived directly from the official Asterra Region pixel map image (Frostpeak Mountains through Black Eclipse Zone, all labeled towns, forests, deserts, marshes, islands, and Routes 1–19). Confirmed against provided map image. All subsequent map work uses this as the sole geography reference.

## v2.5 — Story / sprite pipeline polish

**Status: complete (docs)**

- Competitive rival, Gen 1–9 design notes, sprite sources documented.

## v2.6 — Real pret integration (PLAYABLE DIFFERENCE)

**Status: complete**

First branch that changes the **built GBA ROM**:

- Map names: Aster Haven, Eclipse Haven, Verdant Forest, Black Eclipse Zone, etc.
- Route 1 wild encounters: Oddish, Bellsprout, Nidoran, Spearow mixed with Pidgey/Rattata.
- Opening text: Aster Haven / Professor Lyra where text.inc is patched.
- CI verifies overlay before build and uploads a non-vanilla ROM.

## v2.7 — Full map name adaptation

**Status: complete**

- Expanded overlay renames for Snowcrest Cave, Glacier Pass, Iceveil, Frostpeak, Routes 2–19, islands, etc.

## v2.8 — Connections, events, blockmap stubs

**Status: complete**

- Connection validator
- Event placements for all maps (story hooks on Aster Haven, Route 1, Eclipse Haven, Celestia, Black Eclipse Zone, etc.)
- Sample blockmap generator aligned to official map headers

## v2.9 — Zone encounters

**Status: complete**

- Ecological zone encounter tables matching the official map.

## v3.0 — Character sprites & Eclipse mechanics

**Status: complete**

- Original character sprite specifications and stub generator.
- Eclipse Mechanics design (Mega / Dynamax / Z-Moves as regional systems).
- Sprite pipeline tightened to the two specified sources for Pokémon.

## v3.1 — Fixed rival name: Nova

**Status: complete**

- Rival always Nova; competitive framing; no supportive dialogue.

## v3.2 — Gen 1–9 starters & widened wild encounters

**Status: complete**

- Starter sets for all nine generations.
- Zone encounters themed across Gen 1–9.

## v3.3 — Sprite pipeline, mechanics data, story expansion

**Status: complete**

- Enhanced Pokémon sprite pipeline with Asterra-core species list (Gen 1–9 mix).
- Character sprite prompt generator for original designs.
- Eclipse mechanics JSON data tables.
- Continued emphasis on original story and competitive Nova.

## v3.4 — Map confirmation + mechanics implementation stubs

**Status: complete**

- Official pixel map reconfirmed as geography source of truth (matches provided map image).
- Mechanics implementation stubs added for Eclipse-powered Mega / Dynamax / Z-Moves.
- Original story and competitive Nova further locked in.
- Sprite pipeline notes tightened to exact source URLs.

## v3.5 — Sprite pipeline enhancement & story expansion

**Status: complete**

- Added `--starters` flag to sprite pipeline covering all Gen 1–9 starter species.
- Expanded original story details in Act I–III (Eclipse history, Nova's non-supportive competition, Team Umbra ideology, Black Eclipse Zone ties).
- Reinforced that all map work derives solely from the official Asterra pixel map.
- Character sprites remain fully original; Pokémon sprites continue to target the two specified sources.

## v3.6 — Map image confirmation & early story event scripts

**Status: complete**

- Explicit confirmation that the provided Asterra Region pixel map image is the definitive source of truth for all geography, headers, and connections.
- Added early story event script stubs covering Aster Haven opening, Gen 1-9 starter selection flow, and competitive Nova dialogue (strictly non-supportive).
- Continued reinforcement of original character sprites, specified Pokémon sprite sources, Gen 1-9 ecosystem, and Eclipse-based Mega/Dynamax/Z-Moves.

## v3.7 — Early-game playable flow & map-aligned gym leaders

**Status: complete**

- Expanded early story scripts into more concrete, pret-ready stubs for the full opening sequence (home → lab → generation menu → Poké Balls → Nova challenge).
- Added Gym Leader roster aligned exactly to the official pixel map cities and ecological zones.
- Strengthened playable early-game path while keeping story fully original to the Eclipse Cycle.
- Nova remains strictly competitive with no supportive dialogue.

## v3.8 — Pret overlay expansions & first Gym

**Status: complete**

- Concrete first Gym (Eclipse Haven / Aurelia) script stubs and team data.
- Expanded overlay path for story flags and early script injection.
- Continued map confirmation from provided pixel map image.
- Progress toward playable early-game + first Gym RC.

## v3.9 — Second Gym & post-gym story expansion

**Status: complete**

- Concrete second Gym (Seabreeze City / Maren) script stubs and sample Flying team data.
- Post-first-gym competitive Nova encounter stub on the western route.
- Continued map confirmation (Seabreeze placement) from provided pixel map image.
- Progress toward playable path through second Gym while keeping story original and Nova competitive.

## v4.0 — Third Gym & script injection progress

**Status: complete**

- Concrete third Gym (Celestia Highlands / Solene) script stubs and sample Psychic team data.
- Post-second-gym competitive Nova encounter stub on highland approaches.
- Continued map confirmation (Celestia Highlands elevated plateau) from provided pixel map image.
- Progress toward playable path through third Gym while keeping story original and Nova competitive.
- Overlay notes expanded for story flag and Gym event injection into pret maps (Aster Haven → Route 1 → Eclipse Haven → Seabreeze → Celestia path).

## v4.1 — Fifth/Sixth Gyms, NPC trainers, scaling

**Status: complete**

- Concrete fifth Gym (Iceveil Town / Frost) and sixth Gym (Stormpeak City / Vesper) script stubs and sample teams.
- Post-fourth-gym competitive Nova encounter stub on northern mountain approaches.
- Full Gen 1 sample teams for all eight Gyms in gym_leaders.json.
- NPC trainer samples across routes with Gen 1-9 design mix.
- Eclipse Intensity scaling stub adapted from Journey mechanisms.
- Continued map confirmation from provided pixel map image.
- Progress toward playable path through sixth Gym and Black Eclipse approaches while keeping story original and Nova competitive.

## v4.2 — Full Gym path (7-8) and Elite Four scaffolding

**Status: current**

- Concrete seventh Gym (Twilight Town / Liora) and eighth Gym (Aurora City / Helios) script stubs.
- Post-sixth-gym competitive Nova encounter stub on northern routes.
- Elite Four and Champion (Nova) stubs with original Eclipse Cycle themes.
- Continued map confirmation from provided pixel map image.
- Progress toward complete Gym progression and League approach while keeping story original and Nova competitive.

## Next (v4.3+)

- Inject more concrete scripts into pret (story flags, Gym events for all eight Gyms, Elite Four).
- Unique map layout generation beyond Kanto geometry overlays (using existing blockmaps and playable layouts).
- Original character sprite asset creation from prompts.
- Species expansion scaffolding for Gen 2–9.
- Concrete battle engine hooks for Eclipse Mega / Dynamax / Z-Moves.
- Playable RC covering Aster Haven through eighth Gym, League, and Black Eclipse Zone.
- Further Journey-inspired QoL (following Pokémon, fast travel refinements, day/night Eclipse phases).

## Long-term goal

Original Asterra story and region, multi-gen ecosystem, advanced battle systems, polished playable ROM distinct from FireRed.
