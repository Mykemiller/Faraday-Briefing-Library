# BL3-12 baseline run, Phase A (FDY-340), 2026-12-01 CT

**Outcome: 0 of 10 briefs reached the sign-off queue. Nothing was signed or published.** Phase A
stopped at G2 because the Profile generator cannot produce what the G2 rubric scores.

## Run environment (FDY-336)

Ran from a local Mac with an env file Myke created; no values were read or logged.
`node scripts/ops/check-run-env.mjs`:

```
FAIL a env-names        missing: NOTION_TOKEN
PASS b service-key      no wrapping quotes; JWT ref=ycadmmngkdhvpcsrcuaq
PASS c supabase-rest    GET /rest/v1/briefings → 200
PASS d notion-egress    api.notion.com answered HTTP 403
SKIP e notion-page      NOTION_TOKEN absent
PASS f anthropic-egress api.anthropic.com answered HTTP 404
SKIP g node-proxy       HTTPS_PROXY not set (no proxy to honour)
```

NOTION_TOKEN was left out by Myke's choice. Status lines printed to stdout and were relayed to the
status page through the Notion MCP. Two notes:

- **Vercel sensitive variables cannot be read back.** `vercel env pull` returns an 11-character
  placeholder for `SUPABASE_SERVICE_ROLE_KEY`, `ANTHROPIC_API_KEY` and `CRON_SECRET`, so Vercel is
  not a usable source for the run environment.
- **The Anthropic key is not scoped to a workspace.** Every Messages call returns 400 asking for
  an `anthropic-workspace-id` header, so `--panel api` cannot run. G2 ran as independent reviewer
  sessions instead (`--panel emit` → 8 sessions → `--panel import`), which is decision 5's route.

## Selection

Census (writes nothing): 43 companies and 4 institutions clear the 6-Signal floor. The 10 densest
are all **Deep** tier (AMD 52, Amazon 47, Meta 47, NVIDIA 44, …). Decision 1 makes the baseline
Profile tier, so this branch adds `--tier` to `scripts/lanes/run.mjs`. With `--tier profile
--quota 10` the lane selected exactly 10 floor-clearing Profiles; no State Standard fallback was
needed.

## Gates

| Brief | id8 | Drafted | G1 | G2 (profile-light, one expert) |
|---|---|---|---|---|
| Huawei | 139cbdf4 | v2, 2 pp, 8 src | PASS | FAIL: thesis 1, evidence 3, watch 1; 1 factual |
| IREN | a9713340 | v2, 2 pp, 7 src | PASS | FAIL: thesis 1, evidence 2, watch 0; 1 factual |
| SpaceX | 07e52875 | v2, **3 pp** | FAIL (page range 2–2) | n/a |
| Marvell Technology | 11b1c96e | v2, 2 pp, 7 src | PASS | FAIL: thesis 2, evidence 3, watch 2 |
| Nokia | afe048bb | v2, 2 pp, 7 src | PASS | FAIL: thesis 2, evidence 3, watch 0 |
| SK hynix | fc7ebab6 | v2, 2 pp, 7 src | PASS | FAIL: thesis 2, evidence 3, watch 1; 1 factual |
| Tesla | b0e924fa | v2, 2 pp, 7 src | PASS | FAIL: thesis 1, evidence 2, watch 0; 2 factual |
| Samsung Electronics | 115da3ea | v2, 2 pp, 7 src | PASS | FAIL: thesis 1, evidence 2, watch 0; 1 factual |
| Morgan Stanley | ebe89af5 | v2, 2 pp, 7 src | PASS | FAIL: thesis 2, evidence 3, watch 1 |
| Constellation Energy | cdbdbb69 | v2, 2 pp, 7 src | FAIL (internal_code_in_body) | n/a |

G3 did not run, because no draft passed G2. Every G2 FAIL is recorded in `briefing_reviews` and requeued
with `required_edits`. **No second attempt was made**: a regenerated draft from the same composer
would fail again and park (decision 6).

## Root cause

Profiles are exempt from the BL3-08 thesis writer (`generate.mjs`: "Profiles are exempt") and from
polish (`llm.mjs`: "profiles are never polished"). The Profile composer emits no thesis lead and no
What to watch section. G2 scores `thesis_clear` and `what_to_watch_useful` on every tier, so a Profile
fails G2 by construction. The reviewers also hit evidence-relevance problems: off-subject Signals
cited inside a Profile (Tesla's lead is about DensityAI; Nokia, IREN and Marvell carry items that
never mention the company) and "reportedly" claims stated as fact.

The fix is in the generator, not in the run: a Profile needs a one-line so-what lead and a dated
Signals-to-watch block, and evidence retrieval should drop items that do not name the subject.
Either a model writer (which needs a workspace-scoped Anthropic key) or deterministic composition
from `watchList()` can supply them.

## Production counts (read-only, 2026-12-01)

Before the run: briefings 0 published / 67 draft / 400 planned / 225 retired; `briefing_signoff` 0.
After: still 0 published and 0 sign-offs. `briefings_versions` +10 drafts (kind=draft, job=lane-companies),
`briefing_reviews` +10 G1 rows and +8 G2 rows.
