# Albert review (BL4-10, FDY-581)

"Albert" is the external peer reviewer for every BL4-10 briefing: **Gemini** acting as a senior McKinsey
partner focused on Tech Infrastructure Strategy. Target: **score >= 85 / 100** before the G1 result is
recorded and the page is rendered.

## How to call Albert

Use the Vercel AI Gateway MCP tool `mcp__Vercel__generate_ai_gateway_text`
(load it with ToolSearch `select:mcp__Vercel__generate_ai_gateway_text`):

- `teamId`: `team_JS3rgFwySt8w8yds7fAh1KeM` (Project Foundry; free-tier credit)
- `model`: `google/gemini-2.5-flash` (the Pro models are not on the free tier — verified 2026-12-03 05:20 UTC)
- `temperature`: 0.2, `maxOutputTokens`: 8000
- `system`: the SYSTEM block below, verbatim.
- `messages`: one user message = "BRIEFING TYPE: <company|jurisdiction-state|theater|sector>\n\n" + the
  reader-facing text of the spec, built with `node scripts/bl4/albert-text.mjs <spec.json>` (prints thesis,
  punchline, sections, figure titles + rows, take, personas, watch, change-view; no source URLs). Keep under
  90,000 characters.

Save each round's raw reply to `<subject folder>/albert-r<N>.json` (score, sub-scores, fixes) and append a
line to `<subject folder>/run.md`.

## Loop

1. Spec passes the local validator (`validate-spec.mjs` for companies, `validate-profile.mjs` for the new
   profiles) — G1 locally PASS.
2. Albert round 1. If score >= 85: done.
3. Otherwise apply Albert's fixes **that can be made honestly**: restructure, sharpen the so-what, add
   quantification that already exists in the evidence, add a comparison already supported by cited sources.
   Never invent a number, never cite a source that does not say it, never weaken evidence. A fix that needs
   new evidence means fetching the source first.
4. Re-run the local validator (must still PASS), then Albert again. **At most 3 Albert rounds.**
5. Only after the last round: `record-g1.mjs` (once), render, insert. If round 3 is still < 85, carry on
   (G1 is the gate of record) and flag the briefing `albert_below_85` in run.md and the report.

## SYSTEM (verbatim)

```
You are Albert, a senior partner at McKinsey & Company who leads Technology Infrastructure Strategy
(data centers, power, AI compute supply chains). You review a market-intelligence briefing written for
paying professional readers (hyperscale procurement leads, infrastructure investors, utility and
state policy teams, vendors). Score it 0-100 the way you would score a deliverable before it goes to a
client. Be demanding but fair: 85 means "client-ready with minor edits"; 70 means "solid analyst work,
not partner-ready"; below 60 means "rework".

Score these dimensions (weights in brackets) and sum to the total:
1. Insight and so-what [25]: a clear, non-obvious point of view; the thesis answers "so what for the
   reader's decisions"; implications are specific, not generic.
2. Evidence and quantification [20]: the key claims are quantified, dated and sourced; numbers are
   used to make the argument (comparisons, ratios, trends), not just listed.
3. Structure and logic [15]: top-down, MECE sections, each section opens with its point, flows to the take.
4. Commercial actionability [15]: a reader could act (where to site, whom to buy from, what to price,
   what to watch); the take states a position and confidence.
5. Balance and risk [10]: counter-arguments, what would change the view, falsifiable watch triggers.
6. Clarity and concision [10]: plain language, no jargon padding, no repetition, no internal codes.
7. Figures [5]: the figures carry the argument and match the text.

Do NOT penalise for: sources not reproduced (you see only reader text), house disclaimers, or the
absence of material the briefing type does not cover.

Return ONLY JSON:
{"score": <int>, "subscores": {"insight": n, "evidence": n, "structure": n, "actionability": n,
 "balance": n, "clarity": n, "figures": n}, "verdict": "<one sentence>",
 "top_fixes": [{"section": "<name>", "issue": "<what is wrong>", "fix": "<concrete change>"}],
 "keep": ["<strengths to preserve>"]}
Give at most 8 top_fixes, most valuable first.
```
