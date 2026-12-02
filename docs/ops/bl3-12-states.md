# BL3-12 State Standard fallback (FDY-340), 2026-12-01 CT

**Outcome: 0 briefs reached the sign-off queue, and nothing was signed or published.** Myke set
`ANTHROPIC_WORKSPACE_ID`, and the key answered at 20:02 CT. Four of five states staged as v3, and three
passed G1. California and Tennessee went to G2: both failed on *what to watch* and are now **PARKED**.
Indiana is held at G1 PASS, because its draft has no watch rows. Missouri failed G1 on a composer
defect (now fixed) and is requeued at v4. Texas never staged: the thesis writer's verifier rejected all
nine passes. G3 was not reached.

## Gates (v3, measured 2026-12-01 20:22 CT)

| State | id8 | Draft | G1 | G2 (Jurisdiction panel) | Held / next |
|---|---|---|---|---|---|
| California | 0f132f75 | 10 pp, 18 src, 2 watch rows | PASS | FAIL 3/3/2, 2 factual → **PARKED** | n/a |
| Tennessee | 1a3ac7e1 | 10 pp, 20 src, 2 watch rows | PASS | FAIL 4/3/1, 1 factual → **PARKED** | n/a |
| Indiana | 262e7f05 | 10 pp, 18 src, **0 watch rows** | PASS | not run (held) | a G2 run would park it by construction |
| Missouri | 1e0fbd73 | 10 pp, 20 src | FAIL: glance row dropped "more than" from $6 billion | n/a | requeued at v4 (first G1 FAIL) |
| Texas | 0f7921e2 | not staged | n/a | n/a | 9 passes, all `no_thesis` (verifier rejections) |

G2 scores are thesis / evidence / watch. Against v2 (1/2/1 on all five), the model-written thesis and
Take raised thesis to 3–4 and evidence to 3. **Watch is now the only dimension failing**, as it is on
the Profiles (see `bl3-12-rerun.md`).

## Fixes made this run (code at the commit that adds this file)

- **`--requeue` on the states lane** (`scripts/lanes/run.mjs`): redrafts non-parked requeue entries at
  `next_version` without moving the id cursor (`getBriefsByIds` on both DB adapters). Tests in
  `src/tests/fdy-340-requeue-redraft.test.ts`.
- **Thesis writer** (`scripts/lanes/thesis.mjs`): the call no longer sends `temperature`, which
  Claude 5 rejects with a 400 (so every Standard draft was `no_thesis`). The entity check also
  strips possessives per word: "MISO's" matches "MISO", and "Kirksville's M-2" matches "Kirksville M-2".
- **On-subject ranking for state briefs** (`jurisdiction.mjs strongLocal`, `compose.mjs`): within a
  heading, items whose headline names the state (or its single-state grid), plus moratorium and PUC
  records, outrank items that only mention it in passing. The entry budget drops passing mentions
  first, and the watch list prefers strong rows when it has at least 2. Before this change the Texas
  draft carried an Oak Ridge (Tennessee) supercomputer and an optics supply deal, and omitted the
  governor-elect moratorium pledge, the TCEQ permit resumption and the PUCT large-load agreement.
- **At a glance keeps the qualifier** (`compose.mjs glanceRows`): the Figure column now prints "more
  than $6 billion", not "$6 billion". This is Missouri's G1 blocker; Texas's "474 GW" row had the same defect.
- **Review runner `--ids`** (`scripts/review/run.mjs`): restricts a gate to chosen briefs, so a
  draft that would park by construction is never sent.
- **G2 API panel** (`scripts/review/panel.mjs`): the Jurisdiction, Site & Build and Community &
  Policy presets named `hartford-nakamura`. The cast renamed that persona `hartford-caldwell` (Counsel,
  D13/D19; thoughtforge 3ad56ee), so every run of those presets errored before any review. Separately,
  structured outputs reject integer `minimum`/`maximum`, so `apiSchema()` strips them; scores are
  still clamped to 0–5 after parsing. Neither error wrote a review row (checked).

Tests: 422 passed, 1 skipped; typecheck clean.

## What blocks the states (and Profiles) at G2

The panel wants dated, jurisdiction-specific triggers: hearing dates, moratorium expiry, docket
calendars. The composer's watch list only surfaces sentences that state a future date, so
California's rows were an SB 253 Scope-3 year and a federal operator comparison, and Tennessee's were
a federal comparison and a transformer plant. The panel named triggers the record could support:
the Memphis moratorium clock, the Mountain City rezoning outcome, and the CAISO FERC docket date. Two
routes:

1. Derive watch rows from scoped records: moratorium enactment plus duration gives expiry; PUC docket
   comment deadlines; JW `forward_date`. Recommended: deterministic and citable.
2. Have the model propose watch rows, verified against cited items like the thesis.

Data fault the panel caught: the Jurisdiction Watch record for **Tennessee names PJM** as grid
operator. Tennessee is TVA (outside any RTO). The record field needs correcting at source.

## Production writes (UTC)

- `briefings_versions` +4 v3 drafts (kind=draft, job=lane-states): CA 02:12:03, IN 02:12:40,
  TN 02:14:43, MO 02:14:47.
- `briefing_reviews`: G1 CA PASS 02:17:06, TN PASS 02:17:15, MO FAIL 02:17:24, IN PASS 02:17:32;
  G2 CA FAIL 02:21:20, TN FAIL 02:22:18 (both parked).
- `briefing_lanes.cursor.requeue` (states): MO v3 G1 entry (next 4), CA and TN v3 G2 entries
  (parked). The id cursor is unchanged.
- `automation_health_log` one row per run. Live `briefings` rows untouched; `briefing_signoff` 0.

Counts at 20:22 CT: briefings 0 published / 67 draft / 400 planned / 225 retired; sign-off queue 57
rows, 0 approved.

Manuscripts: `docs/ops/bl3-12-states/*.md`. G2 reviewer JSON: `docs/ops/bl3-12-states/reviews/g2.json`.
