# BL4 logo contract

How a company logo reaches the cover of a BL4 briefing (FDY-571).

## Who writes what

| Step | Owner | Writes |
|---|---|---|
| 1. Source and clean the logo | Myke's separate logo process | one row per company in `public.bl4_logos` |
| 2. Attach it to the spec | the briefing session, at render time | `spec.logo` |
| 3. Draw it | `scripts/bl4/render.mjs` | the `#cover-logo` slot on the cover |

`public.bl4_logos` (created by BL4-01, FDY-569):

| Column | Meaning |
|---|---|
| `company_uid` | `companies.company_uid` (primary key) |
| `mime` | `image/svg+xml` preferred; otherwise `image/png` |
| `data_base64` | the image bytes, base64-encoded, no `data:` prefix |
| `source_url` | where the logo came from, for audit only; never rendered |
| `updated_at` | when the row was last written |

## At render time

The session reads the row and sets:

```json
"logo": { "src": "data:<mime>;base64,<data_base64>", "alt": "<companies.canonical_name>" }
```

```sql
select 'data:' || mime || ';base64,' || data_base64 as src, c.canonical_name as alt
from public.bl4_logos l join public.companies c using (company_uid)
where l.company_uid = '<company_uid>';
```

No row means `"logo": null`. The cover then shows the dashed 3.5 in × 1.75 in slot with the company
name, so a missing logo is visible at sign-off and never breaks the page.

## Rules

- **Data URIs only.** The schema requires `logo.src` to match `^data:image/`, and the renderer ignores
  anything else. A remote image URL is not accepted because the published page cannot load remote
  images.
- **Format.** SVG preferred. A PNG must be at least 1,050 px wide (3.5 in at 300 dpi) with a
  transparent background.
- **Fit.** The slot is 3.5 in wide by 1.75 in high on the forest-green cover; the image is scaled with
  `object-fit: contain` and left-aligned. Supply a version that reads on dark green (a light or reversed
  mark).
- **Size.** Keep `data_base64` under about 200 KB so the page stays light; the whole briefing is one
  self-contained file.
- `source_url` is for audit. It is never put in the page.
