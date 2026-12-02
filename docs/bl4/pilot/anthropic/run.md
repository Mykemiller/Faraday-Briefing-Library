# BL4-05 pilot run: Anthropic

- Company: Anthropic · company_uid queue rank 6 · queued as PRIVATE (no CIK, qualifies by newsroom)
- Start: 2026-12-02 14:15 CT · End: 2026-12-02 14:41 CT (about 26 minutes)
- Result: **G1 PASS on attempt 3** (attempt 1 FAIL, attempts 2 and 3 PASS), rendered and stored.

## Premise correction: Anthropic is no longer private
The queue row (`has_cik=false`, "qualifies by newsroom") and the task brief describe Anthropic as private. That is stale.
The evidence pack's own headlines report a Nasdaq listing on 19 November 2026, and EDGAR confirms it: CIK 0002130357,
ticker ANT, a final prospectus under Rule 424(b)(4) dated 18 November 2026 (accession 0001628280-26-074944) and a closing
8-K filed 25 November 2026. The prospectus carries audited annual and unaudited quarterly financials, a cash flow statement
and a full contractual-obligations note. I therefore ran Anthropic as a listed company with the prospectus as the primary
(VRF) source. No number was back-solved; every unit-economics figure is arithmetic on prospectus figures. The private-company
path was not exercised, so it produced no `unit_economics_missing` finding (see rule observation 1).

## Pack
`bl4_build_pack` returned `status: ok`, pack `11ee12b7-1a31-47fb-87ee-3507cba5a94f` (2.16 MB stored in `bl4_evidence_packs`).
Counts: 3,295 distinct headlines (3,286 current year), 4,429 raw artifacts, 3,894 linked, 5 own-domain items, **0 primary
documents** (the pack's primary list is SEC-keyed and the company row has no CIK). `pack.json` holds the pack head plus the
weighted velocity table; the item list is omitted (too large to pass through the SQL connector, as for Meta).
Weighted velocity Jan–Nov 2026 covers 3,246 headlines; December (40 in two days) excluded. Weights and the theme regex are in
`pack.json`; tiers came from publisher name or URL host (issuer/partner/wire/SEC 1.0, named publisher 0.6, aggregator/
stock-commentary/crypto/social/unnamed Google News 0.25).

## Sources
15 sources: 13 VRF, 2 SRC. All fetched with `fetch-doc.mjs` (plain), saved in `raw/`.
- Anthropic: final prospectus (S1), closing 8-K (S2), newsroom posts on the Amazon 5 GW agreement (S3), the $50 billion
  Fluidstack program (S4), the Series G (S5) and electricity-cost commitments (S6).
- Peers (issuer 8-K exhibits): NVIDIA, AMD, Broadcom, Amazon, Alphabet, Microsoft (S7–S12).
- SRC: TechCrunch on the opening trade and the fall below the offering price (S13, S14). CNBC and Data Center Dynamics were
  bot-walled (`unavailable`, no Firecrawl key) and dropped.
- Evidence pack table (S15).
`evidence.json` is verbatim slices of the fetched text (HTML entities decoded, whitespace collapsed), built by
`raw/build_evidence.py`; passages from one document are joined with " [...] ". `spec.json` is built by `raw/build_spec.py`.

## G1
| Attempt | Result | Blockers |
|---|---|---|
| 1 | FAIL | number_mismatch ×5: "-3.3%" derived value outside the 1% tolerance (567/16,956 = 3.34%); my arithmetic error on the headline total (wrote 2,957, the sum is 3,246) in a derived entry and the paragraph; "28" (28-day run-rate window) missing because the definition passage was not in the evidence slice |
| 2 | PASS | none (fixed: value written as -3.34%, total corrected to 3,246, definition passage added to S1 evidence) |
| 3 | PASS | none (edited after attempt 2 to remove three unsupported superlatives: title "the largest buyer of AI compute", punchline "more than any other buyer it names", thesis "clearest unit economics yet"; also softened one inference about supplier equity "recycling" into orders) |

Final: body 1,962 words; thesis 74; punchline 33; take position 47; 7 figures (agreements timeline, financials, unit economics
bridge, where they play, profit pool, peers, signal velocity); 58 derived entries; 5 watch items dated after as_of.
I did not pre-check numbers with `extractNumbers` this time.

## DB rows written
- `briefing_reviews` **ba2ab2d0-f039-4473-a3eb-aec7f3229de0** (G1-AUTO, PASS, blockers []), read back. It attached to the
  **existing** Anthropic `briefings` row **dbab3d23-6723-405a-852f-e197edae7fc9** (status planned, **tier `deep`**, version 1,
  created 2026-11-06). No new briefings row was created.
- `bl4_briefs` **49775017-8fe9-472f-bb4c-97e665b4096f** (standard, as_of 2026-12-02, g1_result PASS, version 1). HTML went in
  over 8 chunked `update … html = html || $zzq$…$zzq$` calls, each checked against the local cumulative md5; final
  `md5(html)` = c24463f076d3e43056e63d69df6864e9, length 145,439, identical to `briefing.html`. `spec` was set from the JSON
  embedded in that HTML (title and 7 figures read back).
- `bl4_company_queue`: status `g1_pass`, attempts 3, last_run set, note appended.
- No `bl4_logos` row, so `logo` is null.
- A Supabase CLI shortcut for the HTML upload was tried and abandoned: `supabase link` into a scratch folder under `raw/`
  succeeded, but `supabase db query --linked` hung at "Initialising login role..." and was killed; the scratch folder was
  deleted. Checked afterwards: the only such role is the pre-existing `cli_login_postgres`, valid until 2026-11-07 (expired,
  not refreshed by this run).

## Rule and pipeline observations
1. **The queue's private/public flag is stale and nothing re-checks it.** `has_cik=false` was set by BL4-04 before the
   listing. The pack therefore had 0 primary documents even though a prospectus and 8-K exist. Recommendation: refresh CIKs
   from EDGAR full-text search (efts.sec.gov worked from this machine; www.sec.gov/cgi-bin rejects the fetch UA) before
   each run, and let `bl4_build_pack` pull filings once a CIK appears. For a truly private company the current G1 standard
   tier cannot pass honestly: `unit_economics_missing` requires incremental margin, capex-to-sales and incremental ROIC that a
   private company does not publish. A private path should either be Profile tier (unit_economics null allowed) or allow a
   metric value "not disclosed" of kind `reported` with empty formula to satisfy the key check. Not tested here because the
   premise was false.
2. **Unit-blind number matching again.** 21 of 58 derived entries are no-op conversions ("$567 million" = 567 × 1,
   "$131.8 billion" = 131,845 / 1000) because prospectus tables are in bare millions. The 1% tolerance also rejected a
   correctly rounded "-3.3%" (3.34 vs 3.3 is 1.3% relative), which pushes writers to false precision.
3. **Negative values are not handled.** Signs are dropped by the number parser (a "-14.8%" is matched as 14.8), so a sign
   error would pass G1. In the renderer, the bridge's margin and absorption panels draw bars from zero upward only: the
   -205.3% base margin and the negative absorption margins produce negative-height rects (likely invisible) and the
   financials figure draws net losses below the axis with a "Net income" label.
4. **Layer rules still assume optical suppliers.** For a model developer I mapped active / system to model and cloud
   platforms (Anthropic, AWS, Google Cloud, Azure) and passive to the compute supply chain it buys from (NVIDIA, Broadcom,
   AMD), stated in both captions. The renderer still prints "Passive layer: fiber, cable, connectivity" and "Active / system
   layer: transceivers, lasers, optical systems", and the persona card is titled "Competing equipment and cable vendors".
   `profit_pool_missing` forced a `cpo_effect` sentence; I wrote that no source sizes a co-packaged optics effect for a
   model developer.
5. **Corning wording in the bridge.** Panels read "Capital: capex vs customer cash" and "Absorption: margin if draws lag",
   and the tooltip says "segment net income margin" (here it is operating margin). The capital panel prints a funding ÷
   capex ratio (about 903%) that compares a later-period equity raise with nine-month capex; the caption says so, but the
   ratio is misleading.
6. **record-g1 attached a standard-tier PASS to a `deep` briefing**, as for NVIDIA.
7. **Not-advice line.** Per the instruction I did not end `take.basis` with it; the renderer appends it once
   (`grep -c` = 1 in the page body line, plus the footer's "Not investment advice.").
8. **Byline renders as "Faraday Intelligence desk · Faraday Intelligence"**, and a "Not yet signed off · not for
   distribution" banner is rendered, which the never-on-page list may intend to exclude at publish time.
9. **Large HTML through the SQL connector is costly.** About 145 KB had to be pasted through eight tool calls; a server-side
   loader (edge function or a storage upload) would remove the transcription risk.
