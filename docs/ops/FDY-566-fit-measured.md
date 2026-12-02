# FDY-566 follow-up: measured Profile fit and subject-first lead (2026-12-01 CT)

Stacked on PR #54 (`claude/fdy-566-profile-lead-watch`). PR #54 says it did not measure page fit, so
this follow-up measured it on the 8 requeued BL3-12 drafts: live evidence, the real Chromium page counter, and
deterministic composition (`BL3_REQUIRE_THESIS=0`). **Nothing was written:** it is an in-memory
`generate()` call with no lane run, no `briefings_versions` row and no review row.

## Before (PR #54 as is)

| Brief | Pages | Lead |
|---|---|---|
| Huawei 139cbdf4 | 2 | about NVIDIA ("NVIDIA's AI accelerator shipments to China declined 44% …") |
| IREN a9713340 | 2 | headline substituted: "IREN Delays Microsoft AI Sites, Plans $15B Capex [2026]." |
| Marvell 11b1c96e | **3** | "Photonics-based solutions, including Marvell Technology's …" |
| Nokia afe048bb | **3** | Nokia €1.5B AI/cloud orders |
| SK hynix fc7ebab6 | **3** | about Samsung ("Samsung achieves 80% HBM4 yield …"), the G2 edit verbatim |
| Tesla b0e924fa | 2 | about DensityAI, the G2 edit verbatim |
| Samsung 115da3ea | 2 | record operating profit |
| Morgan Stanley ebe89af5 | **3** | $800B financing forecast |

So 4 of 8 would fail G1 `pages_out_of_range`, and 3 leads repeat the G2 complaints they were meant to fix.

## After (this branch)

All 8 measure **2 pp**. Leads: Huawei LogicFolding · IREN 900 MW Wagga Wagga campus · Marvell–Lumentum
$115B deal · Nokia optical innovations · SK hynix to become Kioxia's largest shareholder · Tesla
Powercore · Samsung record profit · Morgan Stanley capex $946B → $1.77T. Only Marvell and SK hynix
carry a Signals to watch block (2 rows each). The other 6 records name fewer than 2 forward-dated
triggers, so the block is omitted and G1 warns `watch_empty`.

## Changes

1. `subjectLead()` ranks every on-subject sentence by where the name appears (sentence subject, then early
   in the sentence, then in passing), then by stated figures, then by date. It falls back to `densestSignal()`.
2. The lead's record is not repeated under Dated Signals. A watch row that restates the lead sentence is dropped.
3. Profile fit order: lead sentences, then sentences per entry, then watch rows (down to 2), then entries
   (down to 4, skipping caps above what the record can fill), then "What the record shows" (omitted), then the
   watch block (omitted). Profiles get 8 fit iterations instead of 6. The default budget is 6 entries
   (it was 8), plus `watch: 4`.
4. Signals to watch renders full width under the grid, not in the narrow Signals column.
5. `forwardMentions` reads `H1 2028` / `H2 2027` as half-year windows (it was reading the bare year).

## Not fixed (and why)

- **What to watch stays the open G2 risk.** 6 of 8 records have no 2 forward-dated triggers. The
  reviewers asked for triggers such as "next quarterly results", which the record does not date.
  Decision 2 says never pad. Re-running G2 now would likely fail those 6 on `what_to_watch_useful` and
  **park** them (second FAIL). Either a model writer (needs `ANTHROPIC_WORKSPACE_ID` / a scoped key) or
  a G2 profile-light rule for an empty watch is needed first. That is a product call.
- Tesla's lead keeps the record's own "launched on November 30, 2026". The reviewer called that a
  publication date. The sentence is the record's, and #54's date line labels it as the record date.
- SK hynix and others carry `business_role = Equipment supplier` (a data fix in `companies`).

## G2 empty-watch rule (measured 2026-12-01 20:52 CT)

Rule: a Profile whose **record** names fewer than 2 forward-dated events about its subject prints
`**No dated triggers.**` in its method note and no watch block; G2 then treats `what_to_watch_useful` as
not applicable (still scored and logged, never a blocker, excluded from `min_score`). A watch block cut only
for page fit has no marker and stays gated. Canon: `docs/ops/review-chain.md` §5.

In-memory regeneration of the 8 requeued drafts with this rule (nothing written):

| Profile | Pages | Watch block | Forward rows in record | G2 watch |
|---|---|---|---|---|
| Huawei | 2 | no | 1 | n/a |
| IREN | 2 | no | 1 | n/a |
| Marvell Technology | 2 | yes | 2 | gated |
| Nokia | 2 | no | 1 | n/a |
| SK hynix | 2 | yes | 4 | gated |
| Tesla | 2 | no | 0 | n/a |
| Samsung Electronics | 2 | no | 0 | n/a |
| Morgan Stanley | 2 | no (cut for fit) | 2 | **gated, no block: would fail** |

Morgan Stanley should be held out of the regeneration until it fits 2 pages with its watch block.
