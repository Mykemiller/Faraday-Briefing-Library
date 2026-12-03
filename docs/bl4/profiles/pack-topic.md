# Evidence pack — Theme (theater) and Domain (sector) (`bl4-topic-1`)

Built by `public.bl4_build_topic_pack(p_briefing_id uuid, p_persist boolean default true) returns jsonb`
(migration `supabase/migrations/20261203053842_bl4_10_topic_pack.sql`). Input is a `briefings.id` whose
`briefing_type` is `theater` or `sector`. Until the migration is applied, rebuild with
`docs/bl4/profiles/pack-rebuild.sql` (pg_temp, writes nothing). Packs built 2026-12-03:
`docs/bl4/topics/capital-concentration/pack.json` (T-004) and `docs/bl4/topics/chips-density/pack.json`
(D1); why those two: `docs/bl4/topics/selection.md`.

## The one rule

**The pack is VRF for counts, breakdowns and velocity only.** A figure built from them (signals per month,
share by sub-domain, companies by signal count) may cite the pack as a Faraday database aggregate. **Every
factual sentence must be cited to the primary text at an item `url`**, fetched and saved as an excerpt.
`framing` is Faraday's own one-line reading of a signal — useful for choosing what to read, **never** a
citable fact and never quoted as one.

## Scope — which signals belong to the topic

| Briefing type | Scope rule (`scope.rule` in the pack) |
|---|---|
| `theater` | `briefings.theme_tags` (e.g. `{T-004}`). A signal is in scope when `signals.theme_tags` names a theme, **or** one of its `subdomain_tags` is a `faraday_subdomains` row whose `theme_tags` names the theme. `signals.theme_tags` is empty on nearly every row, so the sub-domain map does the work. |
| `sector` | `briefings.sector_id` (e.g. `D1`). In scope when `signals.domain_tags` contains it, **or** any `subdomain_tags` entry starts with `D1.`. If the row also has `thread_id`, scope narrows to that thread. |

Signals with `review_status = 'rejected'` are excluded. Window: 180 days (items, breakdowns, companies);
velocity: 12 calendar months. The earliest `signals` row is 2026-06-20, so early velocity months are zero
by construction.

## Status (thin rule)

`status = 'thin'` when `counts.usable_sources < 15` (distinct URLs of items that carry a title). Both packs
built on 2026-12-03 are `ok` (148 and 147).

## Fields

| Field | Meaning |
|---|---|
| `pack_version` | `bl4-topic-1`. |
| `subject_type`, `subject_key` | `theater` + theme code (`T-004`; several joined with `+`) or `sector` + domain code (`D1`). |
| `briefing_id`, `briefing_title`, `briefing_tier`, `briefing_status` | The existing `briefings` row. |
| `window`, `built_at`, `status`, `thin_rule` | As named. |
| `counts` | `usable_sources`, `signals_180d`, `signals_12m`, `distinct_headlines_180d`, `distinct_artifacts_180d`, `items_in_pack`, `companies_tagged`, `companies_in_pack`, `subdomains_in_scope`, `related_briefings`, `caps`. |
| `scope` | `mode` (`theme` / `sector` / `sector_thread`), `themes[]` (code, name, tagline), `domain` (code, name, type, short_desc), `thread`, `subdomains[]` (code, display name), `rule`. |
| `breakdowns` | `by_subdomain` (top 30, with names), `by_domain` (all, with names), `by_conviction` (High / Medium / Low). A signal carries several tags, so breakdown counts sum to more than `signals_180d`. |
| `companies[]` | Top 25 companies tagged on in-scope signals: `company_uid`, `name`, `company_type`, `ticker`, `hq_country`, `signals_180d`, `latest_signal_date`, `latest_headline`, `latest_url`, and `bl4_pack` (status, built_at, usable_sources of the latest BL4 company pack, when one exists). Use it to name the players and to link company briefings; a company's role must still be cited from a primary source. |
| `velocity[]` | Per month: `signals`, `distinct_artifacts`. |
| `related_briefings[]` | Other planned/published theater, sector and thread rows that share the scope (for cross-links): id, title, type, status, sector_id, thread_id. |
| `items[]` | Up to 150 signals, de-duplicated by headline (`bl4_headline_key`; direct URL preferred over news.google.com), High conviction first, then newest. Each: `kind='signal'`, `title`, `url`, `date` (event date, else published, else fired), `publisher`, `conviction`, `framing` (≤300 chars, not citable), `domains`, `subdomains`, `company_uids`, `signal_id`, `artifact_id`. |
| `use` | The VRF rule, in the pack itself. |
| `pack_id`, `persisted`, `persist_note` | Set when `p_persist = true` and the BL4-10 subject columns exist. |

## How generation agents use it

1. Read `status`. Thin → park (`PACK · PARKED`). Otherwise log `PACK · PASS` with `usable_sources` and
   `signals_180d`.
2. Build the shape of the argument from `breakdowns` and `velocity` (which sub-domains carry the theme,
   whether it is accelerating). These are the only pack-sourced figures.
3. Choose items as leads — High conviction and recent first — fetch each primary record, save excerpts, and
   cite only what an excerpt says, dated on or before `as_of`.
4. Use `companies[]` and `related_briefings[]` for names and cross-links, never as evidence on their own.
5. Use the public vocabulary only: Theater, Sector, Thread, Signal.
