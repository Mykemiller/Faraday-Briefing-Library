# BL4-04 (FDY-572): company queue and document fetcher

Measured and written 2026-12-02 on Supabase `ycadmmngkdhvpcsrcuaq`. Times are Central.

## Result

`public.bl4_company_queue` holds 120 rows, written 2026-12-02 12:27 CT (18:27 UTC) and read back:

| status | rows | ranks |
|---|---|---|
| queued | 100 | 1–100 |
| reserve | 20 | 101–120 |

Corning (`cmp_d1659d567cb4b8ac`) is rank 10. Its natural rank is 71; it was moved to rank 10 as FDY-572
requires, and every company that ranked 10–70 moved down one. Of the 100 queued companies, 73 qualify by
a `company_cik` row and 27 by a verified newsroom or investor-relations page. The full list with counts
is `docs/bl4/company-queue.csv`.

Corning's CIK was also resolved, as the BL4-01 question in the Notion log defaults: `company_cik` row
24741 (`CORNING INC /NY`, ticker GLW, confidence high, method `sec_cik_ticker_exact`), corroborated by
`sec_cik_ticker` and by `data.sec.gov/submissions/CIK0000024741.json` (latest 8-K filed 2026-12-02).
That row enrols Corning in the daily SEC refresh. Its queue row now reads `has_cik = true`. Its
`companies.website_url` stays empty: www.corning.com returns 403 to a plain fetch, so it fails the
BL3-17 website rule; the Corning newsroom page returns 200 and names the company.

## Method

1. **Ranking measure: distinct 2026 headlines** through `bl4_company_cluster`, de-duplicated with the
   same key as `bl4_build_pack` (`bl4_headline_key(title, publisher)`, artifact id when null), counted
   over artifacts linked to any entity in the company's cluster with
   `coalesce(published_at, discovered_at)` in calendar 2026. The full-text half of the pack (a phrase
   match on the canonical name) was left out of the ranking: on short names (Meta, Orange, Switch, Flex,
   Apple) it counts the word, not the company, and would reorder the list on noise.
2. **Merges** (unit into parent where the cluster shows both; a unit that reports its own results stays
   separate). The merged count is the distinct headlines over the union of the clusters, not a sum.
3. **Exclusions** (publishers and media, governments and institutions, unresolved records).
4. **Qualification**: a `company_cik` row, or a newsroom / IR page that `scripts/bl4/verify-newsrooms.mjs`
   verifies: HTTP 200 through `scripts/bl4/fetch-doc.mjs`, the URL is a news, press, media or IR page
   (`isNewsUrl`, never the bare home page), and the page names the company (BL3-17 `textNamesCompany`).
   Evidence per company: `docs/bl4/newsroom-verification.csv`.
5. `scripts/bl4/build-queue.py` ranks, moves Corning to 10, writes the CSV and prints the insert, which
   was run through the Supabase connector (`execute_sql`, insert only, `on conflict do nothing`).

Ranking query (the merge map and exclusion list are the two tables below):

```sql
with merge_map(child, parent) as (values (...)), excl(uid) as (values (...)),
x as (
  select coalesce(m.parent, cc.company_uid) uid,
         coalesce(public.bl4_headline_key(a.signal_envelope->>'title', a.signal_envelope->>'publisher'), a.artifact_id::text) hk
  from public.bl4_company_cluster cc
  left join merge_map m on m.child = cc.company_uid
  join public.artifact_entities ae on ae.entity_id = cc.entity_id
  join public.artifacts a on a.artifact_id = ae.artifact_id
  where coalesce(a.published_at, a.discovered_at) >= date '2026-01-01'
    and coalesce(a.published_at, a.discovered_at) <  date '2027-01-01')
select uid, count(distinct hk) n from x where uid not in (select uid from excl)
group by 1 order by 2 desc limit 190;
```

The 190 candidates it returned are in `docs/bl4/queue-candidates.txt` (cut-off 87 headlines; rank 120
sits at 119, so the cut-off does not bind).

### Merges

| Unit (company_uid) | Merged into |
|---|---|
| Google `cmp_c822c1b63853ed27`, Google DeepMind `cmp_2a566e4ec25cf707` | Alphabet `cmp_cafc7170ed01c2f5` |
| Microsoft Azure `cmp_7a10cc483fba2060` | Microsoft `cmp_5f532a3fc4f1ea40` |
| Red Hat `cmp_c2bac6b9e494f143` | IBM `cmp_e757fd4fedc4fe82` |
| NTT Data `cmp_f94c416cf9990fcb` | NTT `cmp_ccb3669c87b2d028` |
| Hitachi Energy `cmp_d8b15dfe47ca79d7`, Hitachi Vantara `cmp_a4b1775c5e522a20` | Hitachi `cmp_0cc1cbed16536761` |
| AEP Ohio `cmp_09657cb7acb074c5` | American Electric Power `cmp_e8e6c14755265ecb` |
| Naver Cloud `cmp_eebda75e90bde6f3` | Naver `cmp_85c9cb4478748758` |
| KT Cloud `cmp_6e4a554b6c324f14` | KT `cmp_56a58779aca54025` |
| SK Broadband `cmp_c707f2b76616559d` | SK Telecom `cmp_b7139ee8cce81748` |
| Juniper Networks `cmp_755b84fb13245868` | Hewlett Packard Enterprise `cmp_852f8601626f44eb` (511 merged) |

No separate AWS or Google Cloud company records exist: the issue's examples are already inside the
Amazon and Google clusters or are not company records. Kept separate because they report their own
results: Georgia Power (own 10-K), Siemens Energy, Samsung SDS / SDI / Electro-Mechanics / C&T,
Vodacom, LG CNS. Portfolio companies of investment firms (QTS, AirTrunk) are operating companies, not
units of Blackstone, and stay separate.

### Exclusions

| Reason | Companies |
|---|---|
| Publishers, research and data providers (cited as sources) | Gartner, Uptime Institute, Dell'Oro Group, IDC, Bisnow, AM Best, Revelio Labs, S&P Global |
| Governments, grid operators and institutions | ERCOT, PJM Interconnection, MISO, CISA, GSMA, Tennessee Valley Authority |
| Record mixes two companies | Vantage `cmp_687abcd10f4140c3` (Vantage reinsurance and Vantage Data Centers headlines; the separate Vantage Data Centers record is queued at 47) |

### Failed qualification (no CIK, newsroom not verifiable with a plain fetch)

Humain, Naver, LG CNS, Blue Owl Capital, Bharti Airtel, Perplexity, Safaricom, Zurich Insurance Group
and KT (bot wall, JavaScript-only page or timeout; Firecrawl would retry these); Lenovo, Moonshot AI,
PwC, Andreessen Horowitz, Xiaomi, Bell Canada, DayOne Data Centers, Tata Power and Singtel (home page
loads but no news or IR page verified); Claro (no home page on record; a brand of América Movil).
Re-running `verify-newsrooms.mjs` with `FIRECRAWL_API_KEY` set will re-test the first group.

## Flags for review

- **QTS Realty Trust (80)**: qtsdatacenters.com resolves to q.com; the q.com news page names QTS.
- **Siemens Energy** (not queued): siemens-energy.com resolves to omterra.com.
- **Financial firms** qualify by CIK but are mostly cited as analysts or lenders: Blackstone, KKR, Goldman
  Sachs, BlackRock, Brookfield, Aon, Morgan Stanley. Logged as a question for Myke; default keep.
- **Newsroom evidence is sometimes one article** on the company's own domain (Schneider Electric,
  Siemens, Firmus, Groq): that still shows an issuer newsroom, but BL4-05 should pull the index page.
- **Commvault (120)** is a US SEC filer with no `company_cik` row; it qualified by its blog page.

## Document fetcher

`scripts/bl4/fetch-doc.mjs` `fetchDoc(url)` → `{url, finalUrl, status, method, text, html, title, reason}`.
Plain fetch with the honest BL3-17 User-Agent first; on 401/403/406/429/451/503, a bot-challenge page,
an empty page or a JavaScript-only page it calls Firecrawl `POST /v2/scrape` (markdown) when
`FIRECRAWL_API_KEY` is set (`FIRECRAWL_API_URL` overrides the endpoint). The key is never printed or
returned. Without the key the result is `method: 'unavailable'` with the reason, and a 402 from Firecrawl
is reported as `firecrawl_credits_exhausted` so a run can flag that the month's credits are gone.

Firecrawl state at 2026-12-02 12:36 CT: api.firecrawl.dev reachable (HTTP 200); `FIRECRAWL_API_KEY`
absent from the session environment and from Supabase Vault. Logged under Questions for Myke with the
issue's default (plain fetch, blocked documents unavailable, re-run when the key exists). The Firecrawl
skill was not installed: the fetcher uses the REST API directly, so the skill adds nothing and installing
it would run a third-party installer for no gain.

## Coverage re-run (FDY-567 check, top 200 by mentions, 2026-12-02 12:36 CT)

`scripts/bl4/coverage-check.mjs` → `docs/ops/bl3-17/bl4-04-coverage.csv` and `bl4-04-coverage-summary.json`.
Nothing written to production. `scripts/companies/disclosures.mjs` needs `SUPABASE_SERVICE_ROLE_KEY`,
which these sessions do not hold, so the re-run takes the BL3-17 top-200 list (`proposed.csv`), today's
`companies.website_url` / `ir_url` for those 200 (`bl4-04-sites-snapshot.txt`, read through the
connector), and the unverified BL3-17 candidates (`review.csv`), and re-fetches through `fetch-doc`
with BL3-17's own rules (website: 200 and title / og:site_name / application-name / og:title names the
company; presentation: from the company's IR page or its sub-pages via `classifyDocLink`, own domain or
known IR CDN, first link re-fetched for 200). Firecrawl was not available (no key), so every bot-walled
page counts as unavailable.

| Measure | BL3-17 dry run (2026-12-01) | This run | FDY-572 target | Amended FDY-567 floor |
|---|---|---|---|---|
| Website filled | 139 / 200 (69.5%) | **150 / 200 (75.0%)** — 11 new via fetch-doc | 90% (not met) | ≥ 65% (met) |
| Public with an investor presentation | 34 / 142 (24%) | **60 / 142 (42.3%)** | 70% (not met) | ≥ 20% (met) |
| Public with an IR page | 63 / 142 | 73 / 142 | — | — |

The 139 already in `companies.website_url` today equals the dry run's proposed 139: BL3-17 batch 1 has
been applied. Still short of 90%: 18 companies whose only candidate is bot-walled (403, 429, challenge
or JavaScript-only page; Firecrawl would retry these), and 32 with no candidate URL at all (needs a
search step). Presentations: 32 public companies have no IR page the static fetch can find, 24 have no
home page, 13 are bot-walled and 4 list presentation links that do not return 200. The presentation
gain over BL3-17 comes from following IR sub-pages (events, results, reports) as well as the IR index.
Targets were kept at 90 / 70 as FDY-572 decides; FDY-567's floors were lowered to the measured result
on 2026-12-01 19:59 CT, so both are reported.
