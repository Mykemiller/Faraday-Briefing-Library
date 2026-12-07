# Builds q3-2026-10q-excerpts.txt: verbatim passages of the Q3 2026 10-Q text, joined with [...]
t = open("q3-2026-10q.txt").read()
def cut(a, b, start=0):
    i = t.find(a, start); assert i >= 0, a
    j = t.find(b, i); assert j >= 0, b
    return t[i:j + len(b)]
parts = [
 cut("As of September 30, 2026 , we managed $804 billion", "comes from Global Atlantic."),
 cut("Effective beginning in the second quarter of 2026 , KKR has reported", "or consolidated net income."),
 cut("Segment Presentation The following tables set forth information regarding KKR's segment results:", "Total Segment Earnings $ 2,087,279 $ 1,701,549 $ 5,655,700 $ 4,521,681"),
 cut("As of September 30, 2026 2025 Segment Assets:", "Total Segment Assets $ 317,698,731 $ 304,284,606"),
 cut("Reconciliations of Total Segment Amounts", "Total Segment Revenues (1) $ 4,817,239 $ 4,362,498 $ 13,897,260 $ 11,563,567"),
 cut("Impact of Acquisition - Arctos (See Note 25) — 306,289", "Impact of Acquisition - Arctos (See Note 25) — 306,289"),
 cut("KKR & CO. INC. CONDENSED CONSOLIDATED STATEMENTS OF CASH FLOWS", "Net Cash Provided (Used) by Financing Activities ( 3,277,880 ) 14,021,474"),
 cut("Management Fees The following table presents management fees by business line:", "growth in assets from inflows."),
 cut("Realized Performance Income Realized performance income includes", "Metronet held by Global Infrastructure Investors III."),
 cut("The following tables present our key Asset Management segment operating and capital metrics:", "Capital Invested $ 20,132 $ 26,100 $ (5,968)"),
 cut("Real Assets The following table reflects the changes in the AUM of our Real Assets business line from June 30, 2026", "opportunistic real estate equity investment portfolio decreased 2%."),
 cut("Real Assets The following table reflects the changes in the FPAUM of our Real Assets business line from June 30, 2026", "is approximately 1.1% ."),
 cut("Global Impact Fund II (2022) 2,716", "2.2"),
 cut("Real Assets Business Line Investment Funds and Other Vehicles Commitment", "Asia Pacific Infrastructure Investors (2020) 3,792 3,618 2,760 2,821 5,581 14.9 % 11.2 % 1.5"),
 cut("Global Infrastructure Investors V 7/2024 7/2030 $ 19,150 $ 15,460", "Global Infrastructure Investors IV 8/2021 6/2024 16,606"),
]
open("q3-2026-10q-excerpts.txt", "w").write(" [...] ".join(parts))
print(len(" [...] ".join(parts)))
