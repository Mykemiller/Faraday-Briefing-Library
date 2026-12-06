# BL4-06 batch, 2026-12-05 (FDY-574)

Run 18:51–20:58 CT by the BL4 orchestrator. The batch size was 10, up from the default 6, to win back two idle days.
Each company was run by a sub-agent following `agent-brief.md` and `2026-12-05-env-brief.md`, up to three at a time.

## Result: 10 passed of 11 attempted; queue total 47 of 100 (on pace)

| Rank | Company | G1 | Validator runs | bl4_briefs | Note |
|---|---|---|---|---|---|
| 42 | Arista Networks | PASS | 3 | dd318ba2 | Attempt 1 failed: number_mismatch ×5 |
| 43 | KKR | PASS | 2 | 596f9165 | Results exhibits are image-only, so the 10-Q and 10-K tables were used |
| 44 | Goldman Sachs | PASS | 2 | 6f3a5d00 | Bank substitutes for the capex framing are stated in the formulas |
| 45 | GE Vernova | PASS | 2 | 6e990137 | Attempt 1 failed: number_mismatch ×14 |
| 46 | Tesla | PASS | 2 | 56c9ea68 | — |
| 48 | Dominion Energy | PASS | 1 | c032ecda | — |
| 49 | Cushman & Wakefield | PASS | 2 | 5ecfb5f0 | — |
| 50 | NextEra Energy | PASS | 1 | 7105bbc8 | — |
| 52 | Vodafone | PASS | 1 | 96298a79 | Pack thin (no company_cik row); built from SEC 6-K text |
| 53 | Hitachi | thin | 0 | — | No SEC filings since 2025-01-31; no results releases in artifacts |
| 54 | Ericsson | PASS | 1 | 6342e003 | Replaced Hitachi |

## Checks and status
- **Verification:** the orchestrator re-ran `validate-spec.mjs` on every passing spec (10 of 10 PASS). Each briefing was
  loaded from the public repo by `load-from-repo.mjs`, and the database checked the html and spec md5 before inserting.
  Every company has exactly one `bl4_briefs` row.
- **Status:** all `briefings` rows are still `planned`; none was published.
- **Skipped and left queued as private newsroom-only:**
  - Nscale, Huawei, Crusoe and Firmus, as instructed.
  - Vantage Data Centers, Databricks and DeepSeek, under the same rule.
- **Not retried:** OpenAI.
- **Parallel session:** another session, not this batch, ran Nscale (PASS, bl4_briefs 22ef40a4), Vantage, Firmus and
  Crusoe (all thin) between 20:04 and 20:30 CT. Nscale is included in the total of 47.
- **Queue at close:** g1_pass 47, queued 48, thin 4, g1_fail 1, reserve 20.

## Environment notes
- This container has no internet. SEC text came through `public.artifact_body_sec_http_get`.
- The env brief's strip regex `(?is)<script.*?</script>` erases Workiva documents in Postgres. Use `<script[^<]*</script>` instead.
- Logo tooling is not deployed: there is no `bl4_load_logo` and no `load-logo.mjs`, and `bl4_logos` is empty. Every logo is null.

## Rule and tooling findings (no rule changed; G1 is frozen)
- **P8:** standard passes attached to deep or profile rows for KKR, GE Vernova, Tesla, Dominion, NextEra and Ericsson.
- **P3:** release tables in bare millions cost 27 to 49 identity entries per briefing.
- **P5:** negative values had to be written as positive amounts.
- **P6:** the 1% tolerance forced extra precision (2.24%, 3.35%, 3.15%).
- **Units attached to digits:** values such as "300MW" and "4MW" are read as labels and are never checked.
- **Renderer:** every page carries "Corning Optical template" in an inlined JS comment and the company_uid in the
  embedded spec JSON. Neither is visible on the page.
