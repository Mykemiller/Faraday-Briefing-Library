# Blackstone — BL4-10 Lane A run (FDY-581)

- Subject: Blackstone (company_uid cmp_aad787abb88334f6, queue rank 23, CIK 1393818)
- Start: 2026-12-02 23:37 CT · End: 2026-12-02 23:58 CT
- Angle: Blackstone as owner and investor of digital infrastructure (QTS, AirTrunk, BXDC), unit economics from Blackstone's own filed segment numbers.

## PACK
- `bl4_build_pack` → pack `defa8fc8-299b-4bb1-9de5-4ed76b0c53e8`, status **ok** (not thin; no artifact ingest or rebuild needed).
- Counts: fts 1,502 · raw 1,516 · linked 1,271 · own-domain 9 · primary documents 12 · distinct headlines 866 (858 current year).
- Weighted velocity (raw/velocity.sql → raw/velocity.json): Jan–Nov 2026, 830 distinct headlines (63 at tier 1.0, 633 at 0.6, 134 at 0.25); weighted 13 (Jan) → 70 (Nov).

## Sources
- 23 sources: **12 VRF** (Blackstone Q1/Q2/Q3 2026 8-K ex99.1, Q3 10-Q; BXDC 8-K ex99.1 and ex99.2 of 16 Nov 2026; Apollo, Blue Owl, Equinix, Digital Realty, Iron Mountain filings; the Faraday evidence pack) and **11 SRC** (artifact raw_content).
- SEC text fetched via `artifact_body_sec_http_get`, HTML stripped by SQL regex, entities decoded, whitespace collapsed (raw/*.txt). Equinix/DLR/IRM raw files copied from the same-day Equinix batch.
- Evidence: raw/evidence_build.py → evidence.json (S1–S23 + `_note`). Spec: raw/spec_build.py → spec.json (62 derived entries).

## G1
- Attempt 1: **PASS**, 0 blockers (body 2,217 words, 7 figures, thesis 79 words, punchline 40 words, 4 forward watch items).
- Hand edits after attempt 1 (no number changes: dropped an unsupported attribution of the June commentary peak to the BXDC listing; added S19 cite for the triple-net cost split; marked the investments-purchased assumption as ours) → re-validated **PASS**, 0 blockers (body 2,214 words). This is the version recorded and rendered.
- Thesis, punchline, kickers and change-view numbers checked by hand against S1/S4/S6/S12/S13/S14.
- `record-g1.mjs` SQL run once: `briefing_reviews` **1979b6b0-af19-4d58-bf54-9165e7af8ac4** (briefing 9da2d8b2-9348-4264-8de8-a1d54955ac61, version 1, G1-AUTO, PASS, blockers []), read back.

## Albert
- Round 1 (google/gemini-2.5-flash, exact `albert-text.mjs` output): **95** (insight 22, evidence 19, structure 15, actionability 15, balance 10, clarity 9, figures 5). ≥85, so no further rounds; fixes were stylistic and left unapplied to keep the validated spec stable. Saved albert-r1.json.

## LOGO
- `bl4_logos` has no row for this company → `spec.logo = null` (PARKED).

## RENDER
- briefing.html 167,824 bytes, all 7 figures rendered. md5 html 8da94e90ee48c786f740f1858201d847, spec 768a1ee5ea02618d49f7562ecc532282. load.json written.

## DB rows
- briefing_reviews 1979b6b0-af19-4d58-bf54-9165e7af8ac4 (insert).
- bl4_company_queue: status g1_pass, attempts 1, last_run 2026-12-03 05:58 UTC, note appended.
- No bl4_briefs insert (orchestrator loads from load.json). briefings.status untouched (planned).

## Findings / rule and tooling notes
- **Tier mismatch:** record-g1 attached the review to the existing briefings row 9da2d8b2…, whose `tier` is **deep**, while the spec and review note say standard (the SQL prefers a standard row but falls back to any company row). Worth a check before loading.
- Blackstone publishes no FRE margin; all margins are derived on a "fee revenue = management fees + fee related performance revenues" basis, stated in the text and formulas.
- The bridge "funding" bar for an asset manager is operating cash flow; dividends ($5,130.8 million) exceeded it ($4,895.4 million) over nine months — the template's capex-vs-customer-funding framing fits asset managers awkwardly.
- G1 number matching: unit restatements from $ thousands/millions tables need `derived` entries (e.g. "$3,061 million" from a "($ in millions) 3,061" table needed formula `3061`); any prose "$X thousand" would fail because "thousand" scales the value.
- Ares dropped as a peer: its 8-K ex99.1 gives Q3 FRE but no prior-year figure.
- Tooling: large MCP outputs that did not overflow to a file were recovered verbatim from the session transcript JSONL (tool_result lines) to avoid retyping evidence. One regex variant (`<script[^>]*>`) stripped the whole 10-Q to 4 characters; the brief's `(?is)<script.*?</script>` worked.
- Pack velocity months (pack.json) differ slightly from the SQL table (Apr 70 vs 60, May 87 vs 83) because the SQL de-duplicates by month + lower(title).

## Notion lines
2026-12-02 23:40 CT · Blackstone · companies · standard · PACK · PASS · Pack defa8fc8 status ok: 1,516 raw artifacts, 1,271 linked, 12 primary documents, 866 distinct headlines.
2026-12-02 23:55 CT · Blackstone · companies · standard · SPEC · PASS · Spec written from 12 VRF and 11 SRC sources: 7 figures, 2,214 body words, 62 derived entries; Albert scored 95 in round 1.
2026-12-02 23:56 CT · Blackstone · companies · standard · G1-AUTO · PASS · G1 passed on attempt 1 with 0 blockers; briefing_reviews 1979b6b0 recorded against briefing 9da2d8b2 v1.
2026-12-02 23:57 CT · Blackstone · companies · standard · LOGO · PARKED · No bl4_logos row for Blackstone; logo left null.
2026-12-02 23:58 CT · Blackstone · companies · standard · RENDER · PASS · briefing.html rendered (167,824 bytes, 7 figures); load.json written with md5s for the orchestrator.
