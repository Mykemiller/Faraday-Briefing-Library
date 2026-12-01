# FDY-566 (BL3-16): Profile so-what lead, dated Signals to watch, on-subject evidence

Written 2026-12-01 CT. Code change only; nothing ran against production.

## Why
BL3-12 Phase A (FDY-340, `docs/ops/bl3-12-baseline.md` on PR #53) failed G2 profile-light on 8 of 8 Profiles.
G2 scores `thesis_clear` and `what_to_watch_useful` on every tier, and the Profile composer emitted neither.

## What the generator now does (Profiles only)
| Done-when box | Change | Where |
|---|---|---|
| So-what lead | `## So what` opens the manuscript: the record date + publisher line, then one sentence from the densest dated Signal (most figures, then most sentences, ties newest). It prefers a sentence that names the subject. It becomes `hypothesis`. Deterministic: no model call (decision 1). | `compose.mjs` `densestSignal`, `composeProfile` |
| Signals to watch | `watchList(available, now, 4)`. Printed only when ≥ 2 dated rows exist; otherwise omitted and G1 raises `watch_empty` (warning) (decision 2). | `compose.mjs`, `g1.mjs` `checkWatchEmpty(parsed, push, tier)` |
| On-subject evidence | `buildPack` drops any item whose headline/title/summary doesn't name the subject (case-insensitive, whole word) (decision 3). Names: canonical name; approved `company_aliases` except tickers; institution `aliases`; the canonical name minus generic trailing words ("Marvell Technology" → "Marvell"). Dropped items are counted in `hygiene.off_subject` and in the method note. | `evidence.mjs` `subjectNames`, `subjectMatcher`, `namesSubject` |
| Hedges verbatim | When a source title has a hedge ("reportedly", "plans", "after 2032", …) that the printed sentence lacks, the title is printed instead (lead and What the record shows). A hedge-bearing headline is never clipped. | `compose.mjs` `hedgesIn`, `hedgeSafeSentence` |
| No Take / CTA / rating | Unchanged; asserted again in tests. | `bl3-16-profile-lead-watch.test.ts` |

Also: `ANTHROPIC_WORKSPACE_ID` → `anthropic-workspace-id` header in `llm.mjs`, `thesis.mjs` and `panel.mjs` (`anthropicClientOptions`).

## Fixture evidence (`npm run lanes:samples`, Profile samples only regenerated)
- ERCOT (institutions): lead and a 3-row watch block; 4 off-subject records dropped.
- CoreWeave (companies): lead; fewer than 2 forward-dated rows, so the block is omitted (`watch_empty`).
- Page counts read "unmeasured" in this environment because no Chromium page counter ran. Run a measured check before re-running BL3-12.

## Not done here
- The 8 requeued drafts (139cbdf4, a9713340, 11b1c96e, afe048bb, fc7ebab6, b0e924fa, 115da3ea, ebe89af5) were **not**
  regenerated. A second G2 FAIL parks them, so they should be regenerated only after this PR merges.
- SK hynix "Equipment supplier" is `companies.business_role` in the record (measured 2026-12-01; `company_type` is null). That is a data fix, not a generator fix.
