# BL4-06 run: Ericsson

- Company: Telefonaktiebolaget LM Ericsson · `cmp_430a4200e0c68f33` · queue rank 54 · SEC CIK 717826 · foreign private issuer (20-F annual; quarterly reports furnished on Form 6-K; Nasdaq: ERIC)
- Start: 2026-12-05 20:32 CT · End: 2026-12-05 20:50 CT (the session was continued once after a context reset)
- Angle: Ericsson as a network equipment vendor (mobile networks, cloud software, enterprise), and how exposed it is to AI traffic, data-center interconnect, programmable networks and the operator capex cycle. Unit economics come from Ericsson's own isolated-quarter tables, with SEK figures quoted as printed.
- **Result: G1 PASS on attempt 1 of 3. Rendered; load.json written (no `bl4_briefs` insert, per the env brief). No publish.**

## Pack
- `select public.bl4_build_pack('cmp_430a4200e0c68f33', 12)` was called once and returned pack **`1b822cb2-94cc-4240-a158-fc2abd3bcf94`**, status `ok`.
  - Counts: fts 688 · raw 689 (all web_news) · linked 445 · own-domain 1 · **primary 0** · distinct 510 (505 in the current year).
- Primary results text came straight from SEC EDGAR via `artifact_body_sec_http_get`. No artifacts were inserted and the pack was not rebuilt.
- Weighted velocity was computed in SQL (`raw/velocity.sql` → `raw/velocity.json`), January to November 2026.
  - 476 distinct headlines: 3 at tier 1.0, 468 at 0.6 and 5 at 0.25.
  - The weighted signal rose from 5.40 (Jan) to 78.50 (Nov), with the climb steepest from July.
  - Of the 285.05 weighted total, operating news was 200.25 (70.3%) and market commentary 11.20 (3.9%).

## Sources: 17 (10 VRF, 7 SRC)
- **VRF, Ericsson (S1–S5):**
  - S1–S4 are the Q3 2026, Q2 2026, Q1 2026 and Q4/FY2025 reports (6-K).
  - S5 is the press release of 15 Oct 2026 on simplifying the group structure (6-K exhibit 99.1).
  - HTML was stripped by SQL regex and entities decoded with Python `html.unescape`. Excerpts are verbatim and joined with [...].
  - S2 adds the Q2 report's quarterly press-release list, which records the CEO change.
- **VRF, peers (S6–S9):**
  - Nokia Q3 2026 (6-K): Nokia evidence S1 plus the Mobile Infrastructure table, taken verbatim from artifact `4703ed7d`.
  - Cisco Q1 FY2027 and Arista Q3 2026, both reused from `arista-networks/evidence.json`.
  - Ciena FQ3 2026, reused from `nokia/evidence.json`.
- **VRF, pack (S10):** counts only.
- **SRC (S11–S17):** taken verbatim from `artifacts.raw_content`.
  - S11–S16: Converge Digest (Dell'Oro RAN 3Q26; Dell'Oro mobile core; Ericsson Q3; Verizon EIC; BT/EE; SK Telecom AI-RAN).
  - S17: Light Reading headline and standfirst (the stored artifact is 217 characters).
- Peers: Ericsson Networks, Nokia Mobile Infrastructure, Nokia Network Infrastructure, Ciena, Cisco networking and Arista. That is 6 rows, each with `revenue`, numeric `growth` and `growth_basis`.
  - Samsung Networks was excluded: no source in reach reports its network revenue separately (its release combines MX and Networks). It appears in prose only through Dell'Oro's share comment.
  - ZTE and Huawei were excluded because no comparable figures were available.
- Nokia's space-separated thousands ("2 902", "2 158") are restated through identity `derived` entries.
- No Corning anywhere in the evidence or the spec.

## G1 attempts
1. 2026-12-05 20:49 CT · **PASS** · 0 blockers.
   - Body 2,218 words · thesis 85 · punchline 37 · take position 44.
   - 7 figures (agreements_timeline, financials, unit_economics_bridge, where_they_play, profit_pool, peers, signal_velocity) · 5 forward watch items, 2 of them estimated · 3 personas.
   - Before the run I did a local cross-check with the exported `extractNumbers`. It caught one evidence gap: the CEO-change line was missing from the trimmed S2, so I added it verbatim. It also led me to tighten three wordings: the persona pricing claim, the Light Reading quote and "GPU-based".

## DB rows (all read back)
- **`briefing_reviews` `1b2db3a9-c174-4333-aa4f-df7f6e659a7e`:** G1-AUTO, reviewer bl4-g1, PASS, blockers `[]`, created 2026-12-06 02:49 UTC.
  - It sits on briefing `d69a7ac8-8f9c-424f-bdc5-fb81dc8ab68a` v1.
  - That briefing row pre-existed with tier **`profile`** and status `planned`. record-g1 attached a standard-tier PASS to it (P8 class); `briefings.tier`/`status` were not altered.
- **`bl4_company_queue`:** `g1_pass`, attempts 1, last_run 2026-12-06 02:49 UTC; note appended.
- **`bl4_evidence_packs`:** 1 row (the single build). No other writes.
- **Logo:** `bl4_logos` has 0 rows for the company, so `spec.logo` is null (LOGO PARKED).
- **load.json:** html md5 `58374202d8c2f4a999d6260f52edbf75`, spec md5 `8cc2495f02c123e2604a8be7c00c1647`.

## Findings worth noting
- **Q3 2026 results:** net sales SEK 59,478 m. (+6% reported, +7% organic). Networks SEK 38,696 m. (+9%), with products +17% and services −13%. Networks adjusted EBITA margin 23.1% (20.3%); group adjusted gross margin 47.7% (48.1%).
- **Comparison base:** the Q3 2025 adjusted EBITA includes a SEK 7.6 b. iconectiv gain. Excluding it, adjusted EBITA went from SEK 8,219 m. to 10,121 m.
- **AI as a cost:** inventories rose 51% in nine months to SEK 35,404 m. They absorbed SEK 10,438 m., which is 93.1% of nine-month FCF before M&A. The Q1 report blames semiconductor input costs "caused in part by AI demand", and the Q3 CEO comment calls component costs a gross-margin headwind for next year.
- **Asset-light:** plant plus capitalized development was 1.9% of sales over four quarters. R&D was 21.2% of sales. Contract liabilities were 9.3x capex.
- **AI-RAN efficiency:** Ericsson has no data-center line. Its AI shows up as software on installed radios (BT +26% throughput with no hardware change; Verizon EIC nationwide by end-2026), which can defer radio volume.

## Rule and tooling problems
1. **P8 still live:** record-g1 attached a standard-tier PASS to an existing `profile`/`planned` briefings row.
2. **Corning string in every render:** `briefing.html` contains "Corning" once. It comes from a code comment in the shared figure-library JavaScript that `render.mjs` inlines ("Ported from the approved Corning Optical template"). It is not page text and not in the spec, but a text search of any rendered briefing will hit it. The fix belongs in the renderer, a shared file I did not edit.
3. **Space-separated thousands** (Nordic issuers) still need identity derived entries; same as the Nokia run.
4. **Lowercase "b."/"m." handling:** the validator does not treat Ericsson's "SEK 59.5 b." and "SEK 59,478 m." as scale suffixes. Both still match the source tables as printed, which is convenient, but it means "b." figures are compared unscaled.

## Notion lines
2026-12-05 20:35 CT · Ericsson · companies · standard · PACK · PASS · Pack 1b822cb2 built ok (510 distinct headlines, 0 primary); primary results text fetched from five Ericsson 6-K documents on SEC EDGAR.
2026-12-05 20:48 CT · Ericsson · companies · standard · SPEC · PASS · Spec written from 17 sources (10 VRF, 7 SRC) with 6 peers, 2,218 body words and 7 figures.
2026-12-05 20:49 CT · Ericsson · companies · standard · G1-AUTO · PASS · Passed on attempt 1 with 0 blockers; briefing_reviews 1b2db3a9 attached to existing profile-tier briefing d69a7ac8 (P8).
2026-12-05 20:49 CT · Ericsson · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo null.
2026-12-05 20:50 CT · Ericsson · companies · standard · RENDER · PASS · briefing.html rendered (7 figures) and load.json written with md5s; bl4_briefs load left to the orchestrator.
