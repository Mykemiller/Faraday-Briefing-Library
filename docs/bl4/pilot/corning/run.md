# BL4-05 pilot run: Corning (Optical Communications)

## Run 1 (thin, parked)

- Company: Corning · company_uid in queue rank 10 · SEC CIK 24741
- Run 1 start: 2026-12-02 14:51 CT · end: 14:54 CT (about 3 minutes)
- **Result: PACK · PARKED (thin).** Stopped at brief step 1 as the brief requires. No spec, evidence, G1 or render.

## Pack
`bl4_build_pack` returned `status: thin`, pack `78a0c456-4b10-432b-b85e-53d97e31b56d` (stored in `bl4_evidence_packs`, 261 items).
`pack.json` keeps the head only.

| Count | Value |
|---|---|
| raw / fts / linked artifacts | 347 / 340 / 290 |
| distinct headlines | 261 (all 2026) |
| primary documents | **0** |
| own-domain items | **0** |

Thin rule in the function: `(v_prim = 0 and v_own = 0) or v_distinct < 25`. Headlines are well above 25; it is thin only
because both primary counts are zero.

## Root cause (measured 2026-12-02 14:52 CT)
- `v_prim` counts `sec_filings` rows matching the company_uid **or** a CIK in `company_cik`. `company_cik` has CIK 24741
  (BL4-04), but `sec_filings` holds **0 rows** for the uid and **0 rows** for CIK 24741. Resolving the CIK did not ingest the filings.
- `v_own` needs a company domain; the pack reports `domain: null`, so own-domain items are always 0.
- Either fix makes the pack `ok`: ingest Corning's 8-K/10-Q/10-K rows into `sec_filings`, or set the company domain to
  corning.com (the newsroom lives there). Then rerun `bl4_build_pack`.

## DB writes
- `bl4_company_queue`: status `thin`, last_run set, attempts left at 0; the BL4-05 note was appended to the existing BL4-04 note
  (not overwritten).
- No `briefings`, `briefing_reviews` or `bl4_briefs` rows.
- Notion log: one PACK · PARKED line on page 41389a0c1680803dbb99e929c19d402d.

## Rule observation
The thin gate measures what the database has ingested, not whether primary documents exist. Corning publishes quarterly
releases as SEC 8-K exhibits, which EDGAR serves from this machine, so the regeneration test was blocked by an ingest gap, not
by missing sources. Once a CIK is in `company_cik`, the gate could count EDGAR submissions, or the queue could check that
`sec_filings` has rows before it ranks a company.

---

## Run 2 (rerun after SEC ingest): G1 PASS, rendered and stored

- Start 2026-12-02 14:58 CT (coordinator message) · End 15:17 CT (about 19 minutes)
- The coordinator loaded Corning's SEC filings (run 131: 1,002 filings, 80 of them 8-K/10-Q/10-K) and set the company's
  website_url. The first run's thin pack head is kept in `raw/pack-run1-thin.json`.
- **Result: G1 PASS on attempt 2** (2 attempts total). Rendered, stored, queue `g1_pass`.

### Pack (re-measured 2026-12-02 ~15:00 CT)
`d92099da-cf82-48e5-8b69-7ca2d8587c68`, status **ok**. `pack.json` keeps the head.

| Count | Run 1 | Run 2 |
|---|---|---|
| raw / fts / linked artifacts | 347 / 340 / 290 | 347 / 340 / 290 |
| distinct headlines (2026) | 261 | 261 |
| primary documents | 0 | **12** (8-K, 10-Q) |
| own-domain items | 0 | **4** (corning.com) |

### Sources
22 sources: **20 VRF**, **2 SRC**. All fetched with `scripts/bl4/fetch-doc.mjs` (plain), no Firecrawl needed.
- Corning, SEC EDGAR: results releases for the third quarter of 2026 (S1), second (S3), first (S4) and fourth quarter of 2025 (S5);
  quarterly report for the third quarter of 2026 (S2); NVIDIA partnership exhibit (S7) and warrant 8-K (S8).
- Corning newsroom (corning.com fetched fine this time): Meta (S6), Amazon (S9), Zayo (S10), Verizon (S11), AT&T (S12),
  Springboard upgrade (S13), PRIZM TMT (S14).
- Peers, each issuer's own 8-K exhibit: Amphenol (S15), Coherent (S16), Lumentum (S17), Ciena (S18), Clearfield (S19).
  Prysmian's site gave no results link, so it was dropped; peers are 3 passive + 3 active.
- SRC: Light Reading on Verizon (S20), Data Center Knowledge on Zayo (S21). convergedigest.com, fierce-network.com and
  fiberbroadband.org returned 403 and were not used.
- S22 = the evidence pack: weighted velocity table (`raw/velocity.sql`) plus six verbatim headlines it holds about the share price.
- `evidence.json` is verbatim (entities decoded, whitespace collapsed; built by `raw/build_evidence.py`).

### G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | 15:07 CT | FAIL | `number_mismatch` ×8, one cause: "$500 million" (warrant cash) was outside the S2 10-Q slice, so the 115% derived entry failed and everything citing 115% or $500 million failed with it. Fixed by extending the verbatim S2 warrant passage by two sentences; no spec change. |
| 2 | 15:07 CT | PASS | none |

Recorded once, for attempt 2: `briefing_reviews` **a060f685-b37b-47e1-8188-930502ee232a** (G1-AUTO, PASS, read back).
record-g1 **created a new `briefings` row** 6d282165-bf0a-4a6d-87f1-4d1a9d12dfa8 (title "Corning", tier standard, status planned,
version 1); Corning had no briefings row before.

Final stats: body 1,937 words (thesis 61, punchline 36, Take position 54, personas 57/55/58), 7 figures (agreements timeline,
financials, unit economics bridge, where they play, profit pool, peers, signal velocity), 45 derived entries, 5 forward watch items.

### Render and storage
- No `bl4_logos` row, so `logo` is null. `briefing.html` 149,968 chars, md5 `0915f1789593207272caf6dae4cc40cf`; screenshots in `raw/shots/`.
- `bl4_briefs` **47a5d94f-c730-4a3c-8122-6006c783e0e4** (briefing 6d282165…, v1, standard, as_of 2026-12-02, g1 PASS). HTML went in over
  3 chunked appends (each chunk's md5 checked). The last 39,627 characters, the shared figure script, were copied server-side from the
  NVIDIA row 3c32ee65 after checking that its md5 matched our local tail (22ec8f63…). The NVIDIA row was only read.
  Stored `md5(html)` = `0915f1789593207272caf6dae4cc40cf`, the same as the local file. `spec` was set from the JSON embedded in the HTML (7 figures, 22 sources, 45 derived).
- Queue: `status='g1_pass'`, `attempts=2`, `last_run` set, note appended.
- Notion: PACK, SPEC, G1-AUTO and RENDER PASS lines appended (plus the run-1 PACK PARKED line).

### Independence
I did not open the template HTML, `corning-content.md` or the Corning fixture spec or evidence. I read the template README, the
schema, the G1 rules, the render contract and the NVIDIA pilot spec, but only for shape. Every number comes from the documents fetched in this run.

### Rule and pipeline observations
1. **The renderer doubles the byline.** With `byline: "Faraday Intelligence desk"` the page reads "Faraday Intelligence desk desk ·
   Faraday Intelligence", so the renderer appends " desk" itself. I left the spec as gated rather than change it after G1 was recorded.
   Use `"Faraday Intelligence"` as the byline.
2. **Bare-millions tables force identity entries.** Twelve `"$X million" = X` derived entries exist only because the releases print
   tables in bare millions; a figure like "$530 million" otherwise fails. The unit-blind matching is too strict for table data.
3. **Number matching is loose on small numbers.** Values like "21%" or "4%" pass if the digit appears anywhere in a cited source,
   whatever it refers to. Change-view texts are not number-checked at all (they are body text).
4. **One slice gap cascades.** A single missing input in one derived entry produced eight blockers. Reporting the root cause once
   would make attempts cheaper.
5. **Market headlines can only be cited through the pack.** Share-price figures (a 12% fall, 41% from peak) are in pack headlines,
   not in any fetched document, so they are cited to S22, which is tier VRF. The tier overstates them; they are aggregator headlines.
6. **The thin gate depended on ingest, not on whether primary documents exist** (run 1). Fixed upstream for Corning by the coordinator.
7. **Inference flagged in the text.** The 10-Q does not name the customer behind the $1.0 billion deposit. The briefing says it ties the
   deposit to NVIDIA by reading the 10-Q (deposit netted against a warrant issued to the same customer) with the May 8-K (the warrant
   went to NVIDIA), and says this is Faraday's reading, not a company statement.
8. **I did not run the validator before attempt 1.** The first G1 run was attempt 1.
