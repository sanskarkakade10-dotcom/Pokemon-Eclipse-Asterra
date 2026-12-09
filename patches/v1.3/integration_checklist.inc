; v1.3 Integration Checklist for pret/pokefirered overlay
; Use as reference when injecting Asterra scaffolding into live source

; Phase 1: Opening and early game
; - Apply starter multi-gen menu (existing v0.2 tools)
; - Inject first Eclipse incident script and Route 1 entry
; - Wire Aster Haven map renames and NPC dialogues
; - Set FLAG_STARTER_CHOSEN and FLAG_FIRST_ECLIPSE_INCIDENT

; Phase 2: Gyms and mid-game
; - Inject all five gym scripts and badge logic
; - Wire Artifact fragment events (Umbra confrontations)
; - Connect Routes 1-8 with encounter tables and trainer parties
; - Set FLAG_BADGE_1 through FLAG_BADGE_5 and FLAG_ARTIFACT_1-4

; Phase 3: League and endgame
; - Inject Elite Four and Champion parties/scripts
; - Wire Victory Road / Eclipse Summit
; - Inject Black Eclipse endgame event
; - Set FLAG_ELITE_FOUR_DEFEATED, FLAG_IS_CHAMPION, FLAG_BLACK_ECLIPSE_AVERTED

; Phase 4: Post-game
; - Inject residual legendary encounters and triggers
; - Wire Eclipse Arena entry
; - Set rematch teams and FLAG_POSTGAME_UNLOCKED + catch flags

; Graphics and balancing (parallel)
; - Asterra tilesets and overworld sprites
; - Level curve validation (early 2-10, mid 20-40, late 50-70+)
; - Held items and Eclipse-themed moves on key teams

; Final
; - Full playthrough verification in mGBA / CI
; - Produce .bps or IPS patch for release candidate
