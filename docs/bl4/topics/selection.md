# BL4-10 Lane C — topic selection (Theme and Domain)

Picked 2026-12-03 from `public.signals`, last 90 days (`fired_at >= current_date - 90`), counted with
`COUNT(*)`. Only `briefings` rows with `status = 'planned'` were eligible.

## Theme (theater) — chosen: **T-004 The Capital Concentration** (`4ec70963-92f9-45ee-afed-499f8a6feec9`, tier deep)

A signal counts toward a theme when `signals.theme_tags` names it or one of its `subdomain_tags` maps to the
theme through `faraday_subdomains.theme_tags`. (`signals.theme_tags` is empty on almost every row, so the
subdomain map carries the count.)

| Theme | Briefing status | Signals, 90 days |
|---|---|---|
| **T-004 The Capital Concentration** | planned | **1,364** |
| T-001 The Power Reckoning | **draft** (not planned) | 1,341 |
| T-005 The Inference Economy | planned | 1,307 |
| T-002 The Thermal Reckoning | planned | 1,029 |
| T-006 The Sovereign AI Race | planned | 619 |
| T-003 The Consent Crisis | planned | 431 |
| T-007 The New Energy Stack | planned | 405 |

T-004 leads the planned rows. The ticket's default (Power Reckoning) is 23 signals behind and its row is
`draft`, not `planned`, so it was not eligible. The top three are within 4% of each other — **Myke may
prefer T-001** (promote its row to `planned` first) or T-005.

## Domain (sector) — chosen: **D1 Chips & Density** (`fabbed91-2811-4664-b2e7-1e3ac8015377`, tier standard)

Two counts are shown: `domain_tags` only, and domain-or-subdomain (`domain_tags ? D` or any
`subdomain_tags` entry starting with `D.`), which is the scope rule `bl4_build_topic_pack` uses.

| Domain | Status | Domain-or-subdomain, 90 days | `domain_tags` only, 90 days |
|---|---|---|---|
| **D1 Chips & Density** | planned | **1,142** | 622 |
| D22 Industry Media & Analyst Coverage | planned | 688 | **675** |
| D5 Hyperscaler Activity | planned | 681 | 194 |
| D12 Networking & Interconnect | planned | 594 | 243 |
| D14 Real Estate & Site Selection | planned | 587 | 91 |
| D2 Power Architecture: 800V DC (ticket default) | planned | 444 | 259 |
| D4 M&A & Capital Markets | planned | 433 | 234 |
| D6 New Entrants | planned | 383 | 307 |
| D3 Grid & Regulatory | planned | 327 | 165 |

D1 leads on the scope rule by a wide margin. On `domain_tags` alone D22 (Industry Media) edges it, but D22 is
a meta-domain about coverage itself and makes a weak public briefing, so D1 was chosen. The ticket default D2
is sixth.

## Packs built (pg_temp, `p_persist = false`, 180-day window)

| Slug | Briefing | Status | Usable sources | Signals 180d | Distinct headlines | Companies tagged | md5 of pack.json |
|---|---|---|---|---|---|---|---|
| `capital-concentration` | T-004 theater | ok | 148 | 1,612 | 1,572 | 367 | `47642ac7d15b97b4889669f68b43046f` |
| `chips-density` | D1 sector | ok | 147 | 1,385 | 1,336 | 313 | `3da0bc03e02b8b0304849e31862e4e29` |

`signals_12m` equals `signals_180d` for both: the earliest `signals` row is 2026-06-20, inside the 180-day
window, so the 12-month velocity series has leading zero months by construction, not because the topic was quiet.
