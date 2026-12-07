# BL4-06 daily batch — per-company generation brief (FDY-574)

One sub-agent runs one company end to end with this brief. Written 2026-12-02 by the BL4 orchestrator.

## Environment
- Repo worktree: `/Users/mykemiller/Documents/current-project/wt/fbl-bl4-06` (branch `claude/fdy-574-bl4-06-day1`,
  current main incl. template v2 and the v2 renderer). Run all commands there. Do not commit, push or switch branches.
- Supabase project ref `ycadmmngkdhvpcsrcuaq`, via the Supabase MCP `execute_sql` (DML works; read results back).
  Never run DELETE, DROP or TRUNCATE. Never set `briefings.status` to `published`. Keep queries light: never scan
  `sec_filings` without a `company_uid` filter.
- Never read or write `.env*` files. No Firecrawl key exists: `scripts/bl4/fetch-doc.mjs` marks bot-walled pages
  `unavailable`; then use the pack's artifact text (`public.artifacts.raw_content`) or SEC EDGAR (`www.sec.gov/Archives`
  and `data.sec.gov` work from this machine) instead.
- Timestamps: `TZ=America/Chicago date "+%Y-%m-%d %H:%M CT"`.

## Read first
`docs/bl4/template/README.md` (template v2: section order, labelling, never-on-page list), `docs/bl4/brief-spec.schema.json`,
`docs/bl4/g1-rules.md` (all 21 codes, incl. Myke's rulings of 5 Dec 2026), `docs/bl4/render.md` (row contract), and the passing example pair
`src/tests/fixtures/bl4/corning.spec.json` + `corning.evidence.json` (copy its shape exactly — derived entries, row shapes,
unit_economics, personas, profit_pool, weighted velocity, method strings).

## Steps
Output folder: `docs/bl4/batches/<slug>/` (slug = lowercase company name, e.g. `nvidia`).

1. **PACK.** `select public.bl4_build_pack('<company_uid>')` (returns JSON incl. `pack_id`, `status`, `counts`, `items`,
   `primary`, `velocity`). Save it to `pack.json`. If `status` = `thin`: `update public.bl4_company_queue set status='thin',
   note='BL4-06 <date>: pack thin (<counts>)' where company_uid=…`, log PACK · PARKED, and stop.
2. **PRIMARY TEXT.** Fetch the latest four results releases (8-K exhibit 99.1 or the issuer's release; 10-Q/10-K for
   capex and cash-flow lines) and any counterparty announcement you lean on, with `node scripts/bl4/fetch-doc.mjs <url>`
   (or programmatically via its `fetchDoc` export). Build `evidence.json`: `{ "_note": "...", "S1": "<verbatim text>", … }`.
   Evidence text must be **verbatim** excerpts of the fetched or artifact text (trim to the relevant passages, keep numbers
   exactly as written). Never paraphrase into evidence.
3. **SPEC.** Write `spec.json` yourself, matching the schema and template v2, Standard tier, `as_of` = today:
   - Thesis 30–90 words: what Faraday thinks and why it matters now. Punchline 12–40 words carrying the commercial
     implication (not a description).
   - Sections in template order: order book / main commercial story; the numbers; unit economics; capacity/operations and
     the value chain (where the company plays); peers; market dynamics; what would change this view. Section 03 heading
     must include "Unit economics".
   - **Peers (rulings 5 Dec 2026).** The peers figure lists 3 to 6 other companies chosen for fit (you may add one row for
     the subject with `self: true`). Group them under at least two layer labels that fit the company (free labels, e.g.
     "GPU and accelerators" / "Networking"; state them). Compare on **revenue and market share**: every row carries
     `revenue` (the latest reported quarter of the segment that sells into the same layer, as written, with `currency`),
     `revenue_period` and `revenue_cites`, plus `market` (the market named), `market_share` and, when the share is a
     figure, `share_period` and `share_cites`. When no cited source gives a share, write `"market_share": "not disclosed"`
     — never estimate one. `growth` is optional (with `growth_basis` when given).
   - **Corning is not used as a comparison in other briefings.** No Corning row in any other company's peers or profit
     pool figure, and no prose comparing the company against Corning. A real supply relationship (Meta's fiber agreement
     with Corning) is the company's own story and stays. G1 code `comparison_excluded`.
   - Figures: `where_they_play`, `signal_velocity` (weighted rows from the pack — see below), `unit_economics_bridge`,
     `profit_pool`, `peers`, plus `financials` and/or `agreements_timeline` (≥4 figures, each ≥3 rows).
   - **Unit economics:** incremental margin, capex-to-sales, incremental return on capital (estimate, same-period basis,
     formula shown), customer funding if disclosed, ≥2 absorption scenarios (estimates). **Never invent a number.** A
     company that files no audited statements (private) sets `unit_economics.audited_statements: false` and may mark
     `capex_to_sales` and `incremental_roic` `"kind": "not_disclosed"` with a `reason` (value "Not disclosed"); it must
     then carry at least one reported financial metric and a `funding_runway` metric (funding raised or cash runway,
     with a number). If even that is not in the sources, G1 fails `unit_economics_missing`: park it (a valid finding).
   - **Weighted velocity:** per month Jan–latest from the pack items: tier weight 1.0 issuer/partner release or filing,
     0.6 named trade/business publisher, 0.25 aggregator or stock-commentary site; theme from headline (operating =
     contracts/capacity/results; market = share price/ratings/offering; other). **Each issuer or partner domain counts
     once per day** (P10). Classify the items (`{date, url, tier, theme}`) and compute the rows with
     `node scripts/bl4/velocity.mjs <items.json> --from YYYY-01 --to YYYY-MM`; put its `method` text in `method`. Rows:
     `{month, raw, weighted, by_theme:{operating, market, other}}`. Source = the pack (`faraday:evidence-pack/<pack_id>`,
     tier VRF) with the computed table as that source's evidence text.
   - Take: overall position a buyer could act on, basis, confidence, ending with "This is market intelligence, not
     investment advice."; three persona implications (hyperscale_procurement, institutional_investors, competing_vendors),
     each ≥25 words and cited.
   - Watch: ≥3 triggers dated after `as_of`; estimated dates marked.
   - Every paragraph, tile and figure cites source ids; VRF only for the issuer's or counterparty's own release/filing,
     SRC for any secondary publisher; "up to" values are ceilings. Every computed number goes in `derived` with an
     arithmetic formula and inputs that appear in their named source. Plain words; no internal codes; nothing from the
     never-on-page list.
4. **G1.** `node scripts/bl4/validate-spec.mjs docs/bl4/batches/<slug>/spec.json docs/bl4/batches/<slug>/evidence.json`.
   On FAIL fix the spec against the blockers (never by weakening evidence or inventing numbers) and re-run — at most
   **three attempts total**. Then `node scripts/bl4/record-g1.mjs <spec> <evidence>` and execute the printed SQL via MCP
   (exactly once, for the final attempt). Read back the inserted `briefing_reviews` row.
5. **RENDER (PASS only).** If `bl4_logos` has a row, set `spec.logo`. `node scripts/bl4/render.mjs --spec <spec> --out
   docs/bl4/batches/<slug>/briefing.html`. Insert into `public.bl4_briefs (company_uid, briefing_id, version, tier, as_of,
   spec, html, g1_result)` (briefing_id/version from the briefing_reviews row; use dollar-quoting for spec/html). Set the
   queue row `status='g1_pass'`, `attempts=<n>`, `last_run=now()`. On final FAIL: `status='g1_fail'`, note = blocker codes.
6. **LOG.** Append one Notion line per gate to page `41389a0c1680803dbb99e929c19d402d` (Notion `notion-update-page`,
   command `insert_content`, position end):
   `YYYY-MM-DD HH:MM CT · <Company> · companies · standard · <PACK|SPEC|G1-AUTO|RENDER> · <PASS|FAIL|PARKED> · <one sentence>`.
7. **Write `docs/bl4/batches/<slug>/run.md`:** start/end times, pack counts, sources (VRF/SRC counts), each G1 attempt's
   blockers, final result, body words, anything that felt like a rule problem (too strict/too loose) with evidence.

## Report back (≤250 words)
Company, final G1 result and attempts, blocker codes per attempt, minutes taken, body words, figures, DB rows written
(briefing_reviews id, bl4_briefs id, queue status), and rule-problem observations. Do not report success you did not verify.

## Lessons from the BL4-05 pilot (read before writing the spec)
- 45 of 48 pilot blockers were `number_mismatch`. Every number in prose, tiles, figures, the thesis, the punchline, the
  change-view texts and `derived` must appear in the cited evidence text (the thesis, punchline and change view may use
  any source, like the Take). Since 5 Dec 2026 G1 accepts normal display rounding (the larger of 1% and half the last
  digit shown: "2.5%" covers 2.53%), a scaled match where the passage says "(in millions)" or "(in billions)", and a
  positive amount for a negative figure only when the text says loss, decline or down; signs must otherwise agree.
  SEC form names ("10-Q") and dates without a year are labels. Scenario assumptions ("a 10% fall", "if sales fell 25%")
  are exempt. Keep evidence excerpts long enough to contain every number you cite from them.
- Punchline ≤ 40 words. No empty section headings (a continuation section has an empty `kicker`, never an empty `heading`).
- Check public/private status on EDGAR yourself; the queue's flags can be stale (Anthropic and SpaceX were listed).
- If the pack is thin because filings are missing but the company has a CIK in `company_cik`, you may load them with
  `select public.fn_sec_refresh_tracked_issuers(false,'manual:FDY-574 <slug> pack',array[<cik>]::bigint[])`, then rebuild the pack once.
- Byline: `Faraday Intelligence`.
