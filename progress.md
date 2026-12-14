# Build Verification Progress — Pokémon Eclipse: Asterra

| Field | Value |
|---|---|
| Branch | `arena/57060de9-pokemon-eclipse-asterra` |
| Base | `8d5827e` (v6.6, from `v4.0-third-gym-script-injection`) |
| Verified commits | `66c20ce` (v6.7 — build repair) · `30e0a92` (v6.8 — ROM publication) · `4402020` (publish policy: only on ROM change, skip marker) |
| Pull request | [#9](https://github.com/sanskarkakade10-dotcom/Pokemon-Eclipse-Asterra/pull/9) (OPEN, MERGEABLE) |
| Workflow | `Build GBA` (`.github/workflows/build-gba.yml`) |
| Last updated | 2026-12-14 08:00 UTC |
| Status | **Green and shipped** — pipeline verified, and the built ROM is published in `build/rom/` (reproducible across rebuilds) |

This file is a running record. Each step below was executed, its output captured, and the
conclusion recorded before moving on. Decisions are logged in [§5](#5-decision-log) with the
evidence that justifies them.

---

## 1. Goal

1. Explain why **every** build on the source branch failed.
2. Repair the pipeline.
3. **Test the build** — prove the repaired pipeline produces a GBA artifact.
4. Record the work so the next person can follow it.

The diagnosis and repair were completed and merged into this branch in commit `66c20ce`
(see PR #9). This document covers the **verification and test pass** of that commit.

---

## 2. Baseline — where we started

| Evidence | Result |
|---|---|
| Failed runs on `v4.0-third-gym-script-injection` (last 50 queried) | **50 / 50 failures** |
| Latest pre-fix run | `49179860734` on `8d5827e` — failure |
| Failing step | **`Validate map headers (data-driven design)`** |
| Steps after it (`Verify overlay`, `Build GBA image`, `Verify GBA artifact`, `Upload`) | **skipped** — `make` never ran |

Pre-fix job `151289902906` step conclusions (verbatim from the Actions API):

```
6  Apply Asterra real pret overlay (v4.5 full implementation)   success
7  Validate map headers (data-driven design)                    FAILURE   <-- died here
8  Verify overlay implemented game data                         skipped
9  Build Asterra GBA image                                      skipped
10 Verify GBA artifact                                          skipped
11 Upload GBA build artifact                                    skipped
```

Two independent defects, both hit *before* compilation:

1. **CI asserted a retired data schema.** The step required `starting_map` and `maps` as a
   **dict**; the canonical v2.3 file stores `maps` as a **list** of 40 entries. → assertion error.
2. **The overlay was a silent no-op *and* would have broken the compile.** It `sed`-renamed
   `MAPSEC_*` constants in `include/constants/region_map_sections.h` — a header pret only
   **generates during the build**. Before the build the file does not exist (every edit
   skipped → vanilla tree); after it exists, renaming the constants breaks every C reference.

---

## 3. Test strategy — how the build gets tested here

### 3.1 Capability probe of this sandbox

| Capability | Result | Consequence |
|---|---|---|
| `make`, `gcc`, `g++`, `python3`, `git` | present | host tools / jsonproc usable |
| `arm-none-eabi-{as,ld,objcopy,gcc}` | **missing** | full ROM link impossible locally |
| `libpng` dev headers | **missing** (`png.h` absent) | pret's `gbagfx` cannot build locally |
| root / sudo | **available** (`uid=0` via `sudo -n`) | package install *would* be possible |
| `apt` / Debian mirrors | **unreachable** (`Connection failed` to `deb.debian.org`) | cannot install the toolchain |
| `objects.githubusercontent.com` (GitHub release assets) | **unreachable** (curl `000`) | cannot fetch a prebuilt toolchain |
| `github.com` | reachable (`HTTP 200`) | source clones work (pret, agbcc) |
| Hardware | 2 vCPU / 3 GB RAM | source-building binutils + libpng is slow/risky |

### 3.2 Decision

> **D1 — the GitHub Actions job is the build oracle; the sandbox verifies everything that does
> not need an ARM toolchain.** Building binutils + libpng + zlib from source on 2 cores was
> considered and rejected: it is slow, cannot be fetched from the allowlisted hosts, and adds
> no fidelity over the project's own build path.
>
> **D2 — local checks must cover every failure mode that is not "the ARM linker ran".**
> That means: overlay semantics, data integrity, generated-header validity, symbol resolution,
> and the CI step scripts themselves — all executed verbatim.

This gives a layered test: **local (data/code generation) → CI steps run verbatim → real CI build**.

---

## 4. Verification log

Each check has an ID, the action taken, and the observed result. Everything below was run on a
**fresh** `pret/pokefirered` clone (`ce6406d`, 2026-10-20, 9 857 files) — the same HEAD CI clones.

### Step 1 — Apply the overlay to a clean pret tree

```bash
git clone --depth 1 https://github.com/pret/pokefirered.git /tmp/v67/pret
./tools/apply_asterra_overlay.sh --pret /tmp/v67/pret
```

| ID | Check | Result |
|---|---|---|
| V1 | Overlay completes | **PASS** — exit 0, 16 sections renamed, 5 symbols synced, 3 encounter tables, headers installed, 2 text files patched |
| V2 | Map-section data integrity | **PASS** — 197 sections, 197 unique ids, all expected renames present, `MAPSEC_*` ids untouched |
| V3 | `region_map.c` symbol sync | **PASS** — 5/5 new symbols referenced once, **0** stale old symbols |
| V4 | Wild encounter tables | **PASS** — Route 1 / Route 2 / Viridian Forest × (FireRed + LeafGreen): 12 slots each, rate 21, Route 1 contains Oddish + Bellsprout |
| V5 | Installed extras | **PASS** — `include/asterra/{starter_sets.h,rival_logic.h}`, `data/maps/asterra/asterra_map_headers.json` (9 430 B) |

### Step 2 — Idempotency and failure behaviour

| ID | Check | Result |
|---|---|---|
| V6 | Second application must not change anything | **PASS** — re-applied to a copy, `diff -r` = **0 lines** |
| V10 | Missing pret tree must fail loudly, not skip | **PASS** — exit **1** with `error: pret/pokefirered tree not found at …` |

> **D3 — keep the overlay fail-fast.** The v6.6 script swallowed missing inputs (`|| true`), which
> is exactly how the no-op regression reached `main`. Missing pret files are now a hard error.

### Step 3 — Regenerate the data headers pret compiles (host tools only)

```bash
make -C tools/jsonproc          # host g++ build
jsonproc src/data/region_map/region_map_sections.json  …strings.json.txt   /tmp/v67/strings.h
jsonproc src/data/region_map/region_map_sections.json  …entries.json.txt   /tmp/v67/entries.h
jsonproc src/data/region_map/region_map_sections.json  …constants.json.txt /tmp/v67/constants.h
jsonproc src/data/wild_encounters.json                 wild_encounters.json.txt /tmp/v67/wild.h
```

| ID | Check | Result |
|---|---|---|
| V7a | All four templates generate | **PASS** — 119 / 345 / 221 / 10 112 lines |
| V7b | Duplicate `sMapsecName_*` definitions | **PASS** — 109 symbols, **0 duplicates** |
| V7c | Dangling references from `src/`, `asm/`, `data/` | **PASS** — 20 references, **0 dangling**; all `_Clone` refs resolve |
| V7d | Injected species exist in `species.h` | **PASS** — 130 species used, **0 unknown** |
| V7e | Encounter table shape | **PASS** — 12 slots per table (pret's jsonproc is slot-count sensitive) |

> **D4 — this is the meaningful local proxy for `gcc`.** jsonproc is exactly what turns the
> overlay's JSON edits into C, so duplicate-symbol and dangling-reference errors — the realistic
> compile risk of a display-name rename — are caught without an ARM toolchain.

### Step 4 — Execute the workflow's own steps, verbatim

The `build/pokefirered` path was reproduced with a symlink to the test clone so the scripts ran
**unmodified** (no path rewriting):

```bash
mkdir -p build && ln -s /tmp/v67/pret build/pokefirered
# scripts extracted from the YAML and run with bash -e
```

| ID | Check | Result |
|---|---|---|
| V8 | `Validate map headers (data-driven design)` | **PASS** — `Map headers OK: 40 maps, starting MAP_ASTER_HAVEN, v2.3` |
| V9 | `Verify overlay implemented game data` | **PASS** — all 9 greps/files + the new symbol-sync assertion |

> **D5 — no path rewriting.** Fidelity matters here: the previous build failed *inside* these
> scripts, so they were run as written rather than paraphrased.

### Step 5 — Authoritative CI build

| Run | Trigger | Commit | Result |
|---|---|---|---|
| `49232559714` | push (`arena/**`) | `66c20ce` | **success** |
| `49232582809` | pull_request → #9 | `66c20ce` | **success** |
| `49233660388` | **workflow_dispatch** (this test pass) | `66c20ce` | **success** |

Job `151463266964` (dispatch) — per-step timings, all 13 steps green:

| # | Step | Result | Time |
|---|---|---|---|
| 3 | Install GBA build dependencies | success | 8 s |
| 4 | Fetch FireRed decompilation build base | success | 2 s |
| 5 | Build agbcc | success | 32 s |
| 6 | Apply Asterra pret overlay (v6.7) | success | <1 s |
| 7 | Validate map headers | success | <1 s |
| 8 | Verify overlay implemented game data | success | <1 s |
| 9 | **Build Asterra GBA image (`make -j2`)** | **success** | **35 s** |
| 10 | Verify GBA artifact (`file` + size > 0) | success | <1 s |
| 11 | Upload GBA build artifact | success | 3 s |

Artifact: **`Pokemon-Eclipse-Asterra-GBA-build` — 5.13 MB, not expired**; total job time 1 m 28 s.

### Step 6 — Publish the built ROM into `build/rom` (v6.8)

**Why this exists.** The ROM previously lived only as a workflow artifact. This sandbox cannot
download artifacts: `gh run download` fails on `productionresultssa19.blob.core.windows.net`
(blocked host), so neither I nor a visitor could get the ROM out of the repo. A build the user
cannot reach is not a delivered build.

**What was added.** A final workflow step, `Publish ROM into build/rom (tracked in repo)`, which
on `push` / `workflow_dispatch` writes `pokefirered.gba`, `pokefirered.gba.sha256` and
`BUILD_INFO.json` into `build/rom/` and commits them as `github-actions[bot]` to the triggering
branch (one rebase + retry if the push raced). Pull-request runs only build and upload the
artifact. `.gitignore` keeps ignoring `*.gba` everywhere except the intentionally tracked
`build/rom/pokefirered.gba`.

**Verification**

| ID | Check | Result |
|---|---|---|
| V11 | Publish step simulated locally (scratch repo + bare remote, 4 scenarios) | **PASS** — fresh publish commits; same ROM + same commit **skips**; same ROM on a **new commit also skips** (docs pushes no longer move the head); a changed ROM re-publishes and `sha256sum -c` validates |
| V12 | Real CI publish | **PASS** — bot commit `e618721`: `build/rom/pokefirered.gba` = **16 777 216 B**, `BUILD_INFO.json` records source `30e0a92`, pret `ce6406d`, run `49236616304` |
| V13 | The bytes really are a GBA ROM | **PASS** — Nintendo logo bytes `24ffae51`, title `POKEMON FIRE`, game code `BPRE`, maker `01`, fixed byte `0x96`, ARM branch at 0x0000 |
| V14 | Checksums agree | **PASS** — sha256 of the committed blob == `BUILD_INFO.sha256` == `build/rom/pokefirered.gba.sha256` (`d2886003…5fbc17`) |
| V15 | PR runs must not publish | **PASS** — run `49236622582` (PR #9): build/verify/upload `success`, publish step **`skipped`** |
| V16 | Rebuilds must not churn history | **PASS** — a second independent build (`workflow_dispatch`, run `49236978111`) produced the **same sha256**, the **same git blob** `3f5eb76b2685`, and that 16 MB object is stored **once** (5.58 MiB loose). Under the V11 rule the second build now publishes nothing at all |
| V17 | Publish commits must not queue runs | **PASS (by construction + simulated)** — the commit message ends with `[skip ci]`, which GitHub ignores for `push`/`pull_request`. Needed because bot pushes had queued three `pull_request` runs stuck in `action_required` (`49236874989`, `49237284291`, `49237673916`) |

> **Reproducibility is the load-bearing fact here.** Two independent CI runs produced a
> byte-identical ROM, which is what makes "publish only when the ROM changes" meaningful: a rebuild,
> a re-run, or a docs push leaves `build/rom` untouched, and the branch head stays on the commit
> that CI actually tested.

Artifact for the same run remains available separately: `Pokemon-Eclipse-Asterra-GBA-build`
(5.13 MB zipped, 90-day retention).

---

## 5. Decision log

| # | Decision | Alternatives considered | Why | Verified by |
|---|---|---|---|---|
| D1 | Treat CI as the build oracle; verify data pipeline locally | Build ARM binutils + libpng from source in the sandbox | Mirrors unreachable, no prebuilt toolchain on allowlisted hosts, 2 cores; adds no fidelity over the real build path | §3.1 probe table, §4 Step 5 |
| D2 | Run the CI step scripts verbatim, not paraphrased | Re-implement the checks by hand | The failure was *inside* these scripts | V8, V9 |
| D3 | Overlay fails fast on missing pret files | Keep `\|\| true` guards | Silent skips caused the v6.6 no-op regression | V10, V6 |
| D4 | Use `jsonproc` output as the compile proxy | Trust the JSON edits and wait for CI | Duplicate/dangling symbol errors are the real compile risk of display-name renames | V7a–V7e |
| D5 | Symlink `build/pokefirered` instead of rewriting paths | `sed` the paths in the extracted scripts | Keeps the exact CI command text under test | V8, V9 |
| D6 | Keep `make -j2` and the existing toolchain install in CI | Add caching / change parallelism | Neither was implicated in the failures; changing them would invalidate the comparison with the green historical builds | Step 5 (35 s build) |
| D7 | Leave PR #9 **open**, unmerged | Merge on green | The request was to reproduce and repair the build, not to land the content; merging is the maintainer's call | PR #9 state = OPEN, MERGEABLE |
| D8 | Rename display names only, never `MAPSEC_*` ids | Rename the generated constants too | Ids are referenced across C/assembly; renaming them is a guaranteed link/compile break | V2, V3, V7c |
| D9 | Track runs by **code commit**, not by every docs commit | Append a row for each new run of this file | Each edit of this file queues another identical run, so the table could never be complete; `66c20ce` is the commit whose content the pipeline delivers | §4 Step 5, §6.4 |
| D10 | Publish the ROM **from CI** into the repo | Commit it locally; link the Actions artifact only | Artifact bytes are unreachable from this environment, and a ROM nobody can download is not delivered | V12, `gh run download` failure, §3.1 |
| D11 | Track exactly one path (`build/rom/pokefirered.gba`) via a `.gitignore` negation | Un-ignore all `*.gba`, or delete the ignore rule | Keeps stray/local ROMs and pret's own `build/pokefirered/pokefirered.gba` untracked while making the published ROM reachable | V12, `git check-ignore` matrix |
| D12 | Idempotent publication: same ROM + same source commit ⇒ no commit; same ROM on a new commit ⇒ reuse the blob | Commit on every run | Prevents empty churn and unbounded history growth; verified reproducible, so the blob is genuinely shared | V11, V16 |
| D13 | Publish **only when the ROM bytes change**, and mark publish commits `[skip ci]` | Commit `BUILD_INFO.json` on every source commit | Bot pushes were queuing `pull_request` runs that land in `action_required` (approval-gated for `github-actions[bot]`), so PR #9's head showed no checks. Skipping the no-op publish keeps the head on the tested commit, and `[skip ci]` stops the publish commit from queuing anything | V11 (S3), V17 |

---

## 6. Known limits of this verification

1. **CI logs are not readable from this sandbox** — GitHub serves them from
   `results-receiver.actions.githubusercontent.com` / `*.blob.core.windows.net`, which the
   sandbox network blocks. Verification therefore uses **step conclusions, annotations, and the
   artifact metadata API** instead of raw logs.
2. **The Actions artifact still cannot be downloaded here** (same blocked host). This no longer
   blocks anything: since v6.8 the same bytes are committed to `build/rom/`, and they were
   verified from git (size, sha256, GBA header) rather than from the artifact zip.
3. **No emulator run.** Booting the ROM in mGBA is a manual step on a machine with an emulator
   (see `docs/RELEASE_PROCESS.md`); it is not part of CI and was not attempted here.
4. **Docs-only commits rebuild the workflow** (`arena/**` is a push trigger). That is intentional
   so session branches always show a status, but it means the commit adding this file also queued
   a `Build GBA` run. Per **D9**, runs are tracked against code commits (`66c20ce`, `30e0a92`), not
   against each edit of this document.
5. **The ROM is now part of the repository** (~5.6 MiB compressed, stored once thanks to D12).
   That is a deliberate trade-off: reachable builds and full provenance in exchange for repo size,
   and the ROM is a ROM-hack build containing Nintendo-derived assets. `docs/RELEASE_PROCESS.md`
   still prefers patch/source distribution for public releases.
6. **Three historical runs stay in `action_required`** (`49236874989`, `49237284291`,
   `49237673916`) — superseded bot-push runs from before D13. They cannot be cancelled
   (`Cannot cancel a workflow run that is completed`) and only affect older SHAs, not the head.
7. **A commit message that literally quotes the skip marker suppresses its own build.** The commit
   that introduced D13 described the marker in its subject line and queued **zero** runs
   (`2895e96`, confirmed via `actions/runs?head_sha=…` → `total_count: 0`). The message was
   reworded ("skip marker") and force-pushed. Keep the literal token out of commit subjects; it is
   harmless inside files.

---

## 7. Open items / next steps

- [ ] Human review + merge of PR #9 (build is green and `mergeable`).
- [ ] Add a lightweight CI job that runs the local checks from §4 Step 3 (`jsonproc` headers +
      duplicate/dangling symbol assertions) so a data regression fails in seconds, not minutes.
- [ ] Validate `tools/inject_trainers_into_pret.py` against an expanded-dex base before wiring it
      back into the overlay (it currently emits species such as `SPECIES_UMBREON` that the Gen-1
      base does not have).
- [ ] Wire the scripted map/blockmap generators (`tools/fix_map_connections.py` and friends expect
      a dict keyed by map id, while the v2.3 file stores a list) — pre-existing inconsistency,
      out of scope for this repair.
- [ ] Emulator smoke test of the produced `.gba` on a workstation
      (`build/rom/pokefirered.gba`, verify with `sha256sum -c` first).
- [ ] If the ROM ever stops being reproducible, history will grow by ~5.6 MiB per build — the
      publish step would then need a "keep only the latest" policy (or a `--amend` push).

---

### Change history of this document

| Date (UTC) | Author | Change |
|---|---|---|
| 2026-12-14 | Arena agent | Created: baseline, strategy, local verification V1–V10, CI build test, decision log |
| 2026-12-14 | Arena agent | Added Step 6 (ROM publication to `build/rom`), checks V11–V16, decisions D10–D12, updated limits and open items |
| 2026-12-14 | Arena agent | Publication refined: publish only when the ROM changes (`[skip ci]` publish commits), check V17, decision D13, limit 6 |
