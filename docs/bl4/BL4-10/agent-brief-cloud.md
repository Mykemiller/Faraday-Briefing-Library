# BL4-10 cloud-session overrides (FDY-581, 2026-12-03)

Every BL4-10 sub-agent (companies, states, Theme, Domain) follows its lane brief **plus these overrides**.
They exist because this run is in a cloud container, not on Myke's Mac.

## Workspace
- Repo: `/home/user/Faraday-Briefing-Library` (branch `claude/hopeful-gates-wfagp1`, already checked out,
  `npm install` done). **Do not commit, push, switch branches or touch other subjects' folders.** The
  orchestrator commits.
- Supabase project ref `ycadmmngkdhvpcsrcuaq` via the Supabase MCP (`mcp__Supabase__execute_sql`; load with
  ToolSearch `select:mcp__Supabase__execute_sql`). Never DELETE, DROP, TRUNCATE or run DDL. Never set
  `briefings.status = 'published'`. Never scan `sec_filings` without a `company_uid`/`cik` filter.
- Timestamps: `TZ=America/Chicago date "+%Y-%m-%d %H:%M CT"`.

## Fetching sources (the container's own network reaches almost nothing)
`node scripts/bl4/fetch-doc.mjs` returns `unavailable` here for every host. Fetch through the database instead:

- **sec.gov** (EDGAR) — only via `public.artifact_body_sec_http_get(url)` (other helpers get 403 from SEC):
  ```sql
  with r as (select public.artifact_body_sec_http_get('<https://www.sec.gov/Archives/...>') j)
  select j->>'status' st, length(t) len, substr(t, <skip>+1, 60000) body from r,
  lateral (select btrim(regexp_replace(replace(replace(replace(regexp_replace(regexp_replace(regexp_replace(
     j->>'content','(?is)<script[^>]*>.*?</script>',' ','g'),'(?is)<style[^>]*>.*?</style>',' ','g'),'<[^>]+>',' ','g'),
     '&nbsp;',' '),'&#160;',' '),'&amp;','&'),'\s+',' ','g')) t) x;
  ```
  Page through long documents with `<skip>` in 60,000-character steps. Filing URLs: `public.sec_filings`
  (`source_url`, `primary_document`, `form_type`, `filing_date` for the company's `company_uid` or `cik`);
  filing folder index: `https://www.sec.gov/Archives/edgar/data/<cik>/<accession-without-dashes>/index.json`
  (exhibit 99.1 lives there). EDGAR atom list: `...browse-edgar?action=getcompany&CIK=<cik>&type=8-K&count=10&output=atom`
  (count must be 10 or more).
- **Everything else** — `select * from public.rb_fetch_text('<url>', 60000, <skip>)` returns
  `(http_status, note, body)` with HTML stripped. Reachable (tested): issuer IR sites, globenewswire.com,
  eia.gov, ercot.com, state legislature sites (lis.virginia.gov, capitol.texas.gov), clerk.house.gov
  (MemberData.xml), senate.gov (senators_cfm.xml), nga.org. Blocked: businesswire.com, prnewswire.com,
  congress.gov, legiscan.com (403). For blocked hosts use the stored copy in `public.artifacts.raw_content`
  (match on url) and say so.
- **PDF-only sources** (e.g. results releases published as PDF): the Schneider run fetched them through
  `public.abf_http_get` via the `https://r.jina.ai/<pdf url>` reader and stored the text server-side with
  INSERT…SELECT, sha256-checked. Use that route when `rb_fetch_text` returns nothing usable.
- Send Albert the exact `albert-text.mjs` output (do not hand-condense figure rows).
- Save what you fetch to `<subject folder>/raw/<name>.txt` with the Write tool. Evidence excerpts are
  **verbatim** from those files. The evidence `_note` must say: "fetched via the Supabase http extension
  (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace
  collapsed". Keep raw files under ~200 KB each (trim to the relevant pages).

## Albert peer review (new, every briefing)
Follow `docs/bl4/BL4-10/albert-rubric.md`: after the local validator passes and **before** `record-g1.mjs`,
run up to 3 Albert rounds via `mcp__Vercel__generate_ai_gateway_text` (team `team_JS3rgFwySt8w8yds7fAh1KeM`,
model `google/gemini-2.5-flash`). Pass the SYSTEM block verbatim and the output of
`node scripts/bl4/albert-text.mjs <spec.json>`. Save `albert-r<N>.json`. Fix honestly, re-validate, repeat.
Target >= 85. Report every round's score.

## Database writes: who does what
- **You:** run the SQL printed by `record-g1.mjs` once (final attempt) and read back the `briefing_reviews` row;
  update the queue / briefings row as your lane brief says; write the Notion log lines.
- **You do NOT insert `bl4_briefs`.** Emitting a 170 KB page through the connector is slow and error-prone.
  Instead write `<subject folder>/load.json`:
  `{"subject_key","company_uid"|null,"briefing_id","version","tier","as_of","g1_result":"PASS",
    "briefing_review_id","html_path","spec_path","html_md5","spec_md5","albert_final_score","albert_rounds"}`
  (md5 via `md5sum`). The orchestrator commits, pushes and loads each page from the public repo with an md5
  check (the BL4-08 public-repo `http_get` pattern), then sets `bl4_briefs`.

## Notion status log
Page `41389a0c1680803dbb99e929c19d402d` ("Briefing Library V2.0 Regeneration Status Log"). Append with
`mcp__Notion__notion-update-page`, `command: insert_content`, no position (appends at the end), one paragraph
line per gate, exactly:
`YYYY-MM-DD HH:MM CT · <subject> · <companies|jurisdiction|theater|sector> · <standard|deep> · <PACK|SPEC|G1-AUTO|LOGO|RENDER|REVIEW-Q> · <PASS|FAIL|PARKED> · <one sentence>`
(REVIEW-Q is written by the orchestrator after loading.)

**Update 2026-12-03 00:00 CT: sub-agents do NOT call Notion.** Their Notion tool calls stop for a human
permission prompt, so this unattended run would stall. Write every gate line, in the exact format above, into
`run.md` under a heading `## Notion lines` and list them in your report; the orchestrator posts them.

## Report back (<= 250 words)
Subject, final G1 result and attempts, blocker codes per attempt, Albert score per round, minutes, body words,
figures, DB rows written (briefing_reviews id, queue/briefings status), load.json path, and rule or tooling
problems with evidence. Never report success you did not verify.
