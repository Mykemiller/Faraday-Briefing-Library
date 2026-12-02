# BL4-05 pilot report (FDY-573)

Run 2026-12-02, 13:41–15:17 CT, by the BL4 orchestrator. Each company was run end to end by its own sub-agent using
`agent-brief.md`, with up to three running at once. Per-company evidence is in `<slug>/run.md`.

## Result: 9 of 10 pass G1

| Rank | Company | Pack | G1 | Attempts (passing / total) | First-attempt blockers | Minutes | Body words | Figures | Sources VRF/SRC | Stored |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NVIDIA | ok | **PASS** | 1 / 1 | none | 26 | 2,456 | 7 | 18 / 0 | bl4_briefs 3c32ee65 |
| 2 | Alphabet | thin → ok after FDY-578 | **PASS** | 2 / 2 | number_mismatch ×8 | 4 + 23 | 2,157 | 7 | 15 / 2 | 89410cb7 |
| 3 | Microsoft | ok | **PASS** | 2 / 2 | number_mismatch ×2 | 29 | 2,627 | 7 | 14 / 6 | 77bc6409 |
| 4 | Meta | ok | **PASS** | 2 / 3 | number_mismatch ×2, punchline_missing | 30 | 2,815 | 7 | 14 / 12 | 69b71a52 |
| 5 | OpenAI | ok | **FAIL**, parked | – / 1 | unit_economics_missing | 11 | 2,284 | 7 | 15 / 9 | — |
| 6 | Anthropic | ok | **PASS** | 2 / 3 | number_mismatch ×5 | 26 | 1,962 | 7 | 13 / 2 | 49775017 |
| 7 | Amazon | ok | **PASS** | 2 / 3 | number_mismatch ×4 | 28 | 2,409 | 7 | 12 / 6 | b50d3688 |
| 8 | AMD | ok | **PASS** | 2 / 3 | number_mismatch ×12 | 25 | 2,464 | 7 | 17 / 2 | 0cf176fe |
| 9 | SpaceX | ok | **PASS** | 3 / 3 | schema_invalid | 31 | 2,445 | 7 | 13 / 6 | efbf6ba8 |
| 10 | Corning | thin → ok after SEC load | **PASS** | 2 / 2 | number_mismatch ×8 | 3 + 19 | 1,937 | 7 | 20 / 2 | 47a5d94f |

- **"Attempts (passing / total)":** where total is higher than passing, the agent edited text for accuracy after
  the pass (removing an unsupported claim or a superlative) and recorded that later, still-passing attempt.
- **Time per briefing:** a median of 26 minutes for the nine passes, wall clock including fetching sources and
  storing the result. Three ran in parallel.
- **Dashboard count** (G1-AUTO PASS on company briefings since 2 Dec): **9**, measured 2026-12-02 15:09 CT.
  The 7 Dec checkpoint is 10.

### Blocker codes across all attempts

| Code | Count | Notes |
|---|---|---|
| number_mismatch | 45 | Every one was either over-rounding against the 1% tolerance or an evidence excerpt cut too short. None was an invented number. |
| unit_economics_missing | 1 | OpenAI: private, so capex and invested capital aren't public. Correctly parked, not faked. |
| punchline_missing | 1 | Meta: 42 words against a 40-word limit. |
| schema_invalid | 1 | SpaceX: a continuation section had an empty heading. |

### Thin packs (2, both data gaps, both fixed in this run)

- **Alphabet:** its filings were keyed to a duplicate company record. Fixed by FDY-578 (PR #65), which makes the
  pack match filings by CIK.
- **Corning:** its CIK was added by BL4-04 the same afternoon and its filings had never been loaded. Fixed by
  running `fn_sec_refresh_tracked_issuers` for CIK 24741 (refresh run 131 loaded 1,002 filings) and setting
  the website.

### Premises that were wrong

The queue treated Anthropic and SpaceX as private. Both are listed: EDGAR shows Anthropic, PBC (Nasdaq: ANT)
with a 424B4 dated 19 Nov 2026, and Space Exploration Technologies Corp (Nasdaq: SPCX) with a 424B4 dated
12 Jun 2026. The orchestrator checked both directly. Their agents rebuilt them as reporting companies.

## Corning regeneration: drift against the template

Corning was rebuilt without opening the template, the content doc or the fixture, then its figures were compared
with the template's.

**Same figures in both:**
- Q3 2026 Optical sales of $2,379M and net income of $532M; Q3 2025 figures of $1,652M and $295M
- nine-month capex of $1,299M
- the $639M customer deposits and incentives line and the $500M warrants
- margins of 22.4% and 17.9%; growth of 44%; core sales of $5.08B
- incremental margins of 35.6% (nine months) and 32.6% (Q3)
- the $3B AT&T and up to $6B Meta agreements

**Differences:**

| Item | Template | Rebuilt | Read |
|---|---|---|---|
| Customer funding of capex | 87.7% = (639 + 500) ÷ 1,299 | 115% = (1,000 deposit + 500) ÷ 1,299; also 49.2% = 639 ÷ 1,299 | **Material.** The rebuilt briefing ties a $1.0B deposit to NVIDIA by reading two filings together. It labels this Faraday's inference, but it lifts the headline ratio. Needs a human check before sign-off. |
| Optical share of core sales | 47% | 46.8% | Rounding only (2,379 ÷ 5,080 = 46.8%). |
| Sales series start | Q1 2025, $1,355M, +76% | Q4 2024, $1,368M, +74% | Different starting quarter; both correct. |
| Left out of the rebuild | Q3 capex $545M, 14.8% early-2025 margin, $2B at-the-market programme, $585M Wilmington expansion | — | Coverage, not error. The share-sale programme is a real omission for the investor persona. |

## Rule findings

These are proposed in `docs/bl4/g1-rules.md` ("Proposals from the BL4-05 pilot"), for Myke to rule on before the
7 Dec freeze. Renderer findings are fixed in PR #66.
