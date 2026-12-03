import json, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("SK hynix leads the market for high-bandwidth memory, the stacked DRAM beside every AI accelerator, with 56.4% of it in the first quarter of 2026, according to IDC. "
  "Third-quarter revenue reached KRW 104.6155 trillion at an 80% operating margin, and 89.1% of the revenue added in the first nine months fell through to operating profit. "
  "More than half of its 2027 and 2028 capacity is sold under long-term agreements, and it is building in Yongin, Cheongju and Indiana. The question is whether contracts hold margins when supply catches up.")

punchline = ("AI accelerators need more HBM than the industry can make, so SK hynix now keeps 80 won of operating profit from every 100 won of sales; "
  "its secret long-term contracts must carry that through new supply.")

tiles = [
 {"value": "80%", "label": "Operating margin in the third quarter of 2026, on revenue of KRW 104.6155 trillion and operating profit of KRW 83.3338 trillion", "cites": ["S1"]},
 {"value": "56.4%", "label": "SK hynix share of the HBM market by revenue in the first quarter of 2026, ranked first globally, according to IDC", "cites": ["S3"]},
 {"value": "89.1%", "label": "Incremental operating margin, first nine months of 2026 against 2025 (derived: KRW 153.4 trillion of added operating profit on KRW 172.2 trillion of added revenue)", "cites": ["S2"]},
 {"value": "More than 50%", "label": "Share of total 2027 and 2028 production capacity covered by long-term agreements with 14 major customers, priced within agreed ranges", "cites": ["S1"]},
]

sections = [
 {"heading": "The HBM franchise",
  "kicker": "SK hynix makes the memory that AI accelerators cannot run without, and it makes more of it than any rival.",
  "paragraphs": [
   P("SK hynix is one of the world's largest memory makers, producing DRAM and NAND flash at fabs in Icheon and Cheongju in Korea and in Wuxi and Dalian in China. "
     "Its prospectus for the July 2026 Nasdaq listing of its American depositary shares ranks it first in HBM, with a market share of 56.4% by revenue in the first quarter of 2026, according to IDC, "
     "second in DRAM including HBM with 29.1%, and second in NAND flash with 18.5%. The same document describes the tiered memory architecture of an AI server: HBM adjacent to the GPUs as the highest-bandwidth layer, "
     "server DRAM beside the CPUs as working memory, and eSSD at the bottom of the stack for persistent, high-capacity storage. SK hynix sells into all three layers, and argues that its strengths in HBM, server DRAM and eSSD help it mitigate the cyclicality of the memory market.", "S3"),
   P("The product cycle is moving its way. SK hynix began mass shipments of HBM4 in the second quarter of 2026, saying the part met customer-required operating speeds with industry-leading power efficiency and cost competitiveness, "
     "and it completed sample shipments of HBM4E in the first half. In the third quarter HBM4 shipments began in earnest and sales of server DDR5 rose significantly. "
     "The company expects HBM4 to surpass HBM3E in both shipment volume and revenue in the fourth quarter and to become its mainstream product.", "S1", "S4"),
   P("The anchor customer is visible even though SK hynix does not name it. In June 2026 it announced a technology partnership with NVIDIA to develop memory aligned with NVIDIA's AI infrastructure roadmap, including the supply of memory semiconductors, "
     "covering platforms such as the Vera Rubin AI supercomputers and Vera CPUs. Supply-chain analysts cited by TechTimes estimated that SK Hynix held about 60–70% of the HBM4 allocation for Vera Rubin, Samsung about 25–30% and Micron the remainder; "
     "that is an industry estimate, not a figure SK hynix reports.", "S3", "S14"),
   P("Customer concentration follows from that position. SK hynix's two largest customers represented 14.8% and 12.4% of revenue in the first quarter of 2026, and its largest customer represented 23.9% of revenue in 2025. "
     "Sales subsidiaries in the United States accounted for 64.7% of revenue in the first quarter of 2026 and 68.8% in 2025, and those in China for 24.3% and 19.7%. "
     "Leadership in HBM has not meant leadership in all of DRAM: IDC data in the November quarterly report put SK hynix's DRAM share at 25.6% in the three months to June 2026, down from 34.8% for 2025, as rivals' memory sales grew. "
     "Samsung's memory business, for one, set an all-time high for quarterly revenue and operating profit in the third quarter.", "S2", "S3", "S9"),
  ]},
 {"heading": "The numbers",
  "kicker": "Quarterly revenue has risen almost sixfold in six quarters, and the operating margin has climbed to 80%.",
  "paragraphs": [
   P("Third-quarter 2026 revenue was KRW 104.6155 trillion, the first quarter above 100 trillion won in the company's history, with operating profit of KRW 83.3338 trillion, an 80% margin, and net profit of KRW 39.7756 trillion, a 38% net margin. "
     "Revenue rose 32% and operating profit 38% from the second quarter, and 328% and 632% from a year earlier. "
     "SK hynix attributes the result to rising prices of key products on growing demand for AI memory, underpinned by the competitiveness of its high-value products.", "S1"),
   P("The climb has been steep and steady. Revenue was KRW 17.6 trillion in the first quarter of 2025 and KRW 32.8267 trillion in the fourth, then KRW 52.5763 trillion, KRW 79.3187 trillion and KRW 104.6155 trillion in the three quarters of 2026; "
     "the operating margin rose from 58% in the fourth quarter of 2025 to 72%, 76% and 80%. Nine-month revenue reached Won 236.5 trillion, against KRW 97.1 trillion for the whole of 2025. "
     "In the third quarter DRAM shipments rose by around 10% while the average selling price rose in the high-twenties percentage range on a richer HBM4 mix; NAND prices rose in the mid-twenties percentage range even as shipments slipped slightly.", "S1", "S2", "S4", "S5"),
   P("Net profit is the noisy line. Second-quarter net profit of KRW 93.9226 trillion exceeded revenue, a net margin of 118%, and third-quarter net profit fell 58% even as operating profit rose. "
     "The difference sits below operating profit: in the third quarter finance income was a loss of KRW 20.4 trillion, shown in brackets in the income statement, and finance expenses were KRW 12.2 trillion, "
     "while for the nine months finance income was a gain of KRW 62.5 trillion. SK hynix links its investment gains to Kioxia and is returning most of them to shareholders, so operating profit is the better guide to the memory business.", "S1", "S2", "S4"),
   P("The balance sheet has turned to net cash. Cash and cash equivalents stood at KRW 114.5 trillion at the end of September and borrowings at KRW 15.8 trillion, for net cash of KRW 98.7 trillion, up from KRW 69.4 trillion three months earlier and KRW 35 trillion at the end of March. "
     "Operating cash flow for the nine months was KRW 145.6 trillion, against KRW 32.5 trillion a year earlier, and the Nasdaq offering raised net proceeds of approximately US$26.2 billion.", "S1", "S2", "S3", "S4", "S5"),
  ]},
 {"heading": "Unit economics: an 89.1% incremental margin",
  "kicker": "Almost every added won of revenue has become operating profit, the signature of a cycle driven by price.",
  "paragraphs": [
   P("On SK hynix's own consolidated statements the incremental economics are extraordinary. In the first nine months of 2026 revenue rose by KRW 172.2 trillion and operating profit by KRW 153.4 trillion over the same period of 2025, an incremental operating margin of 89.1% (derived). "
     "Measured on the third quarter alone the increment was 89.8% against a year earlier and 90.1% against the second quarter (derived). The nine-month operating margin was 76.7%, against 43.6% a year earlier (derived), "
     "and production facilities ran at an average utilisation of 100%.", "S2"),
   P("Margins this high on the increment are mostly price, and the arithmetic runs both ways. If third-quarter revenue had been 10% lower and profit had fallen at the 89.8% incremental margin, operating profit would have been about KRW 73.9 trillion (estimate) rather than Won 83.3 trillion; "
     "with revenue a fifth lower, about KRW 64.6 trillion (estimate). A return to the 43.6% operating margin of the first nine months of 2025 on third-quarter revenue would leave about KRW 45.6 trillion (estimate).", "S2"),
   P("Capital intensity has fallen because revenue outran spending. Acquisitions of property, plant and equipment were KRW 31.0 trillion in the nine months, 13.1% of revenue, against KRW 15.6 trillion and 24.3% a year earlier (derived), and absorbed 21.3% of operating cash flow (derived). "
     "That ratio is about to rise. Unrecognised commitments for future capital expenditure stood at KRW 42.7 trillion at the end of September, 6.4 times the KRW 6.7 trillion at the end of 2025 (derived).", "S2"),
   P("Customers are not visibly paying for the build. SK hynix discloses no customer deposits or prepayments; it says the specific details of its long-term supply agreements are trade secrets. Government grants received in the nine months were only KRW 13,331 million. "
     "The equity markets paid instead: the cash flow statement shows a paid-in capital increase of KRW 39.1 trillion in the nine months that included the American depositary share offering. "
     "A rough incremental return, the rise in after-tax operating profit over the rise in equity plus borrowings since December 2025, is about 64.1% (estimate); the denominator is swollen by that offering and by profit retained as cash, so it understates the return on operating assets.", "S2", "S3"),
  ]},
 {"heading": "Contracts and the pricing mechanism",
  "kicker": "Long-term agreements are SK hynix's answer to the memory cycle, but their terms stay secret.",
  "paragraphs": [
   P("SK hynix has signed long-term agreements with 14 major customers, including leading global cloud service providers, up from around 10 customers at the end of July, and is discussing with a number of them extensions to contract terms that are typically five years. "
     "The volume secured so far corresponds to more than 50% of total production capacity for 2027 and 2028. Pricing moves with the market inside a range agreed with each customer, a structure the company says secures stable profitability while allowing flexible responses to market changes.", "S1", "S4"),
   P("Outsiders cannot size the agreements. The quarterly business report says the specific details are omitted as trade secrets and that terms, including the total contract amount and duration, may vary with market conditions and business circumstances. "
     "Investors therefore know the share of capacity covered and the existence of price ranges, but not the floor of those ranges, the volumes in won, or what a customer forfeits if it buys less.", "S1", "S2"),
   P("The demand case behind the contracts is explicit. SK hynix describes a virtuous cycle in which AI productivity gains and new revenue drive further AI adoption and infrastructure investment, and expects investment to broaden from a few large companies to general enterprises and national programmes. "
     "It assesses that supply is not keeping pace, given the technical difficulty of leading-edge processes and long lead times for new fabs, and expects demand to exceed supply through 2030. "
     "Gartner forecasts quoted in the prospectus have HBM revenues rising from US$33 billion in 2025 to US$86 billion in 2027, a compound annual growth rate of 60.5%, and DRAM revenues from US$143 billion to US$401 billion.", "S1", "S3"),
  ]},
 {"heading": "Capacity: Cheongju, Yongin and Indiana",
  "kicker": "SK hynix is committing hundreds of trillions of won to new fabs, and its first US plant will package HBM.",
  "paragraphs": [
   P("The near-term capacity is in Cheongju. M15X, an extension of the M15 fab with planned investment of approximately Won 15 trillion, opened its cleanroom in October 2025 and began wafer input in the first quarter of 2026; "
     "SK hynix plans to ramp it to maximum capacity by the end of 2026 to increase HBM4 production. It is also building P&T7, an advanced packaging fab in Cheongju with expected investment of approximately Won 19 trillion, due for completion by the end of 2027, "
     "and has disclosed Won 19.1 trillion for M17, a new fab in Cheongju.", "S1", "S2", "S3"),
   P("The long-term capacity is in Yongin. Construction of the first fab at the Yongin Semiconductor Cluster began in February 2025 and its phase 1 cleanroom is expected to open in the first quarter of 2027; SK hynix says Yongin Phase 1 will enter full-scale operation next year. "
     "In August 2026 it disclosed a plan to invest Won 35,224.6 billion in Phases 1 through 6 of the cluster. Its medium- to long-term strategy puts approximately Won 600 trillion into Yongin, with a fourth fab by 2033, approximately Won 100 trillion into its Cheongju production base and approximately Won 400 trillion into a new Southwestern Cluster.", "S1", "S2", "S3"),
   P("The United States gets packaging, not wafers, for now. SK hynix is investing approximately W 5,900 billion in its first US production facility, in West Lafayette, Indiana, to package HBM for AI accelerators, targeting completion of the first cleanroom in the second half of 2028, "
     "and expects federal subsidies and loans from the U.S. Department of Commerce under the CHIPS Act. It has guaranteed US$1,028 million for the Indiana subsidiary's Department of Commerce obligations and loan repayments. "
     "On 1 December 2026 it said it had neither pursued nor decided to start a DRAM fab in Ohio by the end of 2026, and in October it said nothing had been determined on a reported Won 60 trillion NAND plant for Solidigm in the United States.", "S2", "S3", "S7"),
   P("Spending is about to step up, with a stated escape valve. SK hynix expects investment to increase significantly next year as Yongin Phase 1 enters full-scale operation, but says it will adjust the scale and timing flexibly after weighing customer demand, product competitiveness, profitability and investment efficiency, "
     "and it has promised capital expenditure discipline.", "S1", "S4"),
  ]},
 {"heading": "Storage, Solidigm and Kioxia",
  "kicker": "NAND is the smaller business, and SK hynix is leaning on Solidigm's high-capacity drives to sell into AI storage.",
  "paragraphs": [
   P("SK hynix bought Intel's NAND business for US$6.6 billion paid in December 2021 and US$2.2 billion paid in March 2025, and runs it in the United States as Solidigm. It is using Solidigm's strength in high-capacity QLC eSSDs to compete in AI data center storage, "
     "and in the third quarter sales of 321-layer TLC eSSD expanded. In the fourth quarter it plans to raise the 321-layer process to more than half of its domestic NAND capacity.", "S1", "S2", "S3", "S5"),
   P("The plan to fund Solidigm's expansion with outside money has been shelved. An initial public offering of Solidigm was intended to raise external capital for its production facilities and lighten SK hynix's own investment burden, "
     "but CEO Kwak Noh-Jung said proceeding now would not achieve the intended outcome and the review has been discontinued.", "S1"),
   P("Kioxia is the other storage lever. SK hynix is acquiring 130,001 common shares of SPC2, through which it will hold an indirect equity interest of approximately 14.1% in the former Toshiba memory business, now Kioxia Holdings; the acquisition was scheduled for early December 2026 and remains subject to change. "
     "Gains on the Kioxia investment are funding a special dividend: the third-quarter dividend is 20,000 won per share, a 10,000-won ordinary dividend plus a 10,000 won special dividend.", "S1", "S6"),
  ]},
 {"heading": "Capital returns",
  "kicker": "SK hynix plans to return about 100 trillion won this year while still funding its fabs.",
  "paragraphs": [
   P("For fiscal 2026 SK hynix plans shareholder returns of approximately 100 trillion won: cash dividends of 30 trillion won or more and share repurchases and cancellations of 60 trillion won or more, including a 40 trillion won buyback announced in August and completed in the week before the third-quarter results. "
     "That fulfils its commitment to return 50% or more of free cash flow. Treasury share acquisitions in the first nine months were KRW 28.8 trillion.", "S1", "S2"),
   P("The scale matters for the capacity race. With net cash of KRW 98.7 trillion and investment set to increase significantly, SK hynix is funding returns and fabs from the same operating cash flow; a fall in prices would force a choice between the two that the current cycle has not yet required.", "S1"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "Every memory and storage maker is riding the same price surge, so SK hynix's edge is margin and HBM share rather than growth.",
  "paragraphs": [
   P("Samsung's Device Solutions division, which includes its memory business, earned KRW 106.5 trillion of operating profit on KRW 147.1 trillion of revenue in the third quarter, a 72.4% margin (derived), against SK hynix's 80% on KRW 104.6155 trillion. "
     "Samsung is larger in absolute profit; SK hynix converts more of each won of sales. Micron's Cloud Memory unit, which sells its HBM, grew revenue 258.4% (derived) in its quarter to early September and its Core Data Center unit 1,041.5% (derived), from a low base.", "S1", "S8", "S9"),
   P("In storage, Sandisk's fiscal first-quarter revenue rose 378% at an 85.0% gross margin, while Western Digital, a hard-drive maker, grew 55%. "
     "Compute still takes the largest single pool: NVIDIA's data center revenue was $107.6 billion in its third fiscal quarter, up 110%.", "S10", "S11", "S12"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage peaked with the Nasdaq listing and second-quarter results, and operating news has dominated the flow.",
  "paragraphs": [
   P("The evidence pack holds 616 distinct headlines from January to November 2026: 64 from issuer releases, filings or wires, 526 from named trade or business publishers and 26 from aggregators or stock-commentary sites. "
     "Weighted volume rose from 21.6 in April to 54.25 in June and peaked at 72.7 in July, the month of the Nasdaq listing and second-quarter results, when market commentary carried 28.1% of the weight (derived). "
     "Over the eleven months operating news took 63.5% of the weighted total and market commentary 19.8% (derived). The sources carry no share-price data, so this briefing draws no conclusion about valuation.", "S13"),
  ]},
]

take = {
 "position": "We think SK hynix holds the strongest position in AI memory today, with HBM leadership and an 80% operating margin, but its margins rest mainly on price; judge it on whether its long-term agreements hold pricing as Yongin, P&T7 and rival capacity arrive in 2027 and 2028.",
 "basis": "Third-quarter 2026 operating margin of 80%; nine-month incremental operating margin of 89.1% (derived); 56.4% HBM share in the first quarter of 2026 according to IDC; long-term agreements covering more than 50% of 2027 and 2028 capacity, with undisclosed price ranges; unrecognised capital commitments of KRW 42.7 trillion. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "SK hynix has already committed more than 50% of its 2027 and 2028 capacity to 14 customers on agreements typically five years long, so much of the HBM4 volume for 2027 and 2028 builds is being allocated now. Negotiate the agreed price range itself, since market-linked pricing moves within it, and ask for delivery terms tied to the M15X ramp and Yongin phase 1.", "cites": ["S1", "S3"]},
  {"persona": "institutional_investors", "implication": "These are price-led economics: with an 89.8% incremental margin, a 10% fall in third-quarter revenue would cut operating profit to about KRW 73.9 trillion (estimate). The agreements' price ranges are undisclosed trade secrets, and capital commitments rose 6.4 times to KRW 42.7 trillion, so watch spending and returns against cash flow.", "cites": ["S1", "S2"]},
  {"persona": "competing_vendors", "implication": "SK hynix competes on HBM generation timing and on locking capacity early, not on price: HBM4 is set to become its mainstream product in the fourth quarter, and it holds a technology partnership with NVIDIA covering Vera Rubin. Rivals need comparable long-term agreements, and US-based packaging, before Indiana opens in 2028.", "cites": ["S1", "S3"]},
 ],
}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental operating margin, first nine months of 2026 against 2025", "value": "89.1%", "kind": "derived", "formula": "(181,486,709 - 28,036,745) / (236,510,516 - 64,320,022), KRW millions", "cites": ["S2"]},
  {"key": "incremental_margin", "label": "Incremental operating margin, third quarter of 2026 against a year earlier", "value": "89.8%", "kind": "derived", "formula": "(83,333,818 - 11,383,390) / (104,615,483 - 24,448,929)", "cites": ["S2"]},
  {"key": "incremental_margin", "label": "Incremental operating margin, third quarter against second quarter of 2026", "value": "90.1%", "kind": "derived", "formula": "(83,333,818 - 60,542,608) / (104,615,483 - 79,318,746)", "cites": ["S2"]},
  {"key": "capex_to_sales", "label": "Acquisitions of property, plant and equipment to revenue, first nine months of 2026", "value": "13.1%", "kind": "derived", "formula": "30,998,642 / 236,510,516; it was 15,648,350 / 64,320,022 = 24.3% a year earlier", "cites": ["S2"]},
  {"key": "capex_to_sales", "label": "Acquisitions of property, plant and equipment to operating cash flow, first nine months of 2026", "value": "21.3%", "kind": "derived", "formula": "30,998,642 / 145,634,314", "cites": ["S2"]},
  {"key": "incremental_roic", "label": "Incremental after-tax operating return on the rise in equity plus borrowings, nine months of 2026 against 2025", "value": "~64.1%", "kind": "estimate", "formula": "(181,486,709 x (1 - 50,989,618 / 225,033,713) - 28,036,745 x (1 - 5,110,291 / 32,812,240)) / ((309,087,581 + 4,555,314 + 11,244,276) - (120,666,751 + 8,161,757 + 14,086,148)); balance sheet at 30 September 2026 against 31 December 2025; deflated by the share offering and retained cash", "cites": ["S2"]},
  {"key": "customer_funding", "label": "Customer deposits or prepayments disclosed", "value": "None disclosed; agreement details are trade secrets", "kind": "reported", "formula": "", "cites": ["S2"]},
  {"key": "other", "label": "Receipt of government grants, first nine months of 2026", "value": "KRW 13,331 million", "kind": "reported", "formula": "", "cites": ["S2"]},
  {"key": "other", "label": "Unrecognised capital expenditure commitments, 30 September 2026", "value": "KRW 42.7 trillion", "kind": "derived", "formula": "42,706,201 million won; 6.4 times the 6,667,863 million won at 31 December 2025", "cites": ["S2"]},
 ],
 "absorption": [
  {"scenario": "Third-quarter 2026 revenue -10%, profit falls at the 89.8% incremental margin", "sales": "KRW 94.2 trillion", "net_income": "KRW 73.9 trillion", "margin": "78.5% (est.)", "kind": "estimate"},
  {"scenario": "Third-quarter 2026 revenue -20%, profit falls at the same margin", "sales": "KRW 83.7 trillion", "net_income": "KRW 64.6 trillion", "margin": "77.1% (est.)", "kind": "estimate"},
  {"scenario": "Revenue holds but the operating margin reverts to the first nine months of 2025", "sales": "KRW 104.6155 trillion", "net_income": "KRW 45.6 trillion", "margin": "43.6% (est.)", "kind": "estimate"},
 ],
 "verdict": "On SK hynix's own statements the AI memory business is extraordinarily profitable at the margin: 89.1% of the revenue added in the first nine months of 2026 became operating profit (derived), and spending on property, plant and equipment fell to 13.1% of revenue. The weakness is that the margin is mostly price, and no customer money is visibly funding the build. Unrecognised capital commitments have risen to KRW 42.7 trillion, so the durability case rests on long-term agreements whose price ranges SK hynix does not disclose.",
 "cites": ["S1", "S2"],
}

change_view = [
 {"title": "Prices roll over", "text": "The 89.8% incremental margin cuts both ways. A 20% fall in third-quarter revenue would take operating profit to about KRW 64.6 trillion, and a return to the 43.6% margin of the first nine months of 2025 would leave about KRW 45.6 trillion. The undisclosed price ranges in the long-term agreements would then become the real test of the strategy."},
 {"title": "Rivals close the HBM gap", "text": "IDC put SK hynix's DRAM share at 25.6% in the three months to June 2026, down from 34.8% for 2025, and Samsung's memory business set records in the third quarter. If Samsung and Micron win larger HBM4 allocations on NVIDIA's next platforms, SK hynix's 80% margin would face share pressure as well as price pressure."},
 {"title": "Capacity arrives all at once", "text": "M15X at full capacity, Yongin phase 1 from 2027, P&T7 by the end of 2027 and Indiana in 2028 coincide with rivals' own expansions. If industry supply catches up before 2030, the demand-exceeds-supply view behind KRW 42.7 trillion of capital commitments would fail, and the flexibility SK hynix promises on timing would be tested."},
]

watch = [
 {"when": "4 December 2026, Kioxia stake", "date": "2026-12-04", "estimated": False, "trigger": "Scheduled acquisition of 130,001 common shares of SPC2, giving SK hynix an indirect interest of approximately 14.1% in Kioxia Holdings; the date remains subject to change.", "cites": ["S6"]},
 {"when": "Late January 2027, fourth-quarter 2026 results", "date": "2027-01-28", "estimated": True, "trigger": "Whether HBM4 surpassed HBM3E in shipment volume and revenue as expected, whether M15X reached maximum capacity and whether the 321-layer process passed half of domestic NAND capacity.", "cites": ["S1"]},
 {"when": "First quarter of 2027, Yongin phase 1 cleanroom", "date": "2027-03-31", "estimated": True, "trigger": "Opening of the phase 1 cleanroom of the first Yongin fab, the start of the capacity SK hynix says will lift investment significantly in 2027.", "cites": ["S1", "S3"]},
 {"when": "End of 2027, P&T7 completion", "date": "2027-12-31", "estimated": True, "trigger": "Completion of the P&T7 advanced packaging fab in Cheongju, and the first year in which long-term agreements cover more than 50% of capacity.", "cites": ["S1", "S3"]},
 {"when": "Second half of 2028, Indiana packaging plant", "date": "2028-12-31", "estimated": True, "trigger": "Completion of the first cleanroom at the West Lafayette HBM packaging facility, approximately W 5,900 billion, backed by CHIPS Act subsidies and loans.", "cites": ["S3"]},
]

sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-04": r["event"] = "First-quarter results"
    if x["month"] == "2026-07": r["event"] = "Nasdaq listing and second-quarter results"
    if x["month"] == "2026-10": r["event"] = "Third-quarter results"
    sv_rows.append(r)

figures = [
 {"type": "agreements_timeline", "title": "Investments, deals and contracts",
  "caption": "Each row starts in the month SK hynix disclosed or agreed it. Values are as disclosed and are planned investment, not cash spent, except the Solidigm payment and the share offering.",
  "cites": ["S1", "S2", "S3", "S6"],
  "rows": [
   {"who": "M15X fab extension, Cheongju", "date": "2022-09", "value": "Approximately Won 15 trillion", "note": "Cleanroom opened October 2025; wafer input began in the first quarter of 2026", "start": None, "end": None, "kind": "investment"},
   {"who": "First Yongin Semiconductor Cluster fab", "date": "2024-07", "value": "Won 9,411.5 billion", "note": "Construction began February 2025; phase 1 cleanroom expected in the first quarter of 2027", "start": None, "end": None, "kind": "investment"},
   {"who": "West Lafayette, Indiana HBM advanced packaging plant", "date": "2024-12", "value": "Approximately W 5,900 billion", "note": "First cleanroom targeted for the second half of 2028; CHIPS Act subsidies and loans", "start": None, "end": None, "kind": "investment"},
   {"who": "Intel NAND business (Solidigm), final payment", "date": "2025-03", "value": "US$2.2 billion", "note": "After US$6.6 billion paid in December 2021", "start": None, "end": None, "kind": "acquisition"},
   {"who": "P&T7 advanced packaging fab, Cheongju", "date": "2026-04", "value": "Approximately Won 19 trillion", "note": "Completion expected by the end of 2027", "start": None, "end": None, "kind": "investment"},
   {"who": "Nasdaq offering of American depositary shares", "date": "2026-07", "value": "Net proceeds approximately US$26.2 billion", "note": "17,790,000 common shares represented by ADSs", "start": None, "end": None, "kind": "financing"},
   {"who": "Yongin Semiconductor Cluster, Phases 1 through 6", "date": "2026-08", "value": "Won 35,224.6 billion", "note": "Long-term strategy of approximately Won 600 trillion in Yongin", "start": None, "end": None, "kind": "investment"},
   {"who": "M17 fab, Cheongju", "date": "2026-08", "value": "Won 19.1 trillion", "note": "Medium- to long-term memory capacity", "start": None, "end": None, "kind": "investment"},
   {"who": "Long-term agreements with 14 major customers", "date": "2026-10", "value": "More than 50% of 2027 and 2028 capacity", "note": "Terms typically five years; pricing within agreed ranges", "start": None, "end": None, "kind": "contract"},
   {"who": "SPC2 shares (Kioxia Holdings)", "date": "2026-11", "value": "Indirect interest of approximately 14.1%", "note": "130,001 common shares; scheduled for early December 2026", "start": None, "end": None, "kind": "acquisition"},
  ]},
 {"type": "financials", "title": "SK hynix revenue and operating profit, by quarter",
  "caption": "KRW billions, consolidated (K-IFRS), as printed in each quarter's results release. The line is operating profit, not net income, because investment gains pushed second-quarter 2026 net income above revenue.",
  "labels": {"series": {"sales": "Revenue", "net_income": "Operating profit"}, "margin": "operating margin"},
  "cites": ["S1", "S4", "S5"],
  "rows": [
   {"period": "Q1 2025", "sales": 17639.1, "net_income": 7440.5},
   {"period": "Q2 2025", "sales": 22232, "net_income": 9212.9},
   {"period": "Q3 2025", "sales": 24448.9, "net_income": 11383.4},
   {"period": "Q4 2025", "sales": 32826.7, "net_income": 19169.6},
   {"period": "Q1 2026", "sales": 52576.3, "net_income": 37610.3},
   {"period": "Q2 2026", "sales": 79318.7, "net_income": 60542.6},
   {"period": "Q3 2026", "sales": 104615.5, "net_income": 83333.8},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the SK hynix unit economics bridge",
  "caption": "Left: operating margin on the 2025 base, on the increment and blended, first nine months. Centre: nine-month spending on property, plant and equipment against operating cash flow and the equity raised. Right: third-quarter operating profit under three scenarios (estimates).",
  "method": "Consolidated revenue, operating profit, cash flows and capital items from the quarterly business report furnished on Form 6-K. Absorption scenarios move third-quarter operating profit at the third quarter's year-over-year incremental margin of 89.8%, or apply the 43.6% operating margin of the first nine months of 2025.",
  "labels": {"funding": "Operating cash flow and equity raised", "series": {"sales": "Revenue", "net_income": "Operating profit"}, "margin": "operating margin"},
  "cites": ["S1", "S2"],
  "rows": [
   {"panel": "margin", "label": "First nine months of 2025, base", "value": "43.6%", "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "89.1%", "kind": "derived"},
   {"panel": "margin", "label": "First nine months of 2026, blended", "value": "76.7%", "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Acquisitions of property, plant and equipment, nine months 2026", "value": "KRW 31.0 trillion", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, nine months 2026", "value": "KRW 145.6 trillion", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Paid-in capital increase from the share offering, nine months 2026", "value": "KRW 39.1 trillion", "kind": "reported"},
   {"panel": "absorption", "label": "Third quarter of 2026, actual", "sales": "KRW 104.6155 trillion", "net_income": "KRW 83.3338 trillion", "margin": "80%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where SK hynix plays in a data center",
  "caption": "SK hynix sells the memory and storage inside the hall: HBM on accelerator packages, server DRAM modules and enterprise SSDs through Solidigm. It builds fabs and packaging plants, not data centers, and supplies none of the power, cooling or networking plant.",
  "cites": ["S1", "S2", "S3"],
  "rows": [
   {"area": "compute", "role": "plays", "label": "HBM for AI accelerators", "note": "HBM4 in volume shipment and expected to become its mainstream product in the fourth quarter; 56.4% HBM share in the first quarter of 2026, according to IDC."},
   {"area": "rack_row", "role": "plays", "label": "Server DRAM (DDR5, LPDDR5 SOCAMM)", "note": "Sales of server DDR5 rose significantly in the third quarter."},
   {"area": "storage", "role": "plays", "label": "Enterprise SSDs (SK hynix and Solidigm)", "note": "321-layer TLC eSSD sales expanded; Solidigm brings high-capacity QLC eSSDs."},
   {"area": "main_distribution", "role": "adjacent", "label": "Networking", "note": "Supplied by others."},
   {"area": "power_train", "role": "adjacent", "label": "Power and electrical plant", "note": "Supplied by others."},
   {"area": "cooling", "role": "adjacent", "label": "Cooling plant", "note": "Supplied by others."},
   {"area": "building_shell", "role": "adjacent", "label": "Data halls and shells", "note": "SK hynix builds fabs and packaging plants, not data centers."},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what AI memory demand changes",
  "caption": "Latest reported quarter. SK hynix and Samsung rows are in won; Micron's business-unit operating income is estimated from revenue and rounded printed operating margins; Sandisk and Western Digital rows are GAAP operating income; NVIDIA's row is revenue, not profit. Here the passive layer is storage, active/system is memory and compute is the accelerators memory serves.",
  "method": "Figures from each company's results release: SK hynix's and Samsung's quarters ended 30 September 2026, Micron's ended 3 September 2026, Sandisk's and Western Digital's fiscal first quarters ended in early October 2026 and NVIDIA's third fiscal quarter ended 25 October 2026.",
  "labels": {"layers": {"passive": "Storage (SSD and hard drives)", "active_system": "Memory (DRAM and HBM)", "compute": "Accelerators"}, "shift": "AI memory demand"},
  "cites": ["S1", "S8", "S9", "S10", "S11", "S12", "S14"],
  "rows": [
   {"layer": "passive", "item": "Sandisk, quarter GAAP operating income", "value": "$8,780 million", "unit": "USD", "kind": "reported", "cpo_effect": "Revenue up 378% at an 85.0% gross margin as flash prices rose"},
   {"layer": "passive", "item": "Western Digital, quarter GAAP operating income", "value": "$2,046 million", "unit": "USD", "kind": "reported", "cpo_effect": "Hard-drive revenue up 55%, far slower than flash"},
   {"layer": "active_system", "item": "SK hynix, quarter operating profit", "value": "KRW 83.3338 trillion", "unit": "KRW", "kind": "reported", "cpo_effect": "80% operating margin as HBM4 shipments began in earnest"},
   {"layer": "active_system", "item": "Samsung Device Solutions division, quarter operating profit", "value": "KRW 106.5 trillion", "unit": "KRW", "kind": "reported", "cpo_effect": "Memory business at an all-time high for quarterly revenue and operating profit"},
   {"layer": "active_system", "item": "Micron Cloud Memory, quarter operating income", "value": "$12,375.1 million (est.)", "unit": "USD", "kind": "estimate", "cpo_effect": "Sells Micron's HBM; operating margin 76%"},
   {"layer": "compute", "item": "NVIDIA data center, quarter revenue", "value": "$107.6 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Vera Rubin uses 12 HBM4 stacks per GPU, 288 GB in total, by TechTimes' account"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year revenue growth in reporting currency. Layers: passive here means storage; active/system means memory. Fiscal periods and segment definitions differ, so the comparison is not like for like.",
  "method": "Reported growth from each company's release or filing. Micron's Cloud Memory and Core Data Center growth is derived from the business-unit revenue table in its fourth-quarter release.",
  "labels": {"layers": {"passive": "Storage (SSD and hard drives)", "active_system": "Memory (DRAM and HBM)"}},
  "cites": ["S1", "S2", "S8", "S10", "S11"],
  "rows": [
   {"company": "Sandisk", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 378, "growth_basis": "reported", "revenue": "$11.0 billion", "note": "First fiscal quarter; gross margin 85.0%"},
   {"company": "Western Digital", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 55, "growth_basis": "reported", "revenue": "$4.38 billion", "note": "First fiscal quarter; hard drives; gross margin 57.8%"},
   {"company": "SK hynix", "segment": "Company, third quarter", "layer": "active_system", "currency": "KRW", "growth": 328, "growth_basis": "reported", "revenue": "KRW 104.6155 trillion", "note": "Operating margin 80%"},
   {"company": "SK hynix", "segment": "Company, first nine months", "layer": "active_system", "currency": "KRW", "growth": 267.7, "growth_basis": "reported", "revenue": "Won 236.5 trillion", "note": "Cumulative revenue"},
   {"company": "Micron", "segment": "Cloud Memory Business Unit", "layer": "active_system", "currency": "USD", "growth": 258.4, "growth_basis": "reported", "revenue": "$16.3 billion", "note": "Fourth fiscal quarter; growth derived"},
   {"company": "Micron", "segment": "Core Data Center Business Unit", "layer": "active_system", "currency": "USD", "growth": 1041.5, "growth_basis": "reported", "revenue": "$18.0 billion", "note": "Fourth fiscal quarter; growth derived from a low base"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (products, capacity, fabs, contracts, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S13"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "SK hynix third quarter 2026 financial results release", "url": "https://news.skhynix.com/en/q3-2026-business-results/", "date": "2026-10-28", "tier": "VRF", "used_for": "Third-quarter results, margins, cash and net cash, HBM4 and NAND outlook, long-term agreements, demand outlook, investment plans, shareholder returns, dividend, Solidigm IPO decision"},
 {"id": "S2", "title": "SK hynix quarterly business report, January to September 2026 (Form 6-K)", "url": "https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm", "date": "2026-11-16", "tier": "VRF", "used_for": "Consolidated income statement, balance sheet and cash flows, market share, price trends, utilisation, capital commitments, investment disclosures, supply agreement terms, guarantees"},
 {"id": "S3", "title": "SK hynix prospectus for its American depositary share offering (Form 424B4)", "url": "https://www.sec.gov/Archives/edgar/data/2120882/000119312526299963/d32785d424b4.htm", "date": "2026-07-10", "tier": "VRF", "used_for": "HBM, DRAM and NAND market shares, fabs, M15X, Yongin, P&T7 and Indiana plans, customer and regional concentration, Gartner forecasts, NVIDIA partnership, Solidigm acquisition, offering proceeds"},
 {"id": "S4", "title": "SK hynix second quarter 2026 financial results release", "url": "https://news.skhynix.com/en/q2-2026-business-results/", "date": "2026-07-29", "tier": "VRF", "used_for": "Second-quarter results, HBM4 and HBM4E status, long-term agreements, net cash, capacity plans"},
 {"id": "S5", "title": "SK hynix first quarter 2026 financial results release", "url": "https://news.skhynix.com/en/q1-2026-business-results/", "date": "2026-04-23", "tier": "VRF", "used_for": "First-quarter 2026 and 2025 results, fourth-quarter 2025 results, net cash, Solidigm QLC synergies"},
 {"id": "S6", "title": "SK hynix Form 6-K: decision on acquisition of shares (SPC2, Kioxia)", "url": "https://www.sec.gov/Archives/edgar/data/2120882/000119312526469266/d79768d6k.htm", "date": "2026-11-20", "tier": "VRF", "used_for": "Kioxia indirect interest, share count and scheduled acquisition date"},
 {"id": "S7", "title": "SK hynix Form 6-K: response to disclosure inquiry on an Ohio DRAM fab", "url": "https://www.sec.gov/Archives/edgar/data/2120882/000119312526482781/d150693d6k.htm", "date": "2026-12-01", "tier": "VRF", "used_for": "Clarification that no Ohio DRAM fab construction has been decided"},
 {"id": "S8", "title": "Micron fiscal 2026 fourth quarter and full year results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm", "date": "2026-09-30", "tier": "VRF", "used_for": "Peer business-unit revenue and operating margins"},
 {"id": "S9", "title": "Samsung Electronics third quarter 2026 results release", "url": "https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results", "date": "2026-10-29", "tier": "VRF", "used_for": "Device Solutions division revenue and operating profit, memory business commentary"},
 {"id": "S10", "title": "Sandisk fiscal first quarter 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/2023554/000162828026068243/sndkq1-27ex991xpressrelease.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer revenue growth, gross margin and operating income"},
 {"id": "S11", "title": "Western Digital fiscal first quarter 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/106040/000162828026066882/a4ex991-pressreleaseq127.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Peer revenue growth, gross margin and operating income"},
 {"id": "S12", "title": "NVIDIA third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm", "date": "2026-11-17", "tier": "VRF", "used_for": "Data center revenue and growth"},
 {"id": "S13", "title": "Faraday evidence pack for SK hynix, weighted signal computation", "url": "faraday:evidence-pack/a7853096-e692-487e-ac34-05dc021eab1f", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S14", "title": "TechTimes: Nvidia Vera Rubin enters full production; Samsung, SK Hynix, Micron named HBM4 suppliers", "url": "https://www.techtimes.com/articles/317539/20260602/nvidia-vera-rubin-enters-full-production-samsung-sk-hynix-micron-named-hbm4-suppliers.htm", "date": "2026-06-02", "tier": "SRC", "used_for": "Analyst estimates of HBM4 allocation shares and HBM content per GPU"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]
def M(value, *pairs, op=None):
    """KRW trillions restated from bare KRW-million table figures in S2."""
    nums = [p.replace(",", "").replace(" million", "") for p in pairs]
    f = (op or nums[0]) + " / 1000000"
    return D(value, f, *I("S2", *pairs))

INCQ3 = "((83333818 - 11383390) / (104615483 - 24448929))"
q3 = I("S2", "83,333,818", "11,383,390", "104,615,483", "24,448,929")
ROIC = "(181486709 * (1 - 50989618 / 225033713) - 28036745 * (1 - 5110291 / 32812240)) / ((309087581 + 4555314 + 11244276) - (120666751 + 8161757 + 14086148))"
derived = [
 D("89.1%", "(181486709 - 28036745) / (236510516 - 64320022)", *I("S2", "181,486,709", "28,036,745", "236,510,516", "64,320,022")),
 D("KRW 153.4 trillion", "(181486709 - 28036745) / 1000000", *I("S2", "181,486,709", "28,036,745")),
 D("KRW 172.2 trillion", "(236510516 - 64320022) / 1000000", *I("S2", "236,510,516", "64,320,022")),
 D("89.8%", INCQ3, *q3),
 D("90.1%", "(83333818 - 60542608) / (104615483 - 79318746)", *I("S2", "83,333,818", "60,542,608", "104,615,483", "79,318,746")),
 D("76.7%", "181486709 / 236510516", *I("S2", "181,486,709", "236,510,516")),
 D("43.6%", "28036745 / 64320022", *I("S2", "28,036,745", "64,320,022")),
 D("KRW 17.6 trillion", "17639.1 / 1000", ("17,639.1", "S5")),
 M("KRW 97.1 trillion", "97,146,675"),
 M("KRW 20.4 trillion", "20,429,273"),
 M("KRW 12.2 trillion", "12,170,116"),
 M("KRW 62.5 trillion", "62,485,891"),
 M("KRW 145.6 trillion", "145,634,314"),
 M("KRW 32.5 trillion", "32,511,390"),
 M("KRW 31.0 trillion", "30,998,642"),
 M("KRW 15.6 trillion", "15,648,350"),
 D("13.1%", "30998642 / 236510516", *I("S2", "30,998,642", "236,510,516")),
 D("24.3%", "15648350 / 64320022", *I("S2", "15,648,350", "64,320,022")),
 D("21.3%", "30998642 / 145634314", *I("S2", "30,998,642", "145,634,314")),
 M("KRW 42.7 trillion", "42,706,201 million"),
 M("KRW 6.7 trillion", "6,667,863 million"),
 D("6.4 times", "42706201 / 6667863", *I("S2", "42,706,201 million", "6,667,863 million")),
 D("KRW 13,331 million", "13331", ("13,331", "S2")),
 M("KRW 39.1 trillion", "39,142,782"),
 M("KRW 28.8 trillion", "28,841,739"),
 D("~64.1%", ROIC, *I("S2", "181,486,709", "50,989,618", "225,033,713", "28,036,745", "5,110,291", "32,812,240", "309,087,581", "4,555,314", "11,244,276", "120,666,751", "8,161,757", "14,086,148")),
 D("KRW 94.2 trillion", "104615483 * 0.9 / 1000000", ("104,615,483", "S2")),
 D("KRW 73.9 trillion", f"(83333818 - 104615483 * 0.1 * {INCQ3}) / 1000000", *q3),
 D("78.5% (est.)", f"(83333818 - 104615483 * 0.1 * {INCQ3}) / (104615483 * 0.9)", *q3),
 D("KRW 83.7 trillion", "104615483 * 0.8 / 1000000", ("104,615,483", "S2")),
 D("KRW 64.6 trillion", f"(83333818 - 104615483 * 0.2 * {INCQ3}) / 1000000", *q3),
 D("77.1% (est.)", f"(83333818 - 104615483 * 0.2 * {INCQ3}) / (104615483 * 0.8)", *q3),
 D("KRW 45.6 trillion", "104615483 * (28036745 / 64320022) / 1000000", *I("S2", "104,615,483", "28,036,745", "64,320,022")),
 D("43.6% (est.)", "28036745 / 64320022", *I("S2", "28,036,745", "64,320,022")),
 D("72.4%", "106.5 / 147.1", *I("S9", "KRW 106.5 trillion", "KRW 147.1 trillion")),
 D("258.4%", "(16283 - 4543) / 4543", *I("S8", "16,283", "4,543")),
 D("1,041.5%", "(18002 - 1577) / 1577", *I("S8", "18,002", "1,577")),
 D("$16.3 billion", "16283 / 1000", ("16,283", "S8")),
 D("$18.0 billion", "18002 / 1000", ("18,002", "S8")),
 D("$8,780 million", "8780", ("$8,780", "S10")),
 D("$2,046 million", "2046", ("$2,046", "S11")),
 D("$12,375.1 million (est.)", "16283 * 0.76", *I("S8", "16,283", "76")),
 D("28.1%", "20.45 / 72.7", *I("S13", "20.45", "72.7")),
 D("63.5%", "245.15 / 386.1", *I("S13", "245.15", "386.1")),
 D("19.8%", "76.5 / 386.1", *I("S13", "76.5", "386.1")),
]

spec = {
 "company_uid": "cmp_d9a49958cd1d5ddf",
 "title": "SK hynix: the HBM leader turns scarcity into contracts",
 "subtitle": "HBM for AI accelerators has lifted SK hynix to an 80% operating margin; long-term supply agreements and new plants in Korea and Indiana are its bid to make that last.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack a7853096-e692-487e-ac34-05dc021eab1f, SK hynix's Form 6-K and 424B4 filings on SEC EDGAR and its English results releases on news.skhynix.com, fetched the same day.",
}
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
