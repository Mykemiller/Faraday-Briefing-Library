# FDY-594 — Superseded versions showed as Ready; stuck G3 fact checks never surfaced

Run 2026-12-10, 15:00–15:20 UTC. Supabase project `ycadmmngkdhvpcsrcuaq`.

## What was wrong

Publish in the Director Room failed with *"The version you read is no longer the version in the library."*

- `v_bl_director_queue.director_state` was `ready` whenever the row's latest G3 was PASS. It never compared
  `bl4_briefs.version` with the live `briefings.version`.
- All 14 `ready` rows were v1 rows whose briefing was already at v2. `bl_director_publish` refused each one
  with `version_mismatch`. That guard is correct and is unchanged.
- The v2 rows showed "fact check running". That was not a state anyone wrote: `briefing_reviews.result` only
  admitted PASS or FAIL, and `v_bl4_signoff_queue` shows `running` whenever no G3 row exists. **No G3 row
  had ever been written for any v2 brief.** G3 is a session following `docs/bl4/xcheck-runner.md`. There was
  no automated runner and no queue.

## What changed

| Migration (remote version) | Change |
|---|---|
| `20261210150705_fdy594_director_superseded` | Only the `director_state` expression. `superseded` when version < live_version. `ready` needs G3 PASS **and** version = live_version. New: `not_in_library` (PASS but no live row at that version) and `fact_check_error` (G3 ERROR). Every column is unchanged. |
| `20261210151143_fdy594_g3_watchdog` | `briefing_reviews` result check allows `ERROR` for G3 only. New `bl4_g3_watchdog` ledger (RLS on, service_role only), work list `v_bl4_g3_pending`, `bl4_g3_watchdog_tick()`, and pg_cron job `bl4-g3-watchdog` (`*/15`). |

`20261203052143_bl4_10_subject_columns.sql` (merged, not applied) was updated so it accepts the new view md5
and carries the new `director_state` when it is applied.

**Watchdog rule.** A current queue row (not superseded, not published) with no G3 verdict is re-queued once
after 60 minutes, measured from `bl4_briefs.created_at` because no G3 row exists to date it from. It then
moves to the top of `v_bl4_g3_pending`. If there is still no verdict 60 minutes after the re-queue, the
watchdog writes a G3-XCHECK row: result `ERROR`, reviewer `bl4-g3-watchdog`, one `g3_stuck` blocker. That
row shows as `fact_check_error`. A later real PASS or FAIL replaces it, and the ledger row is marked
`resolved_at`.

**UI.** Superseded rows have no Publish button. They show "Superseded by vN — open vN", linked to the live
version's bl4 row, and move to their own "Superseded" tab. The "Awaiting sign-off" list leaves them out.

## Director queue, before and after

| state | before | after the view fix | after G3 |
|---|---|---|---|
| ready | 14 (all off the live version) | 0 | 12 |
| superseded | — | 41 | 41 |
| fact_check_failed | 7 (all off the live version) | 0 (now superseded) | 2 |
| awaiting_fact_check | 91 | 71 | 57 |

After the fix, 0 rows are `ready` with version ≠ live_version. The migration's own gate asserts this.

## G3 run on the v2 briefs (14 rows, 10 companies)

Run per `docs/bl4/xcheck-runner.md`, by sessions that did not write the specs. Every source host was blocked by
the agent proxy, so every verdict comes from the stored `artifacts` copy (`text_from = artifact_copy`).
Findings for each brief are under `g3/<bl4_brief_id>/`.

| Company | bl4_brief_id | SRC claims | Result | director_state |
|---|---|---|---|---|
| Alphabet | 3502abbf-05d2-4c30-ba4d-5121b6a0dd5b | 2 | PASS | ready |
| Alphabet | 93343415-103a-40e9-8292-54126ea16b04 | 2 | PASS | ready |
| AMD | 692ac8d5-67ed-43f0-bdf5-5024317eb07b | 0 | PASS | ready |
| AMD | 6bcca70e-1760-45bb-952c-6cd046f7a826 | 1 | PASS | ready |
| Broadcom | 4cb16590-9030-4963-bb07-2802755f9934 | 3 | PASS | ready |
| CoreWeave | 7194a913-c709-4160-8f4d-36c1e6e67b14 | 4 | **FAIL** (1 differs) | fact_check_failed |
| Corning | bdb19837-0b81-49a0-b3df-52877c233f02 | 0 | PASS | ready |
| Corning | c17883e9-da94-4856-8ff5-ad499e8b1134 | 0 | PASS | ready |
| Intel | 2890c01f-b644-42f5-b7f7-85eea030631e | 0 | PASS | ready |
| Microsoft | b1f05f98-6731-42f2-8fd4-99fd84bd333b | 4 | PASS | ready |
| NVIDIA | 29bfe27d-2b8a-48cb-b4cc-c45794d77fb2 | 0 | PASS | ready |
| NVIDIA | 8aa36df1-9d77-441d-a011-47f3341de76f | 0 | PASS | ready |
| Samsung | 9bfe0615-e442-4c08-82d3-2a436113c6ab | 2 | PASS | ready |
| Vertiv | a820c567-6da0-4ed2-8b45-0206baa1f228 | 4 | **FAIL** (1 not_found) | fact_check_failed |

- **CoreWeave**: the briefing says Microsoft's slipped-delivery disclosure was "partly the trigger" of the
  30 October sell-off. The source (S15) only calls Microsoft's results "a concrete example" of the timing
  under scrutiny, so the briefing claims a cause the source does not. The `differs` verdict returned
  CoreWeave to the daily batch for one regeneration (`bl4_company_queue.status = 'queued'`).
- **Vertiv**: the stored copy of S21 supports the medium-voltage UPS but not Vertiv's move into "onsite
  power". To clear it, re-cite that clause to the UIG acquisition sources or read the full S21 page.
  `not_found` does not trigger regeneration.
- Five briefs cite no SRC-tier source, so they had no SRC-only claims and pass by rule. That includes
  Intel v2 and both NVIDIA v2 briefs.

## Intel v2 publish check

`bl_director_publish('2890c01f-…', <owner>, 'PUBLISH')` ran inside a transaction that rolled itself back. It returned
`{"ok":true,"published":true,"version":2,"promoted":false,…}`, and the row read `published`. Afterwards
the briefing was still `planned`, v2, with no sign-off and no action row. The rollback held. **The real
publish is a reviewer's click in the Director Room** (FDY-579: no runner calls `bl_director_publish`).

## Watchdog test (rolled back)

The first tick re-queued 57 rows. A second immediate tick re-queued 0, so it is idempotent. With the
re-queue time backdated 2 hours, the next tick wrote 57 ERROR rows, and a sample row showed
`fact_check_error` with the `g3_stuck` blocker. Nothing persisted. **Not yet verified: the resolve step** (a later PASS replacing the ERROR). Inside one transaction `now()` is constant, so a test PASS ties with the ERROR timestamp. The re-test with backdated timestamps was held at the Supabase connector's confirmation prompt, which got no answer. The live cron makes its first real
re-queue at the next quarter hour. Unless G3 runs for them first, those 57 rows get their ERROR verdict
about 60 minutes later.
