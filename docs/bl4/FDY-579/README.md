# FDY-579 — Collections Director Room

**Linear:** FDY-579 (child of FDY-568, BL4). **Route:** `/library/director` (queue) and
`/library/director/<bl4_brief_id>` (reader). **Migration:** `20261203011710_fdy579_director_room.sql`,
applied 2026-12-03 01:17 UTC.

The room is the human front end for the sign-off machinery that already existed. It adds no second
queue and no second publish path:

| Need | Reused object | Added by FDY-579 |
|---|---|---|
| What is waiting | `v_bl4_signoff_queue` (BL4-07) | `v_bl_director_queue` = that view + title, live status, feedback, `director_state` |
| Sign-off row | `briefing_signoff` via `bl4_sign_brief` (BL4-07), `signed_by` = reviewer email | — |
| Publish | `briefings_version_promote` when a staged draft is ahead (BL2-07); else `briefings_version_snapshot` + the same versioned status flip `publish-batch.mjs` does | `bl_director_publish` wraps them in one transaction |
| Feedback | — (nothing existed) | `bl_director_feedback` + `bl_director_feedback_add` |
| Who may act | `estate_is_owner`, `product_access` | `bl_director_is_reviewer` |
| Audit + idempotency | — | `bl_director_actions` (one publish per `bl4_briefs` row, unique index) |

## Access (three layers, all must pass)

1. **Switch:** `DIRECTOR_ROOM=1` in the app's env. Unset ⇒ every room URL is a 404. Off production only,
   `DIRECTOR_ROOM_FIXTURES=1` opens an in-memory fixture room (the BL4-05 pilot pages under
   `docs/bl4/pilot/`; writes stay in process memory); `directorConfig` refuses it when `VERCEL_ENV=production`.
2. **Identity:** the Clerk primary email, and only when Clerk reports it verified (`viewerIdentity().verifiedEmail`).
3. **Allow-list:** `bl_director_is_reviewer(email)` = the estate owner (`estate_is_owner`) or a
   `product_access` row (`product='briefinglibrary'`, `role='director'`, active, unexpired).

The server actions re-run layers 1–3 on every click, and both RPCs check layer 3 again inside the
database. The tables, view and functions are revoked from `anon`/`authenticated` (RLS on, service_role only).

## Publish (one click, confirmed)

`bl_director_publish(bl4_brief_id, reviewer_email, 'PUBLISH')`, in order, one transaction:
allow-list → literal confirmation → advisory lock per briefing → replay if a publish action already exists →
refuse if already published, if any feedback on this version is `open`, if the latest G3-XCHECK is not
PASS, or if the live version no longer matches → `bl4_sign_brief` in the reviewer's name → promote (staged
draft ahead) or snapshot (same version) → `status='published'`, `published_at=now()` with a version guard →
copy `spec->'sources'` into `briefings.source_refs` **only when the live row has none** (the briefings CHECK
requires non-empty `source_refs` on a published row; every BL4 row has them only in its spec) → ledger row.
A double click waits on the lock, then replays: one sign-off, one publish.

## Feedback

`bl_director_feedback_add(bl4_brief_id, reviewer_email, comment, idempotency_key)` stores the comment
against that `bl4_briefs` row (its briefing + version), `status='open'`. The item shows **Changes
requested** and cannot be published. One row per client key, so a double submit stores one comment.

**How the pipeline reads it** (service role):

```sql
select f.bl4_brief_id, f.briefing_id, f.version, f.comment, f.reviewer_email, f.created_at
from public.bl_director_feedback f where f.status = 'open' order by f.created_at;

-- after re-rendering, mark it addressed (the new bl4_briefs row enters the queue on its own G1 PASS)
update public.bl_director_feedback
   set status = 'addressed', addressed_at = now(), addressed_by = '<runner id>'
 where id = '<feedback id>';
```

## Granting a reviewer (Tier 3 — Myke)

```sql
select public.estate_access_set('<reviewer email>', 'briefinglibrary', 'director', 'active', null,
  'Collections Director Room reviewer', 'Myke', 'FDY-579 reviewer grant', true, 'sql');
-- revoke:
select public.estate_access_set('<reviewer email>', 'briefinglibrary', 'director', 'revoked', null,
  'Collections Director Room reviewer', 'Myke', 'FDY-579 reviewer revoke', true, 'sql');
```

`product_access` holds one non-operator row per (person, product): granting `director` replaces any
existing Briefing Library role for that person (the director row also satisfies the beta gate). The estate
owner is admitted without a grant. Then set `DIRECTOR_ROOM=1` on the Production environment of
Vercel project `faraday-briefing-library` and redeploy; unset it to close the room.

## Evidence

- `harness-result.json` — the migration run verbatim on production inside `BEGIN … RAISE … ROLLBACK`, 22
  probes (denials, confirmation, feedback replay, changes-requested block, G3 FAIL block, a real publish of
  NVIDIA and its replay, one sign-off, one snapshot, 18 source_refs copied), zero residue afterwards.
- `verify-after-apply.json` — objects, grants, row counts, owner access, advisor delta.
- `advisors-before.json` / `advisors-after.json` — security advisor, identical.
- `screenshots/` — the fixture room on the Vercel preview.

## Not done here

- The shelf's reader does not render `bl4_briefs.html`: a BL4 briefing published from this room appears on
  the shelf (after `/api/library/sync`) with the reader the shelf already has. Serving the BL4 page in the
  Reading Room is separate work.
- Nothing was signed or published in production. `briefing_signoff` = 0 rows, `briefings` published = 0
  (measured 2026-12-03 01:18 UTC).
