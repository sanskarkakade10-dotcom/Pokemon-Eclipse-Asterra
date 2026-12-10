# Development Roadmap

## v0.1 — Foundation

**Status: complete**

- Repository created.
- Asterra identity documented.
- Story foundation documented.
- Character concepts documented.
- Starter philosophy documented.
- First-route prototype concept documented.

## v0.2 — Starter System

**Status: in progress (Eclipse + Route 1 + Aster Haven scaffolding + encounter tools + early trainers + Umbra foreshadow + v0.3 prep)**

- Implement a real starter-generation selection menu.
- Preserve Kanto starters.
- Add Gen II and Gen III starter pools.
- Add rival counter-selection logic.
- Begin custom opening scripts.
- Overlay tools, unit tests, and CI GBA builds exist.
- Dialogue flavor and confirmation texts drafted.
- First Eclipse incident script template expanded with full map script outline and movement stubs.
- Route 1 entry flavor and map plan scaffolding added.
- Overlay patcher for Eclipse cutscene and Route 1 entry added (`tools/patch_eclipse_incident.py`).
- Machine-readable encounter table (`data/encounters/route1_asterra.json`) prepared.
- Wild encounter generator tool (`tools/generate_wild_encounters.py`) added.
- Aster Haven town plan documented.
- Early Route 1 trainer JSON and Umbra foreshadow dialogues added.
- Trainer stub generator added.
- Next: refine script injection against live pret source in CI, wire wild encounters and trainers, and begin town string/map renames.
- v0.3 preparation docs and early next-route scaffolds added.

## v0.3 — Asterra Opening

**Status: planning / early scaffolding (first gym + Umbra intro + gym leader data + second town concept)**

- Build the Aster Haven opening sequence.
- Introduce Lyra and Nova properly.
- Create the first Eclipse incident (cutscene plan started; script template ready).
- Replace the remaining Kanto opening references.
- Transition cleanly from lab to first route after Nova battle.
- Expand Aster Haven with interior maps, NPCs, and early shops (plan in docs/V0.3_ASTER_HAVEN_EXPANSION.md).
- Add Route 2 early encounter table and map notes.
- Incorporate early trainer battles on Route 1 and Route 2.
- First gym (Aster Haven / Eclipse Grove) story beats and leader concept defined.
- Team Umbra first grunt sighting and ideology dialogue scaffolded.
- Gym leader party data and post-battle dialogue stub added.
- Route 3 early encounter table scaffolded.
- Second town (Lumina Rest) concept documented.

## v0.4 — First Adventure Area

**Status: early scaffolding (Route 3 trainers + Lumina Rest NPCs + badge stub)**

- Build Aster Haven map.
- Build Route 1 map (plan documented).
- Implement wild encounters and early trainers.
- Add first optional event.
- Connect to Route 2.
- Implement first gym battle and badge.
- Begin second town (Lumina Rest) map and Route 3.
- Route 3 trainer JSON and Lumina Rest NPC scaffolds added.
- Gym badge logic stub prepared for overlay.
- Next: map headers, full event injection, and pret CI verification of the gym-to-Lumina path.

## v0.5 — Team Umbra

**Status: early scaffolding (ruins event + Route 4 + artifact thread)**

- Add Team Umbra introduction (early sighting scaffolded).
- Add first villain event (ruins confrontation script stub + grunt data).
- Introduce the Eclipse artifact/lore thread (Eclipse Core / Artifact fragment).
- Route 4 / Ruins Path encounter table scaffolded.
- Umbra grunt trainer JSON and first event .inc prepared.
- Next: overlay injection for the ruins event, map headers for Eclipse Ruins, and expand to second gym or next town.

## v0.6 — Second Gym and Regional Expansion

**Status: early scaffolding (Lumina Rest gym + Route 5 + Aether Vale concept)**

- Second gym (Lumina Rest / Electric theme) leader data, party, and script stub added.
- Route 5 / Aether Path encounter table scaffolded.
- Early Route 5 trainers and Umbra scout JSON prepared.
- Next town concept (Aether Vale) documented.
- Artifact progression and badge logic continued.
- Next: overlay injection for gym and Route 5, map headers for Aether Vale, and third gym / mid-game story planning.

## v0.7 — Aether Vale and Third Gym

**Status: early scaffolding (Aether Vale gym + Route 6 + Black Eclipse foreshadow)**

- Third gym (Aether Vale / Psychic theme) leader data, party, and script stub added.
- Route 6 / Shadow Path encounter table scaffolded.
- Early Route 6 trainers and Umbra patrol JSON prepared.
- Aether Vale NPC scaffolds and town expansion notes added.
- Second Artifact fragment and Black Eclipse mid-game foreshadow documented.
- Next: overlay injection for gym and Route 6, map headers for Aether Vale, and fourth gym / mid-game confrontation planning.

## v0.8 — Nocturne Hollow and Fourth Gym

**Status: early scaffolding (Nocturne Hollow gym + Route 7 + mid-game Umbra confrontation)**

- Fourth gym (Nocturne Hollow / Dark theme) leader data, party, and script stub added.
- Route 7 / Shadow Forest Path encounter table scaffolded.
- Early Route 7 trainers and Umbra patrol JSON prepared.
- Nocturne Hollow NPC scaffolds and town expansion notes added.
- Mid-game Team Umbra confrontation (third Artifact fragment) script stub prepared.
- Next: overlay injection for gym, Route 7, and confrontation event; map headers for Nocturne Hollow; fifth gym / deeper forest planning.

## v0.9 — Eclipse Depths and Fifth Gym

**Status: early scaffolding (Eclipse Depths gym + Route 8 + late Umbra approach)**

- Fifth gym (Eclipse Depths / Ghost theme) leader data, party, and script stub added.
- Route 8 / Eclipse Descent encounter table scaffolded.
- Early Route 8 trainers and Umbra elite patrol JSON prepared.
- Eclipse Depths NPC scaffolds and town expansion notes added.
- Late-game Team Umbra confrontation (fourth Artifact fragment) script stub prepared.
- Next: overlay injection for gym, Route 8, and confrontation event; map headers for Eclipse Depths; Elite Four / Champion / Black Eclipse endgame planning.

## v1.0 — Asterra Release (Elite Four, Champion, Endgame)

**Status: early scaffolding (Elite Four + Champion + Victory Road + Black Eclipse endgame)**

- Complete regional storyline scaffolding.
- Elite Four (Aether Weaver, Shadow Stalker, Veil Walker, Core Guardian) parties, dialogues, and script stubs added.
- Champion Solara Veil data and transition to endgame.
- Victory Road / Eclipse Summit encounter table scaffolded.
- Final Umbra leader (Eclipse Sovereign) and Black Eclipse ritual interruption event stub.
- Post-game concepts outlined (rematches, residual Cycle legendaries, Eclipse Arena).
- Next: overlay injection for League Hall, Victory Road, and endgame event; map headers and warps; full balancing and pret CI verification; release candidate preparation.

## v1.1 — Post-Game Content and Residual Eclipse

**Status: early scaffolding (legendaries + rematches + Eclipse Arena + event stubs)**

- Residual Eclipse sites and legendary encounter tables (Celebi, Rayquaza, Darkrai, Giratina).
- Elite Four and all gym leader rematch teams with elevated levels and held items.
- Post-game unlock, legendary trigger, and Eclipse Arena entry script stubs.
- Side quest concepts for Umbra remnants and Lyra research expanded.
- Next: overlay injection for post-game flags and sites; map expansions; balancing; pret CI verification; complete game design readiness.

## v1.2 — Complete Game Design

**Status: design complete (full region plan + progression flags + consolidated scaffolding)**

- Full Asterra region map plan with all towns, routes, gyms, League, and post-game sites.
- Machine-readable map headers (`data/maps/asterra_map_headers.json`).
- Complete progression flag set and gate stubs (`patches/v1.2/complete_progression_flags.inc`).
- Consolidated design document covering entire game flow from starters to post-game.
- All prior encounter, trainer, and event scaffolds remain; ready for full pret overlay injection.
- Next: full map/script integration into pret/pokefirered, graphics assets, balancing, and release candidate ROM.

## v1.3 — Implementation Preparation

**Status: early scaffolding (pret stub tools + expanded map data + integration checklist)**

- Pret-compatible stub generator for encounters, trainers, and map events (`tools/generate_pret_stubs.py`).
- Expanded machine-readable map headers with connection and event stubs (`data/maps/asterra_map_headers_expanded.json`).
- Integration checklist and overlay notes for pret source injection.
- Documentation for the transition from design scaffolding to live ROM build.
- Next: inject generated stubs into pret/pokefirered, add graphics assets, balance levels, and produce first playable RC.

## v1.4 — Full Implementation and Playable RC

**Status: in progress (detailed event scripts + balancing data + graphics checklist + advanced generator)**

- Detailed key event script stubs for opening, gyms, Umbra confrontations, and endgame (`patches/v1.4/key_event_scripts.inc`).
- Level curve and balancing data (`data/balancing/level_curve.json`).
- Graphics assets checklist and placeholder notes (`docs/GRAPHICS_ASSETS.md`).
- Advanced full script generator tool (`tools/generate_full_scripts.py`).
- Next: integrate all into pret source, produce first full playable ROM, test progression, and finalize for release.

## v1.5 — ROM Integration and Release Candidate Prep

**Status: in progress (expanded scripts + progression flags + enhanced generators + build notes)**

- Expanded key event script stubs with flags, warps, and multi-event flow (`patches/v1.5/key_event_scripts_expanded.inc`).
- Machine-readable progression flag data (`data/progression/asterra_flags.json`).
- Enhanced full script generator producing fuller pret-compatible output.
- ROM integration documentation (`docs/V1.5_ROM_INTEGRATION.md`) outlining pret overlay steps and RC preparation.
- Next: apply overlays to pret/pokefirered, inject data, produce first playable GBA ROM via CI, and begin playtesting toward complete game.

## v1.6 — Playable ROM Integration

**Status: in progress (full story flow scripts + playtesting checklist + overlay stub)**

- Chained full story flow script stubs covering opening through post-game (`patches/v1.6/full_story_flow.inc`).
- Machine-readable playtesting checklist (`data/playtesting/progression_checklist.json`).
- Overlay application tool stub (`tools/apply_asterra_full_overlay.py`).
- Documentation for playable ROM path (`docs/V1.6_PLAYABLE_ROM.md`).
- Next: execute overlay on pret clone, produce RC .gba via CI, run full playtesting, and iterate to complete game.

## v1.7 — RC Polish and Assets

**Status: in progress (CI updates + expanded scripts + overlay polish + final integration docs)**

- CI workflow updated to trigger builds on v1.6 and v1.7 branches for continuous RC testing.
- Expanded full story flow scripts with additional gym, Umbra, and endgame event stubs.
- Improved overlay application tool with more concrete injection steps.
- Final polish documentation for graphics placeholders, balancing, and playtesting toward complete game.
- Next: full pret source injection, graphics asset integration, RC playtesting, and release.

## v1.8 — Playable Core

**Status: in progress (complete story scripts + functional overlay applicator + continuous CI)**

- Complete story flow script stubs for opening through Black Eclipse and post-game legendaries (`patches/v1.8/full_story_flow_complete.inc`).
- Playable overlay applicator that copies starters, generates encounter stubs, and injects scripts (`tools/apply_asterra_playable_overlay.py`).
- CI workflow expanded to include v1.8 branch for ongoing GBA builds.
- Documentation for playable core integration (`docs/V1.8_PLAYABLE_CORE.md`).
- Next: automated full data converters, map layout integration, graphics pipeline, balancing pass, and final playtesting toward complete game release.

## v1.9 — Automated Converters

**Status: in progress (full JSON-to-pret generators + enhanced overlay)**

- Automated data converter scanning all encounter and trainer JSON (`tools/generate_pret_data.py`).
- Enhanced playable overlay that generates complete stubs for all routes and injects map/story data (`tools/apply_asterra_playable_overlay.py`).
- Documentation for converter integration (`docs/V1.9_AUTOMATED_CONVERTERS.md`).
- Next: graphics pipeline, map blockmap generation, balancing applicator, and final playtesting toward complete game release.

## v2.0 — Graphics, Map Layouts, and Balancing

**Status: in progress (layout generator + balancing tool + graphics pipeline docs)**

- Map layout stub generator from headers (`tools/generate_map_layouts.py`).
- Balancing applicator using level curve (`tools/apply_balancing.py`).
- Graphics and map integration documentation (`docs/V2.0_GRAPHICS_MAPS.md`).
- CI updated for continuous builds on the v2.0 branch.
- Next: actual asset creation/conversion, full blockmap construction, event placement, final QA, and complete game ROM packaging.

## v2.1 — Asset Pipeline and Packaging

**Status: in progress (placeholder asset generator + ROM packaging stub + final docs)**

- Placeholder asset list generator (`tools/generate_placeholder_assets.py`) for sprites, tilesets, and UI.
- ROM packaging stub (`tools/package_asterra_rom.py`) to produce release candidate .gba with metadata.
- Asset pipeline documentation (`docs/V2.1_ASSET_PIPELINE.md`).
- CI updated for continuous builds on the v2.1 branch.
- Next: create and convert actual pixel assets, construct full blockmaps, place events, package and QA the complete game ROM.

## v2.2 — Map Layouts, Event Placement, and QA

**Status: in progress (blockmap samples + event coordinates + QA checklist)**

- Sample blockmap generator with tile grids for key maps (`tools/generate_map_blockmaps.py`).
- Machine-readable event placements for NPCs, trainers, and warps (`data/maps/event_placements.json`).
- Documentation for map construction and full QA path (`docs/V2.2_MAP_LAYOUTS_AND_QA.md`).
- CI updated for continuous builds on the v2.2 branch.
- Next: full pixel art assets, complete blockmaps for all maps, event injection, playtesting, and final release packaging of the complete game.

## v2.3 — Full Map Construction and Event Expansion

**Status: in progress (full-region blockmap generator + expanded event placements + integration docs)**

- Enhanced blockmap generator that produces sample tile grids for every map in `asterra_map_headers.json` (`tools/generate_map_blockmaps.py`).
- New event expansion tool generating NPC/trainer/warp coordinates for all maps (`tools/expand_event_placements.py`).
- Updated event placements with fuller coordinates for key story locations.
- Documentation for full map construction path (`docs/V2.3_FULL_MAP_CONSTRUCTION.md`).
- CI updated for continuous builds on the v2.3 branch.
- Next: actual tileset/sprite asset creation and gbagfx conversion, hand-tuned complete blockmaps with connections, full event injection, playtesting, and final complete game ROM packaging.

## v2.4 — Tileset Pipeline and Map Connections

**Status: in progress (tileset conversion notes + connection validator + pipeline docs)**

- Map connection validator checking bidirectional consistency across the full region graph (`tools/validate_map_connections.py`).
- Tileset pipeline generator producing gbagfx conversion notes and asset checklists for all map types (`tools/generate_tileset_pipeline.py`).
- Documentation for tileset pipeline and connection validation (`docs/V2.4_TILESET_PIPELINE_AND_CONNECTIONS.md`).
- CI updated for continuous builds on the v2.4 branch.
- Next: create and convert real pixel tilesets/sprites, hand-tune complete blockmaps with verified connections, full event/script injection, playtesting, and final complete game ROM packaging.
