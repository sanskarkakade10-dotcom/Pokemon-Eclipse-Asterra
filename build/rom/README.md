# `build/rom` — CI-published GBA builds

This folder is **written by CI, not by hand**. Every successful `Build GBA` run on a pushed
branch (or a manual `workflow_dispatch`) copies its output here and commits it back to the
branch that triggered the run, so the playable ROM is always available straight from the repo
without digging through the Actions tab.

| File | What it is |
|---|---|
| `pokefirered.gba` | the built ROM (`make -j2` in a fresh `pret/pokefirered` clone with the Asterra overlay applied) |
| `pokefirered.gba.sha256` | checksum of the file above (`sha256sum -c pokefirered.gba.sha256`) |
| `BUILD_INFO.json` | provenance: source commit, pret commit, branch, run link, size, checksum, timestamp |

## Which commit built this ROM?

`BUILD_INFO.json` records `source_commit` (this repository) and `pret_commit`
(`pret/pokefirered` at clone time), plus a link to the exact workflow run. The commit that
wrote the files is also in history:

```bash
git log --oneline -1 -- build/rom/pokefirered.gba
```

## Verify and play

```bash
cd build/rom
sha256sum -c pokefirered.gba.sha256     # integrity
# then load pokefirered.gba in mGBA, or a browser emulator such as https://gba.44670.org/
```

## Notes

- The same file is also attached to each workflow run as the
  `Pokemon-Eclipse-Asterra-GBA-build` artifact (90-day retention), so `build/rom` is the
  durable copy while the artifact is the ephemeral one.
- **This is a ROM-hack build, not a Nintendo release.** It is produced from
  `pret/pokefirered` (a decompilation of Pokémon FireRed) plus the Asterra overlay, and it
  contains Nintendo-derived assets. `docs/RELEASE_PROCESS.md` still prefers patch/source
  distribution for public releases; this folder exists for convenience and testing.
- Any build that reproduces the published ROM checksum publishes nothing — the publish step exits
  early, so `BUILD_INFO.json` keeps the provenance of the build that actually produced these
  bytes and docs-only pushes never move the branch head. The publish commit carries `[skip ci]`,
  so it never queues another workflow run either.
- Do not edit these files manually. Local builds stay ignored by `.gitignore` (`*.gba`) and are
  only tracked under `build/rom/`.
