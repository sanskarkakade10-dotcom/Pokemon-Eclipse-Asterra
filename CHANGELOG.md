# Changelog

## v0.1 — Foundation

- Created the Asterra / Pokémon Eclipse project identity.
- Established the core story premise: the Eclipse Cycle and Black Eclipse.
- Established protagonist, rival Nova, Professor Lyra and Team Umbra concepts.
- Preserved Bulbasaur, Charmander and Squirtle as the classic starter trio.
- Defined the multi-generation starter system as a major v0.2 feature.
- Defined the first-route prototype and Gen I–III encounter direction.
- Established repository structure and development rules.

## Planned / In-progress v0.2

- Implement the actual generation-based starter selection menu.
- Add starter-pool logic and rival counter-selection.
- Begin replacing the FireRed opening flow with Asterra-specific scripts.
- Overlay tools (`apply_v02_starter_integration.py` etc.) that patch pret/pokefirered during CI.
- Script templates for generation/starter choice, confirmation, and multi-gen rival parties.
- Dialogue flavor for Professor Lyra and Nova (see patches/v0.2/asterra_opening_dialogues.inc).
- Roadmap updated to reflect current progress on opening flow.
- First Eclipse incident plan and script templates (patches/v0.2/first_eclipse_incident_script.inc).
- Expanded post-lab dialogues and Route 1 encounter scaffolding.
- Eclipse + Route 1 overlay injection tool (`tools/patch_eclipse_incident.py`) and JSON encounter data added.
- Integration plan for lab-exit cutscene and Route 1 entry documented.
- Wild encounter generator tool (`tools/generate_wild_encounters.py`) added for converting JSON tables to pret stubs.
- Aster Haven town plan (`docs/V0.2_ASTER_HAVEN_PLAN.md`) and placeholder encounter data added.
- Roadmap and changelog updated for continued opening + first-area progress.
- v0.3 opening prep started: detailed Aster Haven expansion notes, early Route 2 scaffold, and next-milestone plan.
- Early Route 1 trainer data (`data/trainers/route1_early_trainers.json`) and Umbra foreshadow NPC dialogues added.
- Trainer stub generator tool (`tools/generate_trainers.py`) added.

## Planned / In-progress v0.3

- First gym (Aster Haven / Eclipse Grove) story beats, leader concept, and acceptance criteria documented.
- Team Umbra early introduction: grunt sighting trainer data, dialogue stubs, and ideology foreshadow expanded.
- Route 2 early trainer JSON added.
- Next-steps and roadmap updated to track gym and Umbra progress.
- Aster Haven Gym leader data (`data/trainers/aster_haven_gym.json`) and script stub added.
- Early Route 3 encounter scaffold (`data/encounters/route3_asterra.json`) prepared.
- Second town concept (Lumina Rest) documented in `docs/V0.4_SECOND_TOWN_CONCEPT.md`.

## Planned / In-progress v0.4

- Route 3 early trainer JSON (`data/trainers/route3_early_trainers.json`) added with levels 8–11 and Umbra/ruins foreshadow.
- Lumina Rest NPC dialogue scaffolds (`data/trainers/lumina_rest_npcs.json`).
- Gym badge award logic stub (`patches/v0.4/gym_badge_logic.inc`).
- Map event generator tool (`tools/generate_map_events.py`).
- Expansion docs for Lumina Rest + Route 3 integration.

## Planned / In-progress v0.5

- Umbra ruins event plan and script stub (`docs/V0.5_UMBRA_RUINS_AND_EVENT.md`, `patches/v0.5/first_umbra_event.inc`).
- Route 4 / Ruins Path encounter table (`data/encounters/route4_asterra.json`).
- Umbra grunt trainer JSON for the first major confrontation (`data/trainers/umbra_grunts_ruins.json`).
- Roadmap and changelog updated to track Eclipse Artifact thread and next regional expansion.

## Planned / In-progress v0.6

- Second gym (Lumina Rest) plan, leader data (`data/trainers/lumina_rest_gym.json`), and script stub (`patches/v0.6/lumina_gym_script.inc`).
- Route 5 / Aether Path encounter table (`data/encounters/route5_asterra.json`).
- Early Route 5 trainers and Umbra scout JSON (`data/trainers/route5_early_trainers.json`).
- Next town concept (Aether Vale) and regional expansion documented (`docs/V0.6_SECOND_GYM_AND_REGION.md`).
- Roadmap and changelog updated for continued mid-game scaffolding.

## Planned / In-progress v0.7

- Third gym (Aether Vale / Psychic) plan, leader data (`data/trainers/aether_vale_gym.json`), and script stub (`patches/v0.7/aether_gym_script.inc`).
- Route 6 / Shadow Path encounter table (`data/encounters/route6_asterra.json`).
- Early Route 6 trainers and Umbra patrol JSON (`data/trainers/route6_early_trainers.json`).
- Aether Vale NPC scaffolds (`data/trainers/aether_vale_npcs.json`).
- Mid-game expansion documented (`docs/V0.7_AETHER_VALE_AND_THIRD_GYM.md`) with Black Eclipse foreshadow and second Artifact fragment.
- Roadmap and changelog updated for continued regional progression.

## Planned / In-progress v0.8

- Fourth gym (Nocturne Hollow / Dark) plan, leader data (`data/trainers/nocturne_hollow_gym.json`), and script stub (`patches/v0.8/nocturne_gym_script.inc`).
- Route 7 / Shadow Forest Path encounter table (`data/encounters/route7_asterra.json`).
- Early Route 7 trainers and Umbra patrol JSON (`data/trainers/route7_early_trainers.json`).
- Nocturne Hollow NPC scaffolds (`data/trainers/nocturne_hollow_npcs.json`).
- Mid-game Umbra confrontation script stub (`patches/v0.8/umbra_midgame_confrontation.inc`) for third Artifact fragment.
- Expansion documented (`docs/V0.8_NOCTURNE_HOLLOW_AND_FOURTH_GYM.md`).
- Roadmap and changelog updated for continued regional progression toward Black Eclipse.

## Planned / In-progress v0.9

- Fifth gym (Eclipse Depths / Ghost) plan, leader data (`data/trainers/eclipse_depths_gym.json`), and script stub (`patches/v0.9/eclipse_depths_gym_script.inc`).
- Route 8 / Eclipse Descent encounter table (`data/encounters/route8_asterra.json`).
- Early Route 8 trainers and Umbra elite patrol JSON (`data/trainers/route8_early_trainers.json`).
- Eclipse Depths NPC scaffolds (`data/trainers/eclipse_depths_npcs.json`).
- Late-game Umbra confrontation script stub (`patches/v0.9/umbra_late_confrontation.inc`) for fourth Artifact fragment.
- Expansion documented (`docs/V0.9_ECLIPSE_DEPTHS_AND_FIFTH_GYM.md`).
- Roadmap and changelog updated for continued regional progression toward Black Eclipse endgame.

## Planned / In-progress v1.0

- Elite Four scaffolding: parties, dialogues, and script stubs for Aether Weaver (Psychic), Shadow Stalker (Dark), Veil Walker (Ghost), and Core Guardian (Steel).
- Champion Solara Veil data and post-battle transition to endgame.
- Victory Road / Eclipse Summit high-level encounter table (`data/encounters/victory_road_asterra.json`).
- Final Umbra leader (Eclipse Sovereign) and Black Eclipse endgame event stub (`patches/v1.0/black_eclipse_endgame.inc`).
- Expansion documented (`docs/V1.0_ELITE_FOUR_AND_ENDGAME.md`) including post-game concepts.
- Roadmap and changelog updated for complete regional storyline scaffolding.

## Planned / In-progress v1.1

- Post-game scaffolding: residual Eclipse sites, legendary encounters (Celebi, Rayquaza, Darkrai, Giratina), and Eclipse Arena concept.
- Elite Four and gym leader rematch teams with higher levels and items (`data/trainers/elite_four_rematches.json`, `data/trainers/gym_rematches.json`).
- Post-game event script stubs (`patches/v1.1/postgame_events.inc`) for unlocks, legendary triggers, and Arena entry.
- Expansion documented (`docs/V1.1_POSTGAME.md`).
- Roadmap and changelog updated for full post-game progression toward complete game design.

## Planned / In-progress v1.2

- Complete game design consolidation: full Asterra region map plan covering all towns, routes, gyms, League, and post-game sites.
- Machine-readable map headers added (`data/maps/asterra_map_headers.json`).
- Complete progression flag set and gate stubs (`patches/v1.2/complete_progression_flags.inc`).
- Comprehensive design document (`docs/V1.2_COMPLETE_GAME_DESIGN.md`) outlining entire flow from multi-gen starters to residual legendaries and Eclipse Arena.
- Roadmap and changelog updated; project design-complete and ready for pret integration and ROM release candidate.

## Planned / In-progress v1.3

- Implementation preparation phase: pret-compatible stub generator tool (`tools/generate_pret_stubs.py`) for encounters, trainers, and map events.
- Expanded map header data with connection details and event stubs (`data/maps/asterra_map_headers_expanded.json`).
- Integration checklist and overlay notes (`patches/v1.3/integration_checklist.inc`, `docs/V1.3_IMPLEMENTATION_PREP.md`).
- Roadmap and changelog updated; scaffolding ready for full pret/pokefirered source injection and graphics pipeline.

## Planned / In-progress v1.4

- Full implementation scaffolding: detailed key event script stubs covering opening sequence, gym battles, Umbra confrontations, and Black Eclipse endgame (`patches/v1.4/key_event_scripts.inc`).
- Level curve and balancing guidelines (`data/balancing/level_curve.json`) for wild encounters, trainers, and gym leaders.
- Graphics assets checklist with placeholder notes for sprites, tilesets, and UI (`docs/GRAPHICS_ASSETS.md`).
- Advanced full script generator (`tools/generate_full_scripts.py`) building on prior stub tools.
- Roadmap and changelog updated; project ready for pret source integration and first playable release candidate.

## Planned / In-progress v1.5

- ROM integration and RC prep: expanded key event scripts with flags/warps (`patches/v1.5/key_event_scripts_expanded.inc`).
- Machine-readable progression flags (`data/progression/asterra_flags.json`).
- Enhanced script generator and ROM build documentation (`docs/V1.5_ROM_INTEGRATION.md`).
- Roadmap updated; next steps focus on pret overlay application and first playable GBA ROM.

## Planned / In-progress v1.6

- Playable ROM integration: full story flow script stubs (`patches/v1.6/full_story_flow.inc`).
- Playtesting checklist (`data/playtesting/progression_checklist.json`).
- Overlay application stub (`tools/apply_asterra_full_overlay.py`).
- Documentation (`docs/V1.6_PLAYABLE_ROM.md`) and roadmap/changelog updated.
- Next: pret overlay execution and RC playtesting toward complete game.

## Planned / In-progress v1.7

- RC polish and assets: CI workflow expanded for v1.6/v1.7 continuous builds.
- Expanded story flow scripts and improved overlay tool.
- Final integration and polish documentation added.
- Roadmap and changelog updated for the last phase toward complete game.

## Planned / In-progress v1.8

- Playable core: complete story flow scripts for all major events (`patches/v1.8/full_story_flow_complete.inc`).
- Functional overlay applicator for starters, encounters, and scripts (`tools/apply_asterra_playable_overlay.py`).
- CI updated to build on v1.8 branch.
- Playable core documentation (`docs/V1.8_PLAYABLE_CORE.md`) and roadmap/changelog updated.
- Next: full data automation, graphics, map integration, and final release candidate.

## Planned / In-progress v1.9

- Automated converters: full JSON-to-pret data generator for all encounters and trainers (`tools/generate_pret_data.py`).
- Enhanced overlay applicator that runs the generator and injects complete data/scripts (`tools/apply_asterra_playable_overlay.py`).
- Documentation (`docs/V1.9_AUTOMATED_CONVERTERS.md`) and roadmap/changelog updated.
- Next: graphics pipeline, map layouts, balancing, and complete game release.

## Planned / In-progress v2.0

- Graphics, map layouts, and balancing: map layout stub generator (`tools/generate_map_layouts.py`).
- Balancing applicator tool (`tools/apply_balancing.py`) using level_curve.json.
- Documentation for graphics pipeline and map integration (`docs/V2.0_GRAPHICS_MAPS.md`).
- CI workflow expanded to include v2.0 branch.
- Roadmap and changelog updated; next phase focuses on actual asset creation, full blockmaps, and final complete game packaging.

## Planned / In-progress v2.1

- Asset pipeline and packaging: placeholder asset generator (`tools/generate_placeholder_assets.py`) listing required sprites, tilesets, and UI.
- ROM packaging stub (`tools/package_asterra_rom.py`) for producing release candidate .gba with metadata after pret build.
- Documentation (`docs/V2.1_ASSET_PIPELINE.md`) and CI updated for v2.1 branch.
- Roadmap and changelog updated; project advances into final asset creation, blockmap construction, and complete game packaging phase.

## Planned / In-progress v2.2

- Map layouts, event placement, and QA: sample blockmap generator (`tools/generate_map_blockmaps.py`) with tile grids for key maps.
- Machine-readable event placements (`data/maps/event_placements.json`) for NPCs, trainers, and warps.
- Documentation (`docs/V2.2_MAP_LAYOUTS_AND_QA.md`) and CI updated for v2.2 branch.
- Roadmap and changelog updated; project enters concrete map construction and full QA phase toward complete playable game.

## Planned / In-progress v2.3

- Full map construction: enhanced blockmap generator producing sample tile grids for every map from asterra_map_headers.json (`tools/generate_map_blockmaps.py`).
- Event expansion tool generating NPC/trainer/warp coordinates for all maps (`tools/expand_event_placements.py`).
- Updated event placements with fuller story-critical coordinates.
- Documentation (`docs/V2.3_FULL_MAP_CONSTRUCTION.md`) and CI updated for v2.3 branch.
- Roadmap and changelog updated; project advances into full-region map construction and event expansion toward complete playable game.

## Planned / In-progress v2.4

- Tileset pipeline and map connections: connection validator for bidirectional region graph consistency (`tools/validate_map_connections.py`).
- Tileset/gbagfx conversion pipeline generator and notes (`tools/generate_tileset_pipeline.py`).
- Documentation (`docs/V2.4_TILESET_PIPELINE_AND_CONNECTIONS.md`) and CI updated for v2.4 branch.
- Roadmap and changelog updated; project advances into asset conversion and connection-validation phase toward complete playable game.
