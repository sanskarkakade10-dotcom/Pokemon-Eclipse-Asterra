# Asterra Region — Official Map Alignment

Source art: **Asterra Region Pixel Map** (project asset).

## Labeled locations (from the map)

| Label on map | Role in game |
|---|---|
| **Aster Haven** | Starting town (SW coast). Lab, Gym 1, docks. |
| **Route 1** | Bridge path Aster Haven → Eclipse Haven. |
| **Verdant Forest** | Large western forest (pond, cave, waterfall). |
| **Eclipse Haven** | Second hub (south-center), major eclipse building, Gym 2. |
| **Central Highlands** | Mid-region cliff junction. |
| **Ancient Eclipse Ruins** | Central story dungeon + eclipse portal. |
| **Eastern Coast** | East town + lighthouse, Gym 3. |
| **Northern Mountains** | Snow range + caves toward League. |
| **Pokémon League** | NE plateau; Elite Four / Champion. |
| **Black Eclipse Zone** | NE dark island; final Umbra / eclipse climax. |

## Progression spine

```
Aster Haven
  → Route 1
  → Eclipse Haven
  → Verdant Forest / Central Highlands
  → Eastern Coast
  → Ancient Eclipse Ruins
  → Northern Mountains
  → Pokémon League
  → Black Eclipse Zone
```

## Naming changes vs older drafts

Older scaffold names that conflicted with this art were dropped or remapped:

- ~~Lumina Rest~~ → **Eclipse Haven** (next hub after Route 1)
- ~~Aether Vale / Nocturne Hollow / Eclipse Depths~~ → map labels (**Eastern Coast**, **Northern Mountains**, **Ancient Eclipse Ruins**, etc.)
- Route “Aster Path” display name → **Route 1** (as printed on the map)

## ROM status

The playable GBA still uses FireRed overworld geometry. String identity uses **Aster Haven** for Pallet. Full map injection (new layouts/warps matching this pixel map) is future work; design JSON is now the source of truth for that work.
