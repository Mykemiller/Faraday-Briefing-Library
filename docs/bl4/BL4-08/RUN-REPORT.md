# BL4-08 (FDY-576) run report — 2 December 2026

Four teaser Profiles are cut, validated, rendered, stored and waiting in Myke's sign-off queue:
**NVIDIA, Alphabet, AMD and Corning**. Nothing was signed, published or made free.

## Production changes (UTC)

| Time | Change |
|---|---|
| 22:48 | Four `briefings` rows, tier `profile`, status `planned`, type `company` (NVIDIA `39888ef7`, Alphabet `2a9ed148`, AMD `5c228515`, Corning `a2c83ea4`), each with a G1-AUTO PASS review, written by `record-g1.mjs` (one statement per Profile, `*/g1.sql`). |
| 22:50–22:57 | Four `bl4_briefs` rows, tier `profile`, `g1_result` PASS, spec and HTML: NVIDIA `49c0df12-16d7-4fb5-82fd-78975bf47421`, Alphabet `d3494642-a05a-4e33-9ca8-2344dd06fa5e`, AMD `943bcdb1-61e4-4a02-96d1-514cfff80cb7`, Corning `ac053465-fd69-43c3-90c3-60e5699003a1`. The stored HTML md5 and the stored spec (Postgres jsonb canonical md5) match the files in this folder exactly. |
| 22:59 | Four G3-XCHECK rows, reviewer `bl4-xcheck`, all PASS (`*/g3-findings.json`). |
| 23:00 | Four verification cards in `bl4_briefs.card_html`; stored md5 = `*/card.html`. |

No migration, no DDL. Checked after: `briefing_signoff` 0 rows; no briefing set to `published`;
`v_briefing_signoff_queue` still 59 rows; `estate_access_for(owner,'workbench')` usable. The DB Lane was not
needed (data writes only, outside 07:00–09:00 UTC).

## Step 1 — the four companies

Every pilot briefing with G1 PASS is a hyperscaler, a model lab, a chip maker or Corning. **No power or cooling
company has passed G1 yet**, so the spread the prompt prefers is not available (question for Myke below).

| Pick | Rank | Why |
|---|---|---|
| NVIDIA | 1 | compute / silicon |
| Corning | 10 | networking / optical (the engine's Standard, `47a5d94f`; its spec is now stored) |
| Alphabet | 2 | next-lowest rank; fact check PASS |
| AMD | 8 | stands in for Microsoft (rank 3), see below |

Microsoft could not be cut to two printed pages and still meet G1: dropping its persona cards (the only
trim that fits it to two pages) leaves 444 body words, under the 450 minimum. Meta (4), Anthropic (6), Amazon
(7) and SpaceX (9) failed the BL4-07 fact check, so they are not good free samples. AMD passed it.

## Step 2 — the cut (`scripts/bl4/cut-profile.mjs`)

Deterministic and copy-only. Each Profile keeps the Standard's thesis, cover fields, four tiles, the
signal_velocity figure, the Take, the first three watch items dated after `as_of`, the derived entries those
parts use and **only the sources those parts cite, under their Standard ids** (S1, S2, S9 … so every cite
traces back). `unit_economics` is null. The schema needs one section and three change-view items: the cut
keeps the section the signal_velocity figure follows (market dynamics) and the three change-view items; the
Profile page prints neither. `assertSubset` refuses any string that is not in the Standard spec, and the
verification card's number diff against the Standard shows **0 changed and 0 Profile-only numbers** for all
four. Re-running the cut reproduces each `profile.spec.json` byte for byte.

## Step 3 — G1 at profile limits

| Profile | Result | Body words (450–800) | Sources kept |
|---|---|---|---|
| NVIDIA | PASS | 514 | 8 of 18 (all VRF) |
| Alphabet | PASS | 523 | 6 of 17 (4 VRF, 2 SRC) |
| AMD | PASS | 545 | 8 of 19 (all VRF) |
| Corning | PASS | 459 | 6 of 22 (all VRF) |

## Step 4 — two printed pages

With the persona cards the Profiles printed on five Letter pages; the cover alone took one, and even without
personas the body took four. Trimming the Take or the watch items could not close that gap, so the fix had two
parts:

1. **The Take is trimmed to position, basis and confidence** (persona cards dropped; G1 allows an empty list
   on a profile). Recorded in each spec's `change_log`. Watch items stay at three (G1 needs three dated
   ahead) and no source was trimmed.
2. **A Profile-only print stylesheet** in `render.mjs` (every rule scoped to `.profile`, so Standard print
   is unchanged): the cover prints as a band instead of a full page, the body is set at 70%, the figure plot
   is narrower and the source table is tighter.

Result: **all four print on two Letter pages** (`*/profile.pdf`). Measured in headless Chromium with fallback
fonts, because Google Fonts is blocked from this container; with Newsreader and Inter loaded the page count
could differ. Myke should print one before signing.

## G3 (the BL4-07 fact checker)

NVIDIA, AMD and Corning keep only issuer (VRF) sources, so they have no SRC-only claims: PASS with none.
Alphabet keeps two SRC-only claims (the market-dynamics paragraph and the first watch item, citing S15 and
S17). Both are word for word the claims the Standard check already found supported (review `96077815`), with
the same sources, so the three findings are carried over and say so in their notes. Note: the Corning
Standard (`47a5d94f`) still has no G3 row of its own; its Profile's claims are all VRF.

## Step 6 — queue position

All four appear in `v_bl4_signoff_queue` as soon as they land (G1 PASS): Corning's Profile at position 3,
because the view pins every row of a company that has a template row; NVIDIA, Alphabet and AMD at the end
(newest G1 pass). Each has its own `briefings` row, so signing a Profile does not collide with its Standard
(one sign-off per briefing version).

## Free access — not applied (the smallest additive change)

No per-briefing free flag exists: `product_meters.free` is per product, and the reader page grants full text
through `owned` (`library_entitlements`, `src/lib/catalog.ts` → `readerView`). Smallest change, for after
Myke signs:

```sql
-- 1. the flag, on these rows only (default false keeps metering unchanged for everything else)
alter table public.briefings add column if not exists free_access boolean not null default false;
alter table public.library_catalog_cache add column if not exists free_access boolean not null default false;
-- 2. after each sign-off
update public.briefings set free_access = true
 where id in ('39888ef7-3dd3-4ea0-a3d3-bd02d34f0b9b','2a9ed148-90bc-499a-ba69-535e6b40b398',
              '5c228515-6721-45eb-bb30-3ea1481753d2','a2c83ea4-bf7c-426c-983a-4cc56840af47');
-- rollback: update … set free_access = false (or rename + leave the column; never drop)
```

Code: `sync.ts` copies `free_access` into the cache; `catalog.ts` treats `free_access` as owned; the cart and
`library_checkout` skip `free_access` lines so they never cost tokens. "No login" also needs the `/library`
beta gate (`guardLibrary`, `app_registry.gate_mode`) to let anonymous readers reach these four pages. That is
an audience-gate decision (Tier 3, Myke's). Separately, the storefront renders Gamma briefings, not BL4 HTML,
so a BL4 reader route is still to be built before any of these can be read on the site.

## Questions for Myke (defaults applied)

1. Four teaser Profiles are ready for sign-off: NVIDIA, Alphabet, AMD, Corning. Default: they stay unpublished
   until you sign each one. Publishing them free means no token charge and no login.
2. No power or cooling company has passed G1. Default: the four above; swap one in when a power or cooling
   Standard passes G1 and the fact check.
3. The Profile print layout (cover band, 70% body, persona cards dropped) is new. Default: kept for Profiles
   only; Standard print is unchanged.
