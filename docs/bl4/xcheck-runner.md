# BL4-07 review flow: fact checker runner, verification card, sign-off queue

Myke's flow (2 Dec 2026, 14:51 CT): a briefing enters his review queue the moment it has G1 PASS and a row
in `bl4_briefs`. The fact checker runs in parallel; its findings land on the verification card when ready.
Myke signs per briefing; a batch helper exists for later. **Publishable = Myke's sign-off AND G3-XCHECK
PASS.** Nothing here publishes anything.

Database objects (migration `20261202210708_bl4_07_review_queue.sql`, applied 2026-12-02 21:07 UTC):
`bl4_briefs.card_html`, `briefing_reviews.bl4_brief_id`, `briefing_signoff.bl4_brief_id`,
`v_bl4_signoff_queue`, `bl4_sign_brief()`, `bl4_sign_batch()`.

## 1. Check one briefing (a fresh session, not the one that wrote the spec)

**Which briefing next (FDY-594).** Take the top row of `select * from public.v_bl4_g3_pending`. It lists current
versions (not superseded, not published) that have no G3 row yet, re-queued ones (`attempt = 2`) first.
The `bl4-g3-watchdog` pg_cron job (every 15 min) re-queues a brief once after 60 minutes with no verdict.
60 minutes after that it records `ERROR` (reviewer `bl4-g3-watchdog`), which the Director Room shows as
"Fact check error". Running G3 and recording a PASS or FAIL replaces the ERROR row.

1. Export the row: `select to_jsonb(b) - 'html' - 'card_html' from bl4_briefs b where id = '<id>'` → `brief.json`.
2. List the claims: `node scripts/bl4/xcheck.mjs claims brief.json` (SRC-only claims with their sources) and
   `node scripts/bl4/xcheck.mjs sources brief.json` (the URLs to read).
3. Get each source's text:
   - `node scripts/bl4/fetch-doc.mjs <url>` (plain fetch, Firecrawl fallback when `FIRECRAWL_API_KEY` is set).
   - If that returns `unavailable`, use the stored copy:
     `select source_url, raw_content from artifacts where source_url = '<url>'` (`text_from: artifact_copy`).
     Many stored copies are the publisher's feed excerpt, not the article. A fact that is not in the
     excerpt is `not_found`, not `supported`.
   - Optional reading aid: `xcheck.mjs claims brief.json --texts texts.json` marks which numbers in each
     claim appear in the cited text. It is not a verdict.
4. Judge with `docs/bl4/xcheck-prompt.md` → `findings.json`.
5. Record: `node scripts/bl4/xcheck.mjs record brief.json findings.json` prints one SQL statement. Run it
   through the Supabase connector. It writes the `briefing_reviews` row (gate `G3-XCHECK`, reviewer
   `bl4-xcheck`, `bl4_brief_id` set, blockers = every finding that is not `supported`, notes = all findings)
   and, on any `differs`/`stale`, sets `bl4_company_queue.status = 'queued'` once (marker
   `BL4-07 xcheck regen`). The script refuses findings that skip a (claim, source) pair.

## 2. Build the verification card

```
node scripts/bl4/verification-card.mjs --brief brief.json --g1 g1.json [--g3 g3.json] \
  [--prev previous.json --prev-label "the template"] --sql
```

`g1.json` / `g3.json` are the `briefing_reviews` rows. With no `--g3` the card says "Fact check running".
`--prev` lists every number that differs from the previous version (anchored by tile, unit economics
metric, financials period, peer, profit pool row, agreement and signal month, compared on the figure so
"$585M" equals "$585 million"), then the numbers found only in one of the two. For the engine's Corning,
pass the template as `--prev`. `--sql` prints the `update bl4_briefs set card_html = …` statement. Rebuild
the card when G3 lands.

## 3. Review and sign (Myke)

```sql
select queue_position, company, source, tier, as_of, g1_result, g3_result, open_findings,
       has_open_findings, signed, needs_relook, publishable
from public.v_bl4_signoff_queue;                      -- top to bottom
select card_html from public.bl4_briefs where id = '<bl4_brief_id>';

select public.bl4_sign_brief('<bl4_brief_id>', 'Myke', 'optional note');            -- one briefing
select public.bl4_sign_batch(array['<id>','<id>']::uuid[], 'Myke', 'optional note'); -- only rows with G3 PASS
```

- Order: unsigned first; the Corning template pinned on top, the engine's Corning straight after it; then
  oldest G1 pass first. Rows with open findings carry `has_open_findings`, they do not jump the order.
- `g3_result = 'running'` until the checker writes its row. Signing then is allowed; the row becomes
  `publishable` only when G3 passes. If G3 fails after a sign-off the row shows `needs_relook`.
- One sign-off per (briefing, version): the template and the engine's Corning are both version 1 of the
  Corning briefing, so signing one makes `bl4_sign_brief` refuse the other with `version_already_signed`.
- `v_briefing_signoff_queue` (BL2-07, older briefings) is unchanged and still returns its rows.
