import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("Micron has turned the AI build-out into the most profitable year in its history. In fiscal 2026 its two data center "
  "business units, Cloud Memory and Core Data Center, earned $60,764 million of operating income on $80,677 million of revenue, "
  "and company revenue rose 256% to $133.2 billion. Customers prepaid $12.75 billion to lock in supply under take-or-pay agreements. "
  "The question is whether those contracts, and new fabs in Idaho and New York backed by up to $6.4 billion of CHIPS Act grants, outlast the price cycle.")

punchline = ("Memory is now a scarce input for AI data centers: Micron's Cloud Memory unit earned a 72% operating margin in fiscal 2026, "
  "and customers are prepaying billions to secure supply into 2031.")

tiles = [
 {"value": "$43.09 billion", "label": "Cloud Memory Business Unit revenue in fiscal 2026, up from $13.52 billion; the unit sells HBM to all data center customers", "cites": ["S3"]},
 {"value": "84.9%", "label": "Cloud Memory incremental operating margin, fiscal 2026 against fiscal 2025 (derived: $25,096 million of added operating income on $29,561 million of added revenue)", "cites": ["S3"]},
 {"value": "$32 billion", "label": "Customer financial commitments under 26 strategic customer agreements, the vast majority cash deposits; remaining performance obligations approximately $150 billion", "cites": ["S2"]},
 {"value": "20.5%", "label": "Net capital expenditure to revenue in fiscal 2026 (derived: $27,367 million on $133,188 million), down from 36.9% in fiscal 2025", "cites": ["S1"]},
]

sections = [
 {"heading": "The demand evidence",
  "kicker": "AI servers are absorbing memory faster than the industry can build it, and HBM is pulling supply away from everything else.",
  "paragraphs": [
   P("Micron's fiscal 2026, which ended on 3 September 2026, was defined by data center demand. Revenue was 3 1/2 times the prior year's, data center revenue rose fourfold and DRAM revenue passed $100 billion for the first time; the annual report puts it at $100.68 billion against $28.58 billion a year earlier. "
     "Management's diagnosis in the annual report is blunt: AI-driven memory and storage demand growth is outpacing industry supply, and the shortfall has forced decisions on supply allocation that may affect certain customers and end markets.", "S2", "S3"),
   P("The cloud memory story is HBM, the stacked DRAM that sits beside every AI accelerator. Micron's Cloud Memory Business Unit sells memory to large hyperscale cloud customers and HBM to all data center customers. "
     "HBM3E 12-high was the majority of its HBM shipments in fiscal 2026, and volume production of HBM4 36GB 12-high began during the year. By the third quarter Micron had shipped over $1 billion of HBM4 revenue, with the HBM4 12-high ramp tracking twice as fast as HBM3E 12-high. "
     "In the fourth quarter HBM revenue grew faster than total company revenue, and Micron says it has completed agreements for the vast majority of its calendar 2027 HBM bit supply, with significant price increases year over year.", "S2", "S3", "S6"),
   P("Each HBM generation also consumes more wafer capacity per bit, which tightens supply of conventional DRAM; in Micron's words, HBM's growth and increasing trade ratio with every new generation further pressures non-HBM supply. That spillover is why the price gains spread across the portfolio. "
     "Fourth-quarter DRAM revenue rose 343% year over year to $39.8 billion, with prices up in the high-teens percentage range sequentially, and NAND revenue rose 526% to $14.1 billion as prices rose approximately 30%. "
     "Data center SSD revenue was nearly $10 billion, more than 10 times the year-ago quarter and over two-thirds of NAND revenue, helped by AI context storage and the displacement of hard drives.", "S2", "S6"),
   P("Micron expects the shortage to deepen. It forecasts industry DRAM bit shipments growing in the low-20s percentage range in calendar 2027 and 2028 and NAND bits in the mid-20s, with both industries supply constrained, and server unit growth in the high-teens percentage range in calendar 2026 and 2027. "
     "Management says it has no line of sight to when supply and demand will return to balance. A leading competitor reports the same conditions: Samsung's memory business set an all-time high for quarterly revenue and operating profit in the third quarter of 2026, and Samsung said semiconductor demand is set to remain robust.", "S2", "S9"),
  ]},
 {"heading": "The numbers",
  "kicker": "Revenue more than tripled, and almost all of the increase fell through to profit.",
  "paragraphs": [
   P("Fiscal 2026 revenue was $133,188 million against $37,378 million, GAAP gross margin rose to 80.7% from 39.8%, and GAAP net income reached $84,969 million against $8,539 million. "
     "The acceleration came late in the year: quarterly revenue went from $13,643 million in the first quarter to $23,860 million in the second, $41,456 million in the third and $54,229 million in the fourth, which carried a GAAP gross margin of 86.8%. "
     "Net income in the fourth quarter alone, $37,701 million, was more than four times net income for the whole of fiscal 2025.", "S1", "S4", "S5"),
   P("Every business unit shared in the gains, but the two that serve data centers now lead. In the fourth quarter Core Data Center revenue was $18,002 million, up from $1,577 million a year earlier, at a 90% gross margin and an 85% operating margin; Cloud Memory revenue was $16,283 million against $4,543 million, at 83% and 76%. "
     "Together they were 63.2% of quarterly revenue (derived). For the full year the annual report shows Cloud Memory operating income of $31,225 million, a 72% margin, and Core Data Center $29,539 million at 79%; Mobile and Client earned 80% and Automotive and Embedded 71%.", "S1", "S3"),
   P("Cloud Memory's margin is the telling exception. Its gross margin held at 83% in the fourth quarter while the other three units' rose, because a higher HBM mix offset higher pricing, and its operating margin slipped to 76% from 78% in the third quarter. "
     "Micron says the price increases it has agreed for calendar 2027 HBM are narrowing the gross margin gap with conventional DRAM, which implies that HBM still carries a lower gross margin than the commodity parts it displaces. For a supplier whose strategic product is HBM, that gap is the margin risk to watch.", "S1", "S2"),
   P("Guidance points higher again. Micron guided first-quarter fiscal 2027 revenue to $61.5 billion plus or minus $1.5 billion at a GAAP gross margin of approximately 85.95%, expects sequential revenue growth in every quarter of fiscal 2027 and calls the first quarter the floor for gross margins this year. "
     "It expects operating expenses to rise by approximately $2.5 billion in fiscal 2027, mainly for research and development and incentive pay, and a tax rate of around 15.5%.", "S1", "S2"),
  ]},
 {"heading": "Unit economics: an 84.9% incremental margin",
  "kicker": "An extra dollar of memory revenue is now almost all profit, which makes the downside as steep as the upside.",
  "paragraphs": [
   P("Measured on Micron's own business-unit disclosures, the incremental economics are extraordinary. Cloud Memory added $29,561 million of revenue in fiscal 2026 and $25,096 million of operating income, an incremental operating margin of 84.9% (derived). "
     "Core Data Center did better, at 90.1% (derived), and the company as a whole converted 93.5% of its added revenue into GAAP operating income (derived). "
     "The annual report attributes the higher operating income in every unit primarily to higher average selling prices, with higher bit shipments also helping Cloud Memory, Core Data Center and Automotive and Embedded.", "S1", "S3"),
   P("That is the signature of a price-led cycle, not of operating leverage alone. Cloud Memory revenue rose 219% for the year on higher prices and bit shipments, and DRAM revenue grew from $28.58 billion to $100.68 billion. "
     "Because margins this high on the increment are mostly price, the arithmetic also runs in reverse. If Cloud Memory revenue fell 10% from its fiscal 2026 level and profit fell at the 84.9% incremental margin, its operating income would drop from $31,225 million to about $27,567.3 million (estimate); "
     "a return to the fiscal 2025 margin of 45% on fiscal 2026 revenue would leave about $19,388.3 million (estimate).", "S3"),
   P("Capital intensity has fallen because revenue grew faster than spending. Net capital expenditure, after government incentives, was $27,367 million in fiscal 2026, or 20.5% of revenue (derived), against $13,804 million and 36.9% in fiscal 2025 (derived). "
     "Gross spending on property, plant and equipment was $30,712 million, 23.1% of revenue (derived), offset by $3,316 million of government incentives. Adjusted free cash flow was $62,308 million.", "S1"),
   P("Customers are now helping to pay for capacity. Under its take-or-pay strategic customer agreements Micron received cash deposits of $12.75 billion in fiscal 2026, nearly all scheduled to be repaid between 2029 and 2031; the deposits equalled 46.6% of the year's net capital expenditure (derived). "
     "They are reported in financing activities, so they raise cash balances but not free cash flow, and noncurrent customer contract liabilities rose to $12,895 million from $142 million. "
     "A rough incremental return, the rise in after-tax operating income over the rise in equity plus debt, is about 101.6% (estimate); it is flattered by one peak year's retained profit and says little about returns on the fabs now under construction.", "S1", "S2", "S3"),
  ]},
 {"heading": "Capacity and the US fab buildout",
  "kicker": "Micron is adding cleanroom space on three continents, with its largest new DRAM fabs in Idaho and New York backed by CHIPS Act grants.",
  "paragraphs": [
   P("Micron cannot meet demand from its existing plants. Its first fab in Boise, Idaho, under construction since October 2023, is projected to produce its first DRAM wafers in mid-calendar 2027, and a second Idaho fab, on which construction began in 2026, is expected to start output in late calendar 2028. "
     "In Clay, New York, where Micron plans up to four fabs over the next 20-plus years, it broke ground in January 2026, poured the first concrete in July 2026 and expects initial wafer output in calendar 2030.", "S2", "S3"),
   P("Public money underpins the US plan. Micron holds CHIPS Act direct funding agreements for up to $6.1 billion for the Idaho and New York fabs, plus up to $275 million to modernize its fab in Manassas, Virginia, for total grants of up to $6.4 billion, and it receives a 35% investment tax credit on qualified US semiconductor manufacturing investment. "
     "New York has offered up to $5.5 billion over 20-plus years under a non-binding term sheet. In August 2026 Micron also announced Micron Research Labs in Boise, backed by a planned investment of approximately $10 billion over the next decade.", "S3"),
   P("Outside the US, new capacity arrives sooner. Micron bought a fab in Tongluo, Taiwan, from Powerchip Semiconductor Manufacturing Corporation for $1.8 billion in March 2026 and expects meaningful shipments from it in mid-calendar 2027. "
     "Its Singapore HBM advanced packaging facility, where cleanroom preparation is ahead of plan, is expected to start output in early calendar 2027, and a cleanroom expansion at Hiroshima in Japan is due in late calendar 2028. "
     "Micron cautions that new fabs become meaningful only a few quarters after initial output, which is why it plans to raise fiscal 2027 capex above prior plans, mostly construction spending to bring cleanroom space forward.", "S2", "S3"),
   P("Spending is accelerating accordingly. Micron projects net capex of around $11.5 billion in the first quarter of fiscal 2027 and approximately $25 billion in the first half, higher again in the second half, against $10,774 million in the fourth quarter of fiscal 2026, and expects construction capex to grow meaningfully faster than equipment capex. "
     "It intends to increase capital returns from the second anniversary of its definitive CHIPS agreements and, over time, to return 100% of excess cash to shareholders.", "S1", "S2"),
  ]},
 {"heading": "Contracts, customers and the wallet",
  "kicker": "Take-or-pay agreements are Micron's attempt to turn a cyclical commodity into contracted supply.",
  "paragraphs": [
   P("The strategic customer agreements are the structural change. Micron has signed 26, which it estimates at over 35% of its revenue through 2030, and some now extend into 2031. All carry take-or-pay volumes. "
     "Three-quarters of the expected revenue has a defined pricing framework, mostly bands with floor and ceiling prices, and the rest is repriced periodically at market. Remaining performance obligations are approximately $150 billion, counting only agreements with a determined pricing framework, at committed volumes and minimum prices. "
     "Micron says that even at floor prices it expects margins meaningfully above any prior cycle peak.", "S2", "S3"),
   P("The agreements concentrate as well as stabilize. In each of the last three years approximately one-half of Micron's revenue came from its top ten customers. For buyers, deposits are the price of assurance: customers have committed $32 billion, the vast majority in cash, and Micron may retain all or part of a deposit if a customer misses its minimum purchase commitments.", "S2", "S3"),
   P("Within the AI hardware wallet, memory now earns margins once reserved for compute. NVIDIA's data center revenue was $107.6 billion in its third fiscal quarter, up 110%; Micron's two data center units booked $34,285 million in its quarter to early September (derived). "
     "Micron does not disclose its HBM market share. Supply-chain analysts cited by TechTimes estimated that SK Hynix held about 60–70% of the HBM4 allocation for NVIDIA's Vera Rubin platform and Samsung about 25–30%, with Micron the remainder; that is an industry estimate, not a reported figure. "
     "Samsung's Device Solutions division, which includes its memory business, posted KRW 147.1 trillion of revenue and KRW 106.5 trillion of operating profit in its third quarter.", "S1", "S9", "S10", "S12"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "Storage and memory peers show the same price surge, so the cycle is industry-wide rather than Micron's alone.",
  "paragraphs": [
   P("Sandisk's fiscal first-quarter revenue rose 378% to $11,031 million at an 85.0% gross margin, a growth rate close to Micron's 526% in NAND. Western Digital, a hard-drive maker, grew 55% at a 57.8% gross margin, slower growth that fits Micron's account of flash displacing hard drives in data center storage. "
     "Micron's Core Data Center unit grew 1,041.5% year over year in the fourth quarter (derived), the fastest line in the peer set, from a low base of $1,577 million.", "S1", "S2", "S7", "S8"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage surged with the strategic agreements and the results, and market commentary took a large share of it.",
  "paragraphs": [
   P("The evidence pack holds 523 distinct headlines from January to November 2026: 6 from issuer releases, filings or wires, 372 from named trade or business publishers and 145 from aggregators or stock-commentary sites. "
     "Weighted volume rose from 16.8 in June to 47.55 in July and peaked at 56.6 in August, when market commentary carried 50.8% of the weight (derived). Over the eleven months operating news took 55.3% of the weighted total and market commentary 35.4% (derived). "
     "The sources carry no share-price data, so this briefing draws no conclusion about valuation.", "S11"),
  ]},
]

take = {
 "position": "We think Micron has become a core supplier to AI infrastructure whose fiscal 2026 margins rest mainly on price; its take-or-pay agreements and customer deposits make the next two years more predictable, but judge it on whether HBM margins converge with conventional DRAM and whether the Idaho, Tongluo and Singapore capacity arrives on schedule in calendar 2027.",
 "basis": "Fiscal 2026 Cloud Memory operating margin of 72% and an incremental margin of 84.9% (derived), driven primarily by higher average selling prices; 26 strategic customer agreements with $32 billion of customer commitments and remaining performance obligations of approximately $150 billion; first Idaho DRAM wafer output projected for mid-calendar 2027. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Memory, not compute, may set your build schedule. Micron has sold the vast majority of its calendar 2027 HBM bit supply at significantly higher prices and is allocating scarce supply, so securing volume now means a take-or-pay agreement backed by a cash deposit, part of the $32 billion customers have committed. Negotiate the floor and ceiling price bands and the deposit repayment terms, which fall between 2029 and 2031.", "cites": ["S2", "S3"]},
  {"persona": "institutional_investors", "implication": "These are cycle-peak economics: with an 84.9% incremental margin, a 10% fall in Cloud Memory revenue would cut its operating income to about $27,567.3 million (estimate) from $31,225 million. Watch whether the floor-price bands behind approximately $150 billion of remaining performance obligations hold margins up, and treat the $12.75 billion of deposits as repayable liabilities, not free cash.", "cites": ["S2", "S3"]},
  {"persona": "competing_vendors", "implication": "Micron is competing on US manufacturing and contract terms: CHIPS Act grants of up to $6.4 billion, fabs in Idaho, New York and Virginia, and the industry's first custom HBM4E implementation with NVIDIA. Rivals with larger HBM allocations, SK Hynix and Samsung on analyst estimates, should expect Micron to sell assured US-made supply rather than cut price.", "cites": ["S2", "S3", "S12"]},
 ],
}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Cloud Memory incremental operating margin, fiscal 2026 against fiscal 2025", "value": "84.9%", "kind": "derived", "formula": "(31,225 - 6,129) / (43,085 - 13,524)", "cites": ["S3"]},
  {"key": "incremental_margin", "label": "Core Data Center incremental operating margin, fiscal 2026 against fiscal 2025", "value": "90.1%", "kind": "derived", "formula": "(29,539 - 2,180) / (37,592 - 7,229)", "cites": ["S3"]},
  {"key": "incremental_margin", "label": "Company incremental GAAP operating margin, fiscal 2026 against fiscal 2025", "value": "93.5%", "kind": "derived", "formula": "(99,340 - 9,770) / (133,188 - 37,378)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Cloud Memory incremental operating margin, fourth quarter against a year earlier", "value": "~86.8%", "kind": "estimate", "formula": "(16,283 x 76% - 4,543 x 48%) / (16,283 - 4,543); the quarterly operating margins are printed rounded", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Net capital expenditure to revenue, fiscal 2026", "value": "20.5%", "kind": "derived", "formula": "27,367 / 133,188; it was 13,804 / 37,378 = 36.9% in fiscal 2025", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Gross property, plant and equipment spending to revenue, fiscal 2026", "value": "23.1%", "kind": "derived", "formula": "30,712 / 133,188", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Incremental after-tax operating return on the rise in equity plus debt, fiscal 2026 against fiscal 2025", "value": "~101.6%", "kind": "estimate", "formula": "(99,340 x (1 - 14.8%) - 9,770 x (1 - 11.6%)) / ((138,378 + 4,688 + 491) - (54,165 + 14,017 + 560)); effective tax rates from the 10-K; inflated by one year's retained profit", "cites": ["S1", "S3"]},
  {"key": "customer_funding", "label": "Cash deposits received under strategic customer agreements, fiscal 2026", "value": "$12.75 billion", "kind": "reported", "formula": "", "cites": ["S3"]},
  {"key": "other", "label": "Customer deposits as a share of net capital expenditure, fiscal 2026", "value": "46.6%", "kind": "derived", "formula": "12,747 / 27,367", "cites": ["S1"]},
  {"key": "other", "label": "Remaining performance obligations under strategic customer agreements", "value": "approximately $150 billion", "kind": "reported", "formula": "", "cites": ["S2"]},
 ],
 "absorption": [
  {"scenario": "Cloud Memory revenue -10% against fiscal 2026, profit falls at the 84.9% incremental margin", "sales": "$38,776.5 million", "net_income": "$27,567.3 million", "margin": "71.1% (est.)", "kind": "estimate"},
  {"scenario": "Cloud Memory revenue -20% against fiscal 2026, profit falls at the same margin", "sales": "$34,468 million", "net_income": "$23,909.5 million", "margin": "69.4% (est.)", "kind": "estimate"},
  {"scenario": "Revenue holds but the margin reverts to the fiscal 2025 level", "sales": "$43,085 million", "net_income": "$19,388.3 million", "margin": "45% (est.)", "kind": "estimate"},
 ],
 "verdict": "On Micron's own segment data the AI memory business is enormously profitable at the margin: Cloud Memory turned 84.9 cents of every added dollar of fiscal 2026 revenue into operating income (derived), net capital expenditure fell to 20.5% of revenue, and customers prepaid $12.75 billion toward new capacity. The weakness is the source of that margin, which is price. If prices fall, profit falls at nearly the same steep rate, so the durability case rests on the floor-price bands in the strategic agreements, which Micron says still yield margins above any prior cycle peak.",
 "cites": ["S1", "S2", "S3"],
}

change_view = [
 {"title": "Prices roll over", "text": "Fiscal 2026 margins rest primarily on higher average selling prices. If Cloud Memory revenue fell 20% from its fiscal 2026 level, with profit falling at the 84.9% incremental margin, its operating income would drop to about $23,909.5 million (estimate) from $31,225 million, and a return to the fiscal 2025 margin of 45% would leave about $19,388.3 million. The floor-price bands would then become the real test of the business model."},
 {"title": "The HBM margin gap persists", "text": "Micron says HBM price increases are narrowing, not closing, the gross margin gap with conventional DRAM. If HBM4 and HBM4E stay below conventional DRAM on margin while consuming more wafer capacity per bit, a richer HBM mix would dilute Cloud Memory's margin, as it already held its gross margin flat at 83% in the fourth quarter while the other units' rose."},
 {"title": "Capacity slips, or arrives all at once", "text": "Micron's calendar 2027 supply rests on first wafer output from the first Idaho fab, Tongluo shipments in mid-calendar 2027 and Singapore HBM packaging in early calendar 2027. Delays would cap its share of a constrained market; equally, if industry cleanroom additions outrun the low-20s percentage DRAM bit growth Micron forecasts, the shortage that justifies record capex could end before New York output begins in calendar 2030."},
]

watch = [
 {"when": "December 2026, increased capital returns", "date": "2026-12-09", "estimated": False, "trigger": "Micron's stated start of higher capital returns on the second anniversary of its definitive CHIPS agreements, and the scale it chooses against a goal of returning 100% of excess cash over time.", "cites": ["S2"]},
 {"when": "Late December 2026, first-quarter fiscal 2027 results", "date": "2026-12-17", "estimated": True, "trigger": "Whether revenue lands within the $61.5 billion plus or minus $1.5 billion guided, and whether gross margin of approximately 86.25% (non-GAAP) proves to be the year's floor, as management expects.", "cites": ["S1", "S2"]},
 {"when": "Early calendar 2027, Singapore HBM packaging", "date": "2027-03-31", "estimated": True, "trigger": "Initial output from the Singapore HBM advanced packaging facility, which Micron expects to contribute meaningfully to its HBM packaging capacity in the first half of calendar 2027.", "cites": ["S2", "S3", "S6"]},
 {"when": "Mid-calendar 2027, Idaho and Tongluo output", "date": "2027-06-30", "estimated": True, "trigger": "First DRAM wafer output from the first Boise, Idaho fab and meaningful shipments from the Tongluo, Taiwan fab; slippage would extend the shortage, on-time output would test pricing.", "cites": ["S2", "S3"]},
 {"when": "Calendar 2027, HBM4E volume production", "date": "2027-12-31", "estimated": True, "trigger": "Volume production of HBM4E on 1-gamma DRAM, including the custom implementation with NVIDIA, and whether HBM's gross margin gap with conventional DRAM closes.", "cites": ["S2", "S4"]},
]

sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-03": r["event"] = "Second-quarter results"
    if x["month"] == "2026-06": r["event"] = "Third-quarter results and strategic customer agreements"
    if x["month"] == "2026-09": r["event"] = "Fourth-quarter results"
    sv_rows.append(r)

figures = [
 {"type": "agreements_timeline", "title": "Grants, contracts and capacity moves",
  "caption": "Each row starts in the month Micron disclosed or signed it. Values are as disclosed. Strategic customer agreements are take-or-pay; CHIPS Act amounts are maximum direct funding, not cash received.",
  "cites": ["S2", "S3"],
  "rows": [
   {"who": "U.S. Department of Commerce CHIPS Act direct funding, Boise and Clay fabs", "date": "2024-12", "value": "Up to $6.1 billion", "note": "Amended in June 2025 to add a second Boise fab; total unchanged", "start": None, "end": None, "kind": "grant"},
   {"who": "CHIPS Act direct funding, Manassas, Virginia fab", "date": "2025-06", "value": "Up to $275 million", "note": "Brings total CHIPS Act grants to up to $6.4 billion", "start": None, "end": None, "kind": "grant"},
   {"who": "Tongluo, Taiwan fab bought from Powerchip Semiconductor Manufacturing Corporation", "date": "2026-03", "value": "$1.8 billion cash", "note": "Meaningful shipments expected from mid-calendar 2027", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Micron Research Labs, Boise", "date": "2026-08", "value": "Approximately $10 billion over the next decade", "note": "Planned investment", "start": None, "end": None, "kind": "investment"},
   {"who": "Strategic customer agreements, 26 signed", "date": "2026-09", "value": "$32 billion of customer financial commitments", "note": "Estimated at over 35% of revenue through 2030; remaining performance obligations approximately $150 billion", "start": None, "end": None, "kind": "contract"},
   {"who": "Customer cash deposits received under strategic agreements, fiscal 2026", "date": "2026-09", "value": "$12.75 billion", "note": "Nearly all scheduled to be repaid between 2029 and 2031", "start": None, "end": None, "kind": "customer_funding"},
  ]},
 {"type": "financials", "title": "Micron revenue and net income, by quarter",
  "caption": "$ millions, GAAP, as reported in each quarter's results release. Fiscal years end in late August or early September.",
  "labels": {"series": {"sales": "Revenue", "net_income": "GAAP net income"}, "margin": "net margin"},
  "cites": ["S1", "S4", "S5"],
  "rows": [
   {"period": "Q2 FY25", "sales": 8053, "net_income": 1583},
   {"period": "Q3 FY25", "sales": 9301, "net_income": 1885},
   {"period": "Q4 FY25", "sales": 11315, "net_income": 3201},
   {"period": "Q1 FY26", "sales": 13643, "net_income": 5240},
   {"period": "Q2 FY26", "sales": 23860, "net_income": 13785},
   {"period": "Q3 FY26", "sales": 41456, "net_income": 28243},
   {"period": "Q4 FY26", "sales": 54229, "net_income": 37701},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the Cloud Memory unit economics bridge",
  "caption": "Left: Cloud Memory operating margin on the fiscal 2025 base, on the increment and blended in fiscal 2026. Centre: fiscal 2026 net capital expenditure against operating cash flow and customer deposits. Right: Cloud Memory operating income under three scenarios (estimates).",
  "method": "Business-unit revenue and operating income from the fiscal 2026 annual report; net capital expenditure is spending on property, plant and equipment less proceeds from sales and government incentives, from the fourth-quarter release. Absorption scenarios move Cloud Memory operating income at the fiscal 2026 incremental margin of 84.9%, or apply the fiscal 2025 margin of 45%.",
  "labels": {"funding": "Operating cash flow and customer deposits", "series": {"sales": "Cloud Memory revenue", "net_income": "Cloud Memory operating income"}, "margin": "operating margin"},
  "cites": ["S1", "S3"],
  "rows": [
   {"panel": "margin", "label": "Fiscal 2025, base", "value": "45%", "kind": "reported"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "84.9%", "kind": "derived"},
   {"panel": "margin", "label": "Fiscal 2026, blended", "value": "72%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Net capital expenditure, fiscal 2026", "value": "$27,367 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, fiscal 2026", "value": "$89,675 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Proceeds from customer contract liability deposits, fiscal 2026", "value": "$12,747 million", "kind": "reported"},
   {"panel": "absorption", "label": "Fiscal 2026, actual", "sales": "$43,085 million", "net_income": "$31,225 million", "margin": "72%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where Micron plays in a data center",
  "caption": "Micron sells the memory and storage inside the hall: HBM on accelerator packages, server DRAM modules and data center SSDs. It builds wafer fabs, not data centers, and supplies none of the power, cooling or networking plant.",
  "cites": ["S1", "S2", "S3"],
  "rows": [
   {"area": "compute", "role": "plays", "label": "HBM for AI accelerators", "note": "HBM4 36GB 12-high in volume production; Cloud Memory revenue $16.3 billion in the fourth quarter."},
   {"area": "rack_row", "role": "plays", "label": "Server DRAM modules (DDR5 RDIMM, LPDDR SOCAMM)", "note": "Core Data Center revenue $18.0 billion in the fourth quarter; sampling 512GB DDR5 RDIMM modules."},
   {"area": "storage", "role": "plays", "label": "Data center SSDs", "note": "Nearly $10 billion in the fourth quarter, over two-thirds of NAND revenue."},
   {"area": "main_distribution", "role": "adjacent", "label": "Networking", "note": "Supplied by others."},
   {"area": "power_train", "role": "adjacent", "label": "Power and electrical plant", "note": "Supplied by others."},
   {"area": "cooling", "role": "adjacent", "label": "Cooling plant", "note": "Supplied by others."},
   {"area": "building_shell", "role": "adjacent", "label": "Data halls and shells", "note": "Micron builds fabs, not data centers."},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what AI memory demand changes",
  "caption": "Latest reported quarter. Micron's business-unit operating income is estimated from revenue and rounded printed operating margins; Sandisk and Western Digital rows are GAAP operating income; NVIDIA's row is revenue, not profit; Samsung's row is in won. In this briefing the passive layer is storage, active/system is memory and compute is the accelerators memory serves.",
  "method": "Figures from each company's results release: Micron's quarter ended 3 September 2026, Sandisk's and Western Digital's fiscal first quarters ended in early October 2026, Samsung's third quarter ended 30 September 2026 and NVIDIA's third fiscal quarter ended 25 October 2026.",
  "labels": {"layers": {"passive": "Storage (SSD and hard drives)", "active_system": "Memory (DRAM and HBM)", "compute": "Accelerators"}, "shift": "AI memory demand"},
  "cites": ["S1", "S2", "S7", "S8", "S9", "S10", "S12"],
  "rows": [
   {"layer": "passive", "item": "Micron data center SSD, quarter revenue", "value": "nearly $10 billion", "unit": "USD", "kind": "reported", "cpo_effect": "More than 10 times the year-ago quarter; AI context storage and hard-drive displacement widen the SSD market"},
   {"layer": "passive", "item": "Sandisk, quarter GAAP operating income", "value": "$8,780 million", "unit": "USD", "kind": "reported", "cpo_effect": "Revenue up 378% at an 85.0% gross margin"},
   {"layer": "passive", "item": "Western Digital, quarter GAAP operating income", "value": "$2,046 million", "unit": "USD", "kind": "reported", "cpo_effect": "Hard-drive revenue up 55%, far slower than flash"},
   {"layer": "active_system", "item": "Micron Cloud Memory, quarter operating income", "value": "$12,375.1 million (est.)", "unit": "USD", "kind": "estimate", "cpo_effect": "Gross margin flat at 83% as a higher HBM mix offset higher pricing"},
   {"layer": "active_system", "item": "Micron Core Data Center, quarter operating income", "value": "$15,301.7 million (est.)", "unit": "USD", "kind": "estimate", "cpo_effect": "Revenue up from $1,577 million a year earlier"},
   {"layer": "active_system", "item": "Samsung Device Solutions division, quarter operating profit", "value": "KRW 106.5 trillion", "unit": "KRW", "kind": "reported", "cpo_effect": "Memory business at an all-time high for quarterly revenue and operating profit"},
   {"layer": "compute", "item": "NVIDIA data center, quarter revenue", "value": "$107.6 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Vera Rubin uses 12 HBM4 stacks per GPU, 288 GB in total, by TechTimes' account"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year revenue growth in reporting currency. Layers: passive here means storage; active/system means memory. Fiscal periods and segment definitions differ, so the comparison is not like for like.",
  "method": "Reported growth from each company's release. Micron's Cloud Memory and Core Data Center growth is derived from the business-unit revenue table in its fourth-quarter release; Core Data Center sells both server DRAM and data center SSDs.",
  "labels": {"layers": {"passive": "Storage (SSD and hard drives)", "active_system": "Memory (DRAM and HBM)"}},
  "cites": ["S1", "S2", "S7", "S8"],
  "rows": [
   {"company": "Micron", "segment": "NAND (company total)", "layer": "passive", "currency": "USD", "growth": 526, "growth_basis": "reported", "revenue": "$14.1 billion", "note": "Fourth fiscal quarter"},
   {"company": "Sandisk", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 378, "growth_basis": "reported", "revenue": "$11.0 billion", "note": "First fiscal quarter; gross margin 85.0%"},
   {"company": "Western Digital", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 55, "growth_basis": "reported", "revenue": "$4.38 billion", "note": "First fiscal quarter; hard drives; gross margin 57.8%"},
   {"company": "Micron", "segment": "DRAM (company total)", "layer": "active_system", "currency": "USD", "growth": 343, "growth_basis": "reported", "revenue": "$39.8 billion", "note": "Fourth fiscal quarter"},
   {"company": "Micron", "segment": "Cloud Memory Business Unit", "layer": "active_system", "currency": "USD", "growth": 258.4, "growth_basis": "reported", "revenue": "$16.3 billion", "note": "Fourth fiscal quarter; growth derived"},
   {"company": "Micron", "segment": "Core Data Center Business Unit", "layer": "active_system", "currency": "USD", "growth": 1041.5, "growth_basis": "reported", "revenue": "$18.0 billion", "note": "Fourth fiscal quarter; growth derived from a low base"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (products, capacity, fabs, contracts, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S11"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "Micron fiscal 2026 fourth quarter and full year results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm", "date": "2026-09-30", "tier": "VRF", "used_for": "Fourth-quarter and full-year results, business-unit results, guidance, balance sheet, cash flows, capital expenditure and free cash flow"},
 {"id": "S2", "title": "Micron fiscal fourth quarter 2026 earnings call prepared remarks", "url": "https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf", "date": "2026-09-30", "tier": "VRF", "used_for": "Strategic customer agreements, remaining performance obligations, HBM and SSD commentary, DRAM and NAND detail, fab timelines, market outlook, capex and fiscal 2027 guidance"},
 {"id": "S3", "title": "Micron annual report for the fiscal year ended 3 September 2026 (Form 10-K)", "url": "https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm", "date": "2026-10-09", "tier": "VRF", "used_for": "Business-unit revenue and operating income, HBM products, customer agreements and concentration, CHIPS Act funding, fab plans, deposits, tax rate and capex outlook"},
 {"id": "S4", "title": "Micron fiscal 2026 third quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/723125/000072312526000013/a2026q3ex991-pressrelease.htm", "date": "2026-06-24", "tier": "VRF", "used_for": "Third-quarter results, business-unit results and HBM4 and HBM4E product status"},
 {"id": "S5", "title": "Micron fiscal 2026 second quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/723125/000072312526000004/a2026q2ex991-pressrelease.htm", "date": "2026-03-18", "tier": "VRF", "used_for": "Second-quarter fiscal 2026, first-quarter fiscal 2026 and second-quarter fiscal 2025 results"},
 {"id": "S6", "title": "Micron fiscal third quarter 2026 earnings call prepared remarks", "url": "https://s25.q4cdn.com/621799436/files/doc_financials/2026/q3/Q3-FY26-Prepared-Remarks.pdf", "date": "2026-06-24", "tier": "VRF", "used_for": "Data center revenue run rate, HBM4 ramp and revenue, HBM trade ratio"},
 {"id": "S7", "title": "Sandisk fiscal first quarter 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/2023554/000162828026068243/sndkq1-27ex991xpressrelease.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer revenue growth, gross margin and operating income"},
 {"id": "S8", "title": "Western Digital fiscal first quarter 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/106040/000162828026066882/a4ex991-pressreleaseq127.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Peer revenue growth, gross margin and operating income"},
 {"id": "S9", "title": "Samsung Electronics third quarter 2026 results release", "url": "https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results", "date": "2026-10-29", "tier": "VRF", "used_for": "Device Solutions division revenue and operating profit, memory business commentary"},
 {"id": "S10", "title": "NVIDIA third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm", "date": "2026-11-17", "tier": "VRF", "used_for": "Data center revenue and growth"},
 {"id": "S11", "title": "Faraday evidence pack for Micron Technology, weighted signal computation", "url": "faraday:evidence-pack/87947fe8-9a93-4dd9-bb21-a3877a6dd887", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S12", "title": "TechTimes: Nvidia Vera Rubin enters full production; Samsung, SK Hynix, Micron named HBM4 suppliers", "url": "https://www.techtimes.com/articles/317539/20260602/nvidia-vera-rubin-enters-full-production-samsung-sk-hynix-micron-named-hbm4-suppliers.htm", "date": "2026-06-02", "tier": "SRC", "used_for": "Analyst estimates of HBM4 allocation shares and HBM content per GPU"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]

inc = "((31225 - 6129) / (43085 - 13524))"
cm = I("S3", "31,225", "6,129", "43,085", "13,524")
NOP = "(99340 * (1 - 0.148) - 9770 * (1 - 0.116)) / ((138378 + 4688 + 491) - (54165 + 14017 + 560))"
derived = [
 D("$60,764 million", "31225 + 29539", *I("S3", "31,225", "29,539")),
 D("$80,677 million", "43085 + 37592", *I("S3", "43,085", "37,592")),
 D("84.9%", inc, *cm),
 D("$29,561 million", "43085 - 13524", *I("S3", "43,085", "13,524")),
 D("$25,096 million", "31225 - 6129", *I("S3", "31,225", "6,129")),
 D("90.1%", "(29539 - 2180) / (37592 - 7229)", *I("S3", "29,539", "2,180", "37,592", "7,229")),
 D("93.5%", "(99340 - 9770) / (133188 - 37378)", *I("S1", "99,340", "9,770", "133,188", "37,378")),
 D("~86.8%", "(16283 * 0.76 - 4543 * 0.48) / (16283 - 4543)", *I("S1", "16,283", "4,543", "76", "48")),
 D("63.2%", "(16283 + 18002) / 54229", *I("S1", "16,283", "18,002", "54,229")),
 D("$34,285 million", "16283 + 18002", *I("S1", "16,283", "18,002")),
 D("20.5%", "27367 / 133188", *I("S1", "27,367", "133,188")),
 D("36.9%", "13804 / 37378", *I("S1", "13,804", "37,378")),
 D("23.1%", "30712 / 133188", *I("S1", "30,712", "133,188")),
 D("46.6%", "12747 / 27367", *I("S1", "12,747", "27,367")),
 D("~101.6%", NOP, *(I("S1", "99,340", "9,770", "138,378", "4,688", "491", "54,165", "14,017", "560") + I("S3", "14.8", "11.6"))),
 D("258.4%", "(16283 - 4543) / 4543", *I("S1", "16,283", "4,543")),
 D("1,041.5%", "(18002 - 1577) / 1577", *I("S1", "18,002", "1,577")),
 D("$12,375.1 million (est.)", "16283 * 0.76", *I("S1", "16,283", "76")),
 D("$15,301.7 million (est.)", "18002 * 0.85", *I("S1", "18,002", "85")),
 D("$38,776.5 million", "43085 * 0.9", ("43,085", "S3")),
 D("$27,567.3 million", f"31225 - 43085 * 0.1 * {inc}", *cm),
 D("71.1% (est.)", f"(31225 - 43085 * 0.1 * {inc}) / (43085 * 0.9)", *cm),
 D("$34,468 million", "43085 * 0.8", ("43,085", "S3")),
 D("$23,909.5 million", f"31225 - 43085 * 0.2 * {inc}", *cm),
 D("69.4% (est.)", f"(31225 - 43085 * 0.2 * {inc}) / (43085 * 0.8)", *cm),
 D("$19,388.3 million", "43085 * 0.45", ("43,085", "S3"), ("45", "S3")),
 D("50.8%", "28.75 / 56.6", *I("S11", "28.75", "56.6")),
 D("55.3%", "146.7 / 265.45", *I("S11", "146.7", "265.45")),
 D("35.4%", "93.95 / 265.45", *I("S11", "93.95", "265.45")),
]

spec = {
 "company_uid": "cmp_1a1e94a43a2ffe90",
 "title": "Micron Technology: memory becomes the bottleneck of the AI build-out",
 "subtitle": "HBM and data center memory now earn most of Micron's profit; take-or-pay contracts and new US fabs are its bid to make record margins outlast the cycle.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack 87947fe8-9a93-4dd9-bb21-a3877a6dd887, SEC EDGAR primary documents and Micron's investor-relations prepared remarks fetched the same day.",
}

NUM = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?million")
def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d.,]?\d)(?![A-Za-z_])(?!\s?(?:[Mm]illion|[Bb]illion|[Tt]rillion|[Tt]housand|bn|mn|tn|[BMKTkx]\b|%))", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
have = {x["value"].replace(" (est.)", "") for x in derived}
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
for m in NUM.finditer(texts):
    val = f"${m.group(1)}{m.group(2) or ''} million"
    if val in have: continue
    n = float(m.group(1).replace(",", "") + (m.group(2) or ""))
    for sid in [f"S{i}" for i in range(1, 13)]:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(1).replace(",", "") + (m.group(2) or ""), (m.group(1) + (m.group(2) or ""), sid)))
            have.add(val)
            break
    else:
        print("NO IDENTITY SOURCE", val)
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
