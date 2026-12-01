# BL3-12 re-run after FDY-566 (FDY-340), 2026-12-01 CT

**Outcome: 0 briefs reached the sign-off queue, and nothing was signed or published.** All 8
requeued Profiles were regenerated as v3 and passed G1. At G2, 1 passed (Marvell Technology) and 7
failed a second time, so they are now **PARKED**. Marvell then failed G3: the facts check was clean,
but the voice check failed against a Profile template that did not yet list the BL3-16 sections.

Ran from the local Mac with Myke's env file (`check-run-env`: b, c, d and f PASS; `NOTION_TOKEN` absent
by choice, so status lines printed to stdout). Code at `1903c32` on `claude/fdy-340-rerun-v3`, on top of
`main` 4a6948a (#53 and #54 merged).

## Gap found: no path to v3

The lane runner always drafted `briefings.version + 1` (= v2, already staged) and skipped briefs that
had a requeue entry. This is why `max(briefings_versions.version)` stayed at 2. Added
`scripts/lanes/run.mjs --requeue [--ids …]`, which drafts each non-parked requeue entry at its
`next_version` and skips thin briefs and versions already staged. The requeue entries themselves are
left for the review chain. Tests: `src/tests/fdy-340-requeue-redraft.test.ts`.

## Generator changes made before staging (dry runs checked first)

The first dry run of #54's composer put 4 of 8 drafts at **3 pp** (Profile range 2–2). Their leads were
off-subject ("Photonics… including Marvell's…"), and off-subject roundup items were still printed.
Changes:

- **Fit:** the Profile fit loop now also trims watch rows to 2, omits "What the record shows" (lead = 0)
  and cuts entries starting from those actually printed. It gets +3 passes, and the watch list moved
  into the identity column (page 1 had empty space there). Result: 8/8 at 2 pp.
- **Lead:** a subject-first sentence (the entity is the grammatical subject), then most figures, then
  newest. A sentence that states its own publication date as the event date ("launched on Nov 30" in a
  Nov 30 report) is never the lead. The lead's record is not repeated in Dated Signals.
- **On-subject entries:** Dated Signals and "What the record shows" print an item only when its
  headline or printed sentence names the subject. `buildPack`'s filter matched anywhere in the body, so
  a roundup that named IREN once let through a midterm-election sentence the v2 panel had flagged as
  factually wrong.
- **Hedges:** a reporting hedge in a headline ("Samsung *Reportedly* Buys…") is kept in the entry body.
- **Identity label:** `business_role` prints as "Data-center supply-chain role". The value
  ("Equipment supplier") is the estate's supply-chain bucket, not a company description.

## Gates (v3)

| Brief | id8 | Draft | G1 | G2 (profile-light) | G3 |
|---|---|---|---|---|---|
| Marvell Technology | 11b1c96e | 2 pp, 6 src | PASS | **PASS** 3/3/3, buyer can act, 0 factual | FAIL: facts PASS (20 checked, 0 mismatch); voice FAIL (5, template) |
| Samsung Electronics | 115da3ea | 2 pp, 5 src | PASS | FAIL 2/3/1 → **PARKED** | n/a |
| Huawei | 139cbdf4 | 2 pp, 7 src | PASS | FAIL 2/3/1 → **PARKED** | n/a |
| IREN | a9713340 | 2 pp, 6 src | PASS | FAIL 2/2/1 → **PARKED** | n/a |
| Nokia | afe048bb | 2 pp, 6 src | PASS | FAIL 2/3/0 → **PARKED** | n/a |
| Tesla | b0e924fa | 2 pp, 7 src | PASS | FAIL 2/3/1 → **PARKED** | n/a |
| Morgan Stanley | ebe89af5 | 2 pp, 7 src | PASS | FAIL 3/3/2 → **PARKED** | n/a |
| SK hynix | fc7ebab6 | 2 pp, 7 src | PASS | FAIL 2/3/2 → **PARKED** | n/a |

G2 scores are thesis / evidence / watch. **No factual edits were raised on any v3 draft**, against 5 of 8
on v2. G2 ran as 8 independent reviewer sessions (`--panel emit` → sessions → `--panel import`), and G3
as 2. Reviewer JSON is in `docs/ops/bl3-12-rerun/reviews/`, manuscripts in `docs/ops/bl3-12-rerun/*.md`
and status lines in `docs/ops/bl3-12-rerun/status-lines.txt`.

## Why the 7 failed G2

Every one scored `what_to_watch_useful` ≤ 2. Five had **no watch block at all**: their records hold fewer
than 2 forward-dated items, so the block is omitted (decision 2), and G2 scores the omission 0–1. The
other two (Morgan Stanley, SK hynix) carried forecast horizons ("through 2028") or price projections,
not dated triggers. Thesis scored 2 on six: the deterministic lead restates a record sentence and does
not say why it matters to a data-center buyer. That needs a model writer (blocked on the
workspace-scoped Anthropic key) or a different rule.

**Structural finding:** with the 12-month evidence window, a Profile's record rarely names 2 forward
dates. As long as G2 scores "what to watch" on Profiles, most Profiles cannot pass G2 deterministically.

## Why Marvell failed G3

The voice reviewer grades against `docs/templates/profile.md`, which #54 did not update. The template
still listed only Identity / What the record shows / Dated Signals and said "no forecast", so the voice
check flagged the required So what and Signals to watch sections. Under the same spec, G2 requires them
and G3 forbids them. This branch updates the template's section list to match the merged FDY-566
decisions. Two of the voice findings stand on their own: the identity card has 4 pairs against the
template's 6–7, and "What the record shows" repeated a Dated Signal. Per BL3-09 a first G3 FAIL is
requeued, not parked, so Marvell can be redrafted as v4.

## Production counts (read-only, measured 2026-12-01 14:59 CT)

briefings 0 published / 67 draft / 400 planned / 225 retired; `briefing_signoff` 0; sign-off queue 53
rows, 0 approved. Writes this run: +8 `briefings_versions` (v3, kind=draft, job=lane-companies,
20:51 UTC); `briefing_reviews` +8 G1 PASS (20:52–20:53 UTC), +8 G2 (1 PASS, 7 FAIL parked;
20:55–20:56 UTC), +1 G3 FAIL (20:58 UTC); requeue entries updated; `automation_health_log` rows per run.
