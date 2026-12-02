# BL3-12 dated watch triggers from scoped records (FDY-340), 2026-12-01 CT

**Outcome: built and used. Both remaining state briefs passed G1 and then parked at G2 with watch 2/5.
0 queued, 0 published.** Watch rose from 1 to 2 and thesis reached 4, but the panel's threshold is 3.
The panel's notes name exactly what the rows still lack (below).

## What was built

- **Moratorium expiry rows** (`compose.mjs moratoriumTrigger`), active or extended moratoria only:
  - an explicit end date in the recorded duration ("to August 27, 2027", "through approx. 2027-02-07"); the latest date wins, so extensions count;
  - else `duration_days` from the enactment date;
  - else a stated term ("Six calendar months", "Up to 1 year").

  The row names the place ("Gary (City) moratorium. Recorded duration: …") and prints the clause holding the date, windowed for long texts. At most 5 moratorium rows, soonest first. Terms that already ran out are dropped.
- **PUC docket calendar rows** (`pucCalendarTriggers`): `puc_dockets.hearing_date`, `comment_deadline` and `decision_due_date` are now fetched and carried on the item and in its text. Today the columns are **empty for every docket** (calendar sync never ran), so this path is wired but inert.
- **Evidence** (`evidence.mjs`): moratorium items carry `duration_days`, `duration_kind`, `enacted_status` and a "Recorded duration: …" sentence. Inventory editorial markers ("[VERIFY: …") are stripped.
- **Composer order**: the watch block is built before the Sources page and the method note, so a moratorium cited only in the watch table gets a Sources row and the CC-BY attribution. The renderer test caught the missing row.
- **G1 resolves PUC sources** (`review/run.mjs resolvePuc`): before this, any state brief citing a PUC docket failed G1 `source_unresolved` (Texas S5).
- **Fixes**:
  - `forwardEnd` rejects impossible ISO dates (ordinance number "2026-85-08" had printed as a watch date);
  - one watch row per record per date;
  - the states `--requeue` picks only the highest `next_version` per brief.

Tests: 453 passed, 1 skipped; typecheck clean. New: `src/tests/fdy-340-scoped-watch.test.ts`.

## Rows produced (composed 2026-12-01 ~20:30 CT, before staging)

| State | Watch rows | From scoped records |
|---|---|---|
| California | 7 | 5 moratoria (Hayward, Baldwin Park, Patterson, Tulare, Mendocino) |
| Indiana | 5 | 5 moratoria |
| Missouri | 7 | 5 moratoria |
| Tennessee | 5 | 5 moratoria |
| Texas | 3 | Hays County, Brownsville |

## Gates (measured 20:40 CT)

| State | Draft | G1 | G2 (thesis / evidence / watch) |
|---|---|---|---|
| Texas 0f7921e2 | v3, 10 pp, 22 src | PASS 02:37:07 UTC | FAIL 4/3/2, 3 factual → **PARKED** (02:38:31) |
| Missouri 1e0fbd73 | v4, 10 pp, 25 src | PASS 02:37:17 UTC | FAIL 4/3/2, 3 factual → **PARKED** (02:39:53) |

All five fallback states are now parked (CA, TN, TX, MO) or held at G1 with no watch rows (IN v3 was staged before this build, and with no requeue entry it has no path to v4).

## What the panel said is still missing

- **Show the end date.** Missouri: "five pauses lapse mid-December to late January in a table that hides it." The When column printed "Six months from Jun 16, 2026" to avoid printing a computed date. The panel wants the date. Recommended next: "Ends Dec 16, 2026 (six months from Jun 16, 2026)". First confirm on a staged draft that G1 treats the computed date as unverifiable (warning), not a mismatch (blocker).
- **Calendar sources beyond moratoria.** Texas wants the governor-elect's inauguration and the Docket 58481 and SLLIA deadlines. The PUC calendar columns exist but have never been populated; sync them (the `calendar_synced_at` column is null everywhere) and the docket rows flow automatically.
- **Factual edits** on both drafts concern Take wording that over-generalizes from one record ("several extensions", "development grounds"). This is model-writer precision, not watch.

## Production writes (UTC)

- `briefings_versions`: MO v4 02:34:15, TX v3 02:34:27 (job=lane-states).
- `briefing_reviews`: G1 PASS ×2 (02:37), G2 FAIL ×2 (02:38–02:39), both parked.
- States requeue: TX v3 and MO v4 entries parked. Live `briefings` untouched; `briefing_signoff` 0.
- At 20:40 CT: briefings 0 published / 67 draft / 400 planned / 225 retired; sign-off queue 59, 0 approved.

Manuscripts: `docs/ops/bl3-12-watch/*.md`. G2 reviewer JSON: `docs/ops/bl3-12-watch/reviews/g2.json`.

## Follow-up 2026-12-01 ~20:55 CT: computed end dates printed (panel ask)

- The When cell now prints the end date a term implies, plus what it rests on: "Ends Dec 16, 2026 (six months from Jun 16, 2026)"; "Ends by Feb 24, 2027 (up to 1 year from Feb 24, 2026)". Named end dates still print as "Through <date>".
- **G1 checks the arithmetic** (`g1.mjs checkComputedEnd`): it re-derives start plus term, and a wrong sum is a `computed_date_wrong` blocker. Only the end date is excluded from number matching; the term and the start date still have to match the source.
- **G1 matches ISO dates inside source text** against their spelled-out forms ("2027-02-07" ↔ "Feb 7, 2027"). Without this, a named end date printed from an ISO source failed `number_mismatch`.
- **Verified before commit:** the real G1 check, with the live resolver, ran on freshly composed drafts of all five states (nothing staged or written). Before the G1 change all five FAILED `number_mismatch` on the computed dates; after it, all five PASS.
- No live gate run: every fallback state is parked or held, so this applies to the next drafts the lane produces.

