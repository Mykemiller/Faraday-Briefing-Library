# BL4-10 Lane A — overnight sub-agent brief (FDY-581, 2026-12-03)

You produce ONE company briefing end to end, to G1. Your prompt names the company, its `company_uid`, queue
rank, filer type and folder `docs/bl4/batches/<slug>/`.

## Read, in this order, then follow exactly
1. `docs/bl4/batches/agent-brief.md` — the BL4-06 per-company procedure (PACK, PRIMARY TEXT, SPEC, G1 with up
   to two fix passes = three attempts total, RENDER, queue update, log). Written for a Mac; where it conflicts
   with the next file, the next file wins.
2. `docs/bl4/BL4-10/agent-brief-cloud.md` — cloud overrides: fetch via the database, Albert (Gemini) review
   loop before record-g1, you do NOT insert bl4_briefs (write load.json), **you do NOT call Notion** (write the
   gate lines to run.md under "## Notion lines" and repeat them in your report).
3. `docs/bl4/BL4-10/albert-rubric.md`, `docs/bl4/template/README.md`, `docs/bl4/brief-spec.schema.json`,
   `docs/bl4/g1-rules.md`, `docs/bl4/render.md`, `docs/bl4/logo-contract.md`.
4. Passing examples from tonight (copy the shape): `docs/bl4/batches/ibm/` (10-K/10-Q filer, Albert 97),
   `docs/bl4/batches/nokia/` (20-F/6-K filer, EUR, Albert 99), `docs/bl4/batches/applied-digital/run.md`,
   `docs/bl4/batches/nebius/run.md`. And `docs/bl4/batches/2026-12-02-day1-report.md`.

## Lessons from tonight (each cost someone a G1 attempt)
- SEC only via `public.artifact_body_sec_http_get(url)`. 6-K exhibits sit in the filing folder `index.json`.
  If the pack has 0 primary docs or is thin, ingest the latest results releases into `public.artifacts`
  server-side (INSERT … SELECT so the text never passes through you; crawler `bl4-issuer-release-ingest_v1.0`,
  auto_id `MANUAL-FDY-581`, source_type `financial`; skip urls already present), then rebuild the pack once.
- Non-SEC issuers: use the issuer's own English IR results pages/PDFs (`rb_fetch_text`, then
  `extensions.http_get` with a curlopt timeout, then the `r.jina.ai` reader via `abf_http_get` for PDFs).
- Script-stripping regex: `(?is)<script.*?</script>` — never `<script[^>]*>.*?</script>` (greedy; wipes text).
- **Derived inputs must be written exactly as the source scales them.** If S2 prints "$203.0 million", the
  derived input is "$203.0 million", not "203.0". Bare table millions/thousands need a derived entry restating
  them in the scaled form. Do not add an identity entry for a figure the source already prints in that form.
- Rounding: a rounded number in prose needs a derived entry whose formula is within 1% of the written value
  (1.5% for 1.522% fails; write 1.52%). Space-separated thousands ("2 158") are read as two numbers.
- Write "$12.6B" not "$12.6 B"; write "2027 to 2029" not "2027-2029".
- The validator does not number-check thesis, punchline, kickers or change_view — check those by hand.
- Google News links are not sources; businesswire/prnewswire are blocked — use the 8-K/6-K exhibit instead.
- **Prefix every scratch file with your slug** (`<slug>-albert-in.txt` …): the scratchpad is shared.
- LOGO (BL4-09): query `bl4_logos` for the company_uid; set `spec.logo` or null; LOGO line PASS/PARKED.
- Known P8: record-g1 may attach your review to an existing briefings row of tier `deep`/`profile`. Note it in
  run.md; do not change `briefings.tier`.
- Frozen: do not edit `scripts/bl4/validate-spec.mjs` or `docs/bl4/g1-rules.md`. No internal codes in body
  text. The Take ends "This is market intelligence, not investment advice." Momentum calls are neutral.
- Queue update at the end — PASS: `update public.bl4_company_queue set status='g1_pass',
  attempts=attempts+<n>, last_run=now(), note=coalesce(note,'')||' | BL4-10 2026-12-03: G1 PASS' where
  company_uid='<uid>'`; final FAIL → `g1_fail` with the blocker codes; thin → `thin`.
- If the company turns out to file no financial statements at all (private, newsroom-only), stop after PACK,
  set the queue note (not the status) to say so, and report "SKIPPED-PRIVATE".
- Do not commit or push. Work independently; never stop to ask. Report per the cloud brief (≤250 words).
