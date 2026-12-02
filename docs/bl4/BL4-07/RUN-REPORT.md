# BL4-07 (FDY-575) run report — 2 December 2026

Myke's review flow (2 Dec 14:51 CT) is built and live. Briefings enter `v_bl4_signoff_queue` as soon as
they land with G1 PASS. The fact checker ran in parallel on every pilot briefing that had a spec, and its
findings are on each briefing's verification card. Nothing was signed and nothing was published.

## Production changes (UTC)

| Time | Change |
|---|---|
| 21:07 | Migration `bl4_07_review_queue` applied (version `20261202210708`). Additive: `bl4_briefs.card_html`, `card_built_at`; `briefing_reviews.bl4_brief_id`; `briefing_signoff.bl4_brief_id` (unique when set); view `v_bl4_signoff_queue`; functions `bl4_sign_brief`, `bl4_sign_batch` (service_role only). |
| 21:09 | Corning template loaded as Corning's briefing: `bl4_briefs` `3a94fe3e-4f85-49c8-9127-f4b9c02fdd9e` (spec = `src/tests/fixtures/bl4/corning-template.spec.json` plus `"source": "template, reviewed by Myke"`, canonical md5 identical to the fixture; `g1_result = 'TEMPLATE'`; `html` null, the reviewed page is `docs/bl4/template/corning-optical.index.html`). Its `briefings` row `6d282165-…` was created (status `planned`, tier `standard`), exactly as `record-g1.mjs` would. |
| 21:14–21:17 | 9 `briefing_reviews` rows, gate `G3-XCHECK`, reviewer `bl4-xcheck`. |
| 21:19–21:20 | 10 verification cards written to `bl4_briefs.card_html`. |

Verification: the migration's gate committed. `v_briefing_signoff_queue` still returns its 59 rows.
anon/authenticated have no SELECT on the new view and no EXECUTE on the functions.
`estate_access_for(owner,'workbench')` is still `usable`. Security advisor delta: 0 (`advisors-before.json`
= `advisors-after.json`). The sign-off functions were exercised in a rolled-back transaction: the batch
signed only the 4 G3 PASS rows and skipped 6 with reasons; a sign-off on a G3 FAIL row showed
`needs_relook` and was not publishable; the engine's Corning was refused with `version_already_signed` once
the template held version 1; a repeat sign-off was idempotent. After the rollback there are 0 sign-offs.

## The queue as it stands (21:20 UTC)

| # | Company | Source | G3 | Open findings |
|---|---|---|---|---|
| 1 | Corning | template (pinned) | FAIL | 4 |
| 2 | Corning | engine (follows the template) | running: spec not stored yet | — |
| 3 | NVIDIA | engine | PASS | 0 |
| 4 | Microsoft | engine | PASS | 0 |
| 5 | Meta | engine | FAIL | 6 |
| 6 | Alphabet | engine | PASS | 0 |
| 7 | Anthropic | engine | FAIL | 2 |
| 8 | Amazon | engine | FAIL | 7 |
| 9 | AMD | engine | PASS | 0 |
| 10 | SpaceX | engine | FAIL | 2 |

## Fact-checker results (Deliverable 4)

**4 of 8 engine briefings pass (50%)**: NVIDIA (no SRC-only claims), Microsoft, Alphabet and AMD. Amazon,
Anthropic, Meta and SpaceX fail, as does the Corning template. Including the template, 4 of 9 pass. 46 findings
in all: 25 `supported`, 21 `not_found`, **0 `differs`, 0 `stale`**, so no company was returned to the batch.

**The commonest finding is `not_found` because the source text could not be read in full (17 of 21).**
- 12 come from feed excerpts: the stored copy in `artifacts` is the publisher's RSS summary, and the detail the claim relies on is not in it (the Blackstone 12-year lease, the $76 Anthropic low, SpaceX's consensus figures).
- 5 come from URLs with no stored copy at all.

The live sites (siliconangle.com, techcrunch.com, w.media, thefastmode.com, investing.com, benzinga.com,
247wallst.com) are not on this environment's egress allow-list, and no `FIRECRAWL_API_KEY` is set. G1
passed these numbers against the pilot's own evidence file, so most are probably true. The checker cannot
see that file, so it does not certify them.

The other **4 `not_found` are substantive**: Meta's peer paragraph says the figure shows "the suppliers Meta
buys from", but the cited Corning, NVIDIA, Arista and Celestica sources do not mention Meta as a customer.

Per-briefing findings: `findings/<company_uid>.json`.

## Deviations and open points

1. **Source fetching.** `fetch-doc.mjs` cannot reach any source host from this container (proxy 403).
   The checker fell back to the stored `artifacts` copy and recorded `text_from` per finding. To clear the 17
   unread findings, re-run the checker where the hosts are reachable, or with `FIRECRAWL_API_KEY` set.
2. **Engine Corning `47a5d94f`** landed at 21:09 UTC with G1 PASS, but `spec` is null and its 74,984-character
   `html` ends partway through the embedded spec. Its card says the check waits for the spec. When the spec
   lands: run the checker, then rebuild the card with `--prev` = the template, which lists every number that
   differs from the template.
3. **The template has no G1 run.** Its source texts are not in an evidence file. It shows in the queue
   because Myke reviewed it, and its card says "G1 not run".
4. **One sign-off per briefing version.** The template and the engine's Corning are both version 1 of
   briefing `6d282165`. The existing unique constraint on `briefing_signoff` stays, so only one of them can
   be signed.
5. **DB Lane.** FDY-567 still carries the label. Its migration was applied and verified at 02:16 UTC, and
   three migrations have landed since. I treated the label as stale and did not apply in parallel with
   anything.
6. **DEC-IDF-66** (Myke signs Deep only) is left as it is. Myke's 2 Dec words apply to BL4 company briefings.
