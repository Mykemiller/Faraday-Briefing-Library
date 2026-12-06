# BL4-11 run report: Myke's G1 rulings of 5 December 2026

Myke's ruling (5 Dec 2026): "Yes on All but P9. Drop Corning from all other briefings. Comparatives can be 3-6
other companies depending on fit. Use Revenue and Market share as the metrics for comparison."

This report records what changed, which stored briefings flipped, what was stored, and the questions left for Myke.
The rules themselves are in `docs/bl4/g1-rules.md`.

## What was built

| Item | Change | Test |
|---|---|---|
| P1 | Free layer labels; `shift_effect` (old `cpo_effect` kept as an alias); `self: true` peers rows | `src/tests/bl4-11-g1-rulings.test.ts` |
| P2 | A private company may mark `capex_to_sales` and `incremental_roic` as `not_disclosed` with a reason, if it also has a reported metric and a `funding_runway` line | same |
| P3 | Scaled match under unit headings ("in millions", "(in € millions)", "in US$ millions" and others). A heading governs only the passage it sits in | same |
| P4 | SEC form names and day-month dates without a year are labels, not figures | same |
| P5 | Signed values; a positive amount for a loss passes only when the text says loss, decline or down | same |
| P6 | Tolerance is the larger of 1% and half the last displayed digit | same |
| P7 | Thesis, punchline and change_view are number-checked; scenarios are exempt; the proximity rule sits behind `BL4_G1_PROXIMITY`, off by default | same |
| P8 | `record-g1` writes only onto a row of the spec's tier; 36 reviews re-pointed (`p8-repoint.md`) | same |
| P9 | Not adopted | none |
| P10 | Velocity counts each issuer domain once per day | same |
| P11 | A continuation section has a heading and an empty kicker | same |
| Peer rule | 3 to 6 comparatives plus an optional self row; each row has revenue and market share, each cited, with the period and the market named; growth optional | same |
| Corning | Corning is no longer a comparison in any briefing except Corning's own; Meta's agreement with Corning stays | same |

Also fixed in the validator during the run: numbers written directly after an ISO currency code (RMB60,973) were
never extracted, so Alibaba's revenue was not checked. Fixing that exposed 7 unchecked Alibaba numbers, now fixed.

Full test suite: 763 passed, 1 skipped.

## Flips

`flips.md` has the full table. Under the old rules every stored standard briefing passed except OpenAI. Under the
new rules, run on the unchanged v1 specs, every standard briefing failed (the old peers figures had no revenue,
period or market share), and 13 also had number mismatches the new checks found. Three of the four profiles failed
on P7. After regeneration every v2 spec passes.

## Stored

- 41 rows in `bl4_briefs` at version 2: 37 standard briefings and 4 profiles. Each was written as a new row
  only when its md5 matched the local page. No signed version was overwritten.
- 9 v2 rows were patched in place after the fact check (Micron, Amazon, Anthropic, NTT, Equinix, SpaceX, Nokia,
  Alphabet, NVIDIA). Each was an unsigned v2 row created in this session, and the update was guarded on that.
- Each briefing row moved from version 1 to 2, and each has a G1-AUTO PASS review at version 2.
- Read-back on 6 Dec 2026 03:40 UTC (`readback-2026-12-06.json`): 41 v2 rows, 41 briefings at v2, 41 PASS
  reviews, no null specs, every database md5 equals the local page, 0 sign-off rows (unchanged), 0 published.

## OpenAI and the private companies

- **OpenAI** now passes Standard tier under P2. Capital intensity and incremental return are marked not disclosed
  with reasons; the funding line carries the FT report that the March money could be depleted in 2028. Stored as
  `1bd752fc-9e63-47f5-afcd-d7e6470c24d2`; the queue row moved from g1_fail to g1_pass.
- **Nscale** passes (it is not private). Stored as `22ef40a4-bbde-4fe5-9675-a4613b125e3e`, version 1.
- **Vantage Data Centers, Firmus and Crusoe** stay thin: their packs do not hold enough cited evidence for a
  Standard briefing.

## Fact check of the changed claims

Every changed peers row was checked against its cited source. Fixes made:

- Microsoft rows (in the Amazon, Anthropic and Alphabet briefings): Azure revenue of $33,165 million for the
  quarter to 30 September 2026, up 48%, quoted from Microsoft's own release.
- Corning sources that were no longer cited were removed from the Alphabet, NVIDIA, Meta and Nokia briefings.
- SoftBank's self row is now its AI Computing segment (¥198,342 million, up 40.5%, derived from the data sheet).
- OpenAI's own revenue cites the press report of its revenue, not Microsoft's revenue from OpenAI.
- Viasat, HPE (in IBM), Alibaba, Samsung, Applied Digital, Micron and Nebius rows corrected to the latest quarter
  and the right segment, with notes where a year-over-year figure does not exist.

## Questions for Myke

Each question has a default, and the default has been applied.

1. **Growth basis.** Some rows label derived growth as "reported". Default: left as is in these versions; the
   generator will label derived growth "derived" from now on.
2. **Number formats.** A few rows show "$12.6B" or "6,697 (in millions)". Default: left as the source writes it.
3. **Whole-company rows.** GE Vernova and Cisco appear as whole companies because neither reports a segment that
   matches the layer. Default: whole company, stated in the row.
4. **Meta has no self row.** The rule makes it optional. Default: none.
5. **Parents and their units.** Arm is counted inside SoftBank, and Intel Foundry inside Intel. Default: counted
   as comparatives in the parent's briefing, with a note.
6. **HPE's self row cites a secondary source.** Default: kept, tiered SRC.
7. **Applied Digital** uses its HPC Hosting segment, and **Samsung** its Device Solutions division. Default: as stored.
8. **HPE row in the IBM briefing** moved to HPE's latest quarter (to 31 October 2026). Default: as stored.
9. **In-place patches.** The 9 rows patched after the fact check were unsigned v2 rows from this session.
   Default: patched in place rather than adding v3.
10. **Renderer gap.** The renderer misses "11% as reported" when it looks for growth in prose. Default: no change
    in this run.
11. **Ciena's fiscal fourth quarter** is due in mid-December. Default: refresh at the next run.
