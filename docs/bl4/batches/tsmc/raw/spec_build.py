import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]

P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("TSMC makes almost every leading AI accelerator, and its 2026 numbers show what that position is worth: high-performance "
  "computing reached 68% of third-quarter revenue, and each extra NT dollar of sales arrived at a 74.5% operating margin. "
  "The constraint is capacity, above all CoWoS packaging, not demand. Customers had paid NT$359.48 billion to hold capacity "
  "by September, and the 2026 capital budget is US$60 billion to US$64 billion.")

punchline = ("AI chip buyers are queuing for TSMC wafers and CoWoS packaging and paying deposits to hold their place, so "
  "allocation, not price, decides who ships accelerators in 2027.")

tiles = [
  {"value": "68%", "label": "High-performance computing share of TSMC net revenue in the third quarter of 2026, up from 57% a year earlier", "cites": ["S6"]},
  {"value": "74.5%", "label": "Incremental operating margin, third quarter of 2026 against a year earlier (derived: NT$375,760 million on NT$504,325 million)", "cites": ["S1"]},
  {"value": "NT$359.48 billion", "label": "Payments customers had made to retain TSMC capacity at the end of September 2026, up from NT$189.86 billion at the end of 2025", "cites": ["S5"]},
  {"value": "US$60 billion to US$64 billion", "label": "Full-year 2026 capital budget, reiterated in October; US$40.64 billion spent in the first nine months", "cites": ["S7", "S6", "S12"]},
]

sections = [
 {"heading": "The demand evidence",
  "kicker": "TSMC publishes no backlog. Its order book shows up instead as customer deposits for capacity, a platform mix tilting to AI, and guidance that keeps rising.",
  "paragraphs": [
   P("TSMC does not disclose an order backlog. The closest measure in its filings is temporary receipts from customers, which the third-quarter "
     "financial statements describe as payments made by customers to the Company to retain the Company's capacity. They stood at NT$359.48 billion "
     "at the end of September 2026, against NT$189.86 billion at the end of 2025 and NT$223.30 billion a year earlier, an 89.3% increase in nine "
     "months (derived). NT$127.53 billion of the total is classified as noncurrent, which means customers have paid now for capacity that runs "
     "beyond the next twelve months. Refund or offset is settled by mutual consent once the agreed conditions are met, so these are deposits, not "
     "irrevocable purchase commitments.",
     "S5"),
   P("The mix shows where that demand comes from. Revenue from high-performance computing, the platform that holds AI accelerators and data center "
     "processors, was NT$1,013.95 billion in the third quarter, up 81.5% from NT$558.59 billion a year earlier (derived). It reached 68% of net revenue, "
     "against 66% in the second quarter and 57% a year earlier, and it supplied 90.3% of the year-over-year revenue increase (derived). Smartphone revenue "
     "grew 5.3% (derived) and its share fell from 30% to 21%. Customers based in North America accounted for 79% of revenue.",
     "S5", "S6"),
   P("Guidance has moved up through the year. Third-quarter revenue of US$46.72 billion beat the US$44.6 billion to US$45.8 billion range TSMC had "
     "guided in July, and management now guides fourth-quarter revenue of US$52.3 billion to US$54.3 billion and full-year 2026 growth of around 44% in "
     "US dollar terms. October revenue was approximately NT$586.89 billion, up 59.7% from October 2025, taking revenue for January to October to "
     "NT$4,485.62 billion, up 43.3%.",
     "S1", "S2", "S7", "S9"),
   P("The demand is concentrated and, on management's reading, still short of supply. TSMC's ten largest customers accounted for about 78% of 2025 "
     "revenue; the largest alone took 19% and the second largest 17%. On the October call management recalled its guidance that AI accelerator revenue "
     "would compound at a mid- to high-50s percentage from 2024 to 2029, and chief executive C.C. Wei answered that it probably will be higher, adding "
     "that on TSMC's own assessment demand is higher than the supply.",
     "S10", "S7"),
  ]},
 {"heading": "The numbers",
  "kicker": "Third-quarter revenue rose 50.9% to NT$1,494.24 billion while operating income grew 75.0%, as the 2-nanometer ramp began to dilute margins.",
  "paragraphs": [
   P("TSMC reported third-quarter 2026 revenue of NT$1,494.24 billion, up 50.9% year over year and 17.6% from the second quarter, and net income of "
     "NT$763.06 billion, up 68.7%, with diluted earnings per share of NT$29.43. In US dollars revenue was $46.72 billion, up 41.2%. Gross margin was 66.4%, "
     "operating margin 58.7% and net profit margin 51.1%; operating income was NT$876,445 million against NT$500,685 million, a 75.0% rise.",
     "S1"),
   P("The step-up is visible across eight quarters. Net revenue rose from NT$868,461 million in the fourth quarter of 2024 to NT$1,494,243 million in the "
     "third quarter of 2026, and net income from NT$374,680 million to NT$763,064 million. Operating margin climbed from 48.5% in the first quarter of 2025 "
     "(derived) to 54.0% in the fourth quarter, 58.1% in the first quarter of 2026 and 60.3% in the second, before easing to 58.7%.",
     "S1", "S2", "S3", "S4"),
   P("The easing has a named cause. Gross margin fell 1.3 percentage points from the second quarter, which the management report attributes primarily "
     "to the margin dilution from the initial ramp-up of N2 technology. The 2-nanometer node supplied 8% of wafer revenue, against 3% in the second "
     "quarter; 3-nanometer supplied 33%, 5-nanometer 28% and 7-nanometer 10%, so technologies at 7-nanometer and below made up 79% of wafer revenue.",
     "S1", "S6"),
   P("Over the first nine months revenue was NT$3,898.73 billion, against NT$2,762.96 billion a year earlier (derived). Net cash generated by operating "
     "activities was NT$2,402.12 billion, against NT$1,549.47 billion, and acquisitions of property, plant and equipment were NT$1,289.97 billion, against "
     "NT$915.50 billion (derived). Third-quarter free cash flow, in the management report's definition, was NT$476.56 billion, and net cash reserves "
     "reached NT$2,985.40 billion.",
     "S5", "S6"),
  ]},
 {"heading": "Unit economics: a 74.5% incremental margin on a fixed-cost base",
  "kicker": "Full fabs turn growth into profit, capital intensity holds at about a third of revenue, and customers and governments now fund a quarter of the spending.",
  "paragraphs": [
   P("TSMC's operating income rose NT$375,760 million in the third quarter on NT$504,325 million of additional revenue (derived), an incremental "
     "operating margin of 74.5% (derived); the incremental gross margin was 80.1% (derived). Over the first nine months, summing the quarterly releases, "
     "operating income rose NT$930,825 million on NT$1,135,763 million of extra revenue, an incremental margin of 82.0% (derived). The annual report "
     "explains why: because TSMC owns most of its capacity, a significant portion of its operating costs is fixed, so rising utilization lifts margins "
     "and falling demand would compress them.",
     "S1", "S2", "S3", "S10"),
   P("Price and mix did more of the work than volume. Wafer shipments rose 9.6% year over year, to 4,476 (in thousands of 12-inch equivalent wafers), while revenue "
     "rose 50.9%. Revenue per shipped wafer was about NT$333,835, against NT$242,330 a year earlier, a 37.8% increase (derived), as 3-nanometer and "
     "2-nanometer wafers took a larger share.",
     "S1", "S6"),
   P("Capital intensity has not moved. Acquisitions of property, plant and equipment were 33.1% of revenue in the first nine months of 2026 (derived), the "
     "same 33.1% as a year earlier (derived); 2025 capital expenditure of NT$1,272,411 million was 33.4% of that year's revenue (derived). Depreciation ran "
     "at 14.8% of revenue (derived). Proceeds from government grants for property, plant and equipment were NT$167.59 billion over nine months (derived), "
     "equal to 13.0% of capital spending (derived); in the third quarter the management report credits most of NT$198.74 billion of other investing "
     "sources to U.S. Treasury Department Investment Tax Credits. Net of grants, capital spending was 28.8% of revenue (derived).",
     "S1", "S2", "S3", "S4", "S5", "S6", "S10"),
   P("Customers fund part of the build as well. Their capacity deposits rose NT$169.62 billion in nine months (derived), equal to 13.1% of capital "
     "spending (derived), so deposits and grants together covered 26.1% of it (derived). On a rough basis the return on the new capital is very high: "
     "annualising the nine-month rise in operating income, taxing it at the third-quarter effective rate of 16.2% and dividing by the NT$1,027.15 billion "
     "rise in property, plant and equipment over twelve months gives about 101% (estimate). Third-quarter return on equity was 45.5%.",
     "S1", "S2", "S3", "S5", "S6", "S7"),
   P("Two things work against the margin. Overseas fabs cost more to run: management expects them to dilute gross margin by closer to 2% for 2026, "
     "widening to 3% to 4% in the next few years as more fabs ramp in the US. Leading-edge ramps dilute too, as N2 did in the third quarter. Wei's "
     "summary was that there is no ceiling for TSMC's profitability, but a dramatic increase will not happen overnight either, and finance chief Wendell "
     "Huang said that if TSMC does its job right, the increase in revenue will outpace the increase in capital spending.",
     "S6", "S7"),
  ]},
 {"heading": "Capacity and the value chain",
  "kicker": "The bottleneck has moved from transistors to packaging: CoWoS is where AI accelerators queue, and TSMC is building both in Taiwan and abroad.",
  "paragraphs": [
   P("TSMC says it has nearly 20 fabs in progress worldwide: 13 leading-edge and advanced packaging fabs in Taiwan over the next several years and "
     "another five to six overseas. N2 entered high-volume manufacturing in the fourth quarter of 2025 at Hsinchu and Kaohsiung, N2-family annual "
     "capacity is expected to more than double in 2027, and A14 risk production is on track for 2027 with volume production in 2028. For scale, TSMC's "
     "2025 annual capacity exceeded 17 million 12-inch equivalent wafers.",
     "S7", "S10"),
   P("Overseas, TSMC Arizona, wholly owned and based in Phoenix, has completed construction of its second fab; tool move-in is under way and volume "
     "production will begin in the third quarter of 2027, slightly ahead of schedule. Converge Digest reports that the first Phoenix fab has produced "
     "N4 chips since late 2024, the third targets N2 and A16, and construction has begun on a fourth fab and the first US advanced packaging facility, "
     "within a planned Arizona investment of US$265 billion. TSMC Arizona's CHIPS Act agreements include up to US$6.6 billion of direct funding and up "
     "to US$5 billion of proposed loans. In Japan, the 73%-owned JASM in Kumamoto will use 3-nanometer in its second fab, with volume production in "
     "2028; in Germany, the 70%-owned ESMC is building Fab 24 in Dresden with up to EUR5 billion of state aid.",
     "S5", "S7", "S10", "S12"),
   P("Packaging is the constraint that matters most for AI accelerators. CoWoS, TSMC's Chip-on-Wafer-on-Substrate process, puts processor dies and "
     "high-bandwidth memory stacks side by side on a silicon interposer. Wei said TSMC is in real-world production of packages five times the size of a "
     "single lithography field, 5x reticle size, that he does not believe anybody else can do that today, and that it is working on 9x and then 14x. "
     "He also said that CoWoS is still the number one choice for customers while conceding that competitors offer a very competitive solution.",
     "S7", "S13"),
   P("TSMC is now buying packaging capacity in as well as building it. GlobalFoundries signed a $2 billion, five-year agreement to make silicon "
     "interposers for the CoWoS ecosystem at Malta, New York, with volume ramping in the first half of 2028. Converge Digest reports that TSMC said "
     "10–20% of its 2026 budget would go to advanced packaging, testing, mask-making and other activities. In November the board approved capital "
     "appropriations of approximately US$40,926.70 million covering advanced technology and packaging capacity, fab construction and 2027 research "
     "and development, and approved investments of up to US$500 million each in Anthropic, at its initial public offering price, and in OpenAI "
     "preferred stock, taking equity in two of the largest buyers of AI compute.",
     "S13", "S12", "S8"),
  ]},
 {"heading": "The wallet: what each layer earns",
  "kicker": "The accelerator designer still holds the largest revenue pool, but TSMC's 58.7% operating margin makes leading-edge manufacturing one of the richest layers in the AI stack.",
  "paragraphs": [
   P("At the top of the stack, NVIDIA reported revenue of $115.8 billion for its third fiscal quarter, with Data Center revenue of $107.6 billion and a "
     "GAAP gross margin of 74.8%. That revenue is about 2.5 times TSMC's third-quarter US$46.72 billion (derived), but TSMC converts more than half of "
     "its revenue into operating income: 58.7% in the quarter, or NT$876.45 billion.",
     "S16", "S1", "S6"),
   P("Among foundries the gap is wide. Intel Foundry's revenue rose 58% to $6.7 billion, but the segment made an operating loss of $1,853 million, a "
     "margin of -27.7% (derived). GlobalFoundries reported revenue of $1.899 billion at a 30.1% gross margin, and UMC revenue of NT$74.24 billion at a "
     "34.0% gross margin and 25.1% operating margin, with capacity utilization of 92%. TSMC's own mature nodes, 16-nanometer and above, earned wafer "
     "revenue of NT$259.77 billion in the quarter, up 17.1% (derived), about a third of the pace of its advanced nodes.",
     "S14", "S15", "S17", "S5"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "Grouped as mature and specialty foundry (passive) and leading-edge foundry and packaging (active/system), TSMC's AI exposure is growing fastest.",
  "paragraphs": [
   P("In leading-edge foundry, TSMC's high-performance computing revenue grew 81.5% and its 7-nanometer-and-below wafer revenue 50.2% (derived), "
     "against 58% for Intel Foundry, whose revenue is mostly internal, and 41.2% for TSMC's total revenue in US dollars. In mature and specialty foundry, "
     "UMC grew 25.6%, TSMC's 16-nanometer-and-above wafer revenue 17.1% and GlobalFoundries 12.5% (derived). Samsung's foundry results are not "
     "disclosed separately in the sources used here. Fiscal periods and currencies differ, so the comparison is directional.",
     "S5", "S1", "S14", "S15", "S17"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of TSMC peaked in October around the third-quarter results, and operating news, not share-price commentary, carried most of the weight.",
  "paragraphs": [
   P("Faraday's weighted signal measures tier-weighted coverage of TSMC each month. It rose from 21.7 in January to 57.3 in October, about 2.64 times "
     "(derived), and eased to 42.6 in November. July, at 55.65, carried the second-quarter results; October carried the third-quarter results and the "
     "capital budget reiteration. From January to November operating news supplied 75.1% of the weight (derived) and market commentary 11.4% (derived).",
     "S11"),
   P("Most coverage is secondary: of 658 distinct headlines from January to November, 582 came from named trade or business publishers, 60 from "
     "aggregator or stock-commentary sites and 16 from issuer releases, filings or wires. Market commentary rose to 26.1% of November's weight "
     "(derived), its highest share of the year. The sources here carry no share-price data, so this briefing does not compare coverage with valuation.",
     "S11"),
  ]},
]

take = {
 "position": "We think TSMC is the dominant source of leading-edge AI accelerators and their CoWoS packaging, and that capacity, not demand, sets its pace into 2027: buyers should treat TSMC allocation as the scarce input and contract early, and judge the company on whether its 74.5% incremental margin survives overseas fab dilution and a capital budget of up to US$64 billion.",
 "basis": "High-performance computing at 68% of third-quarter revenue and up 81.5%; customer deposits to retain capacity of NT$359.48 billion; management's view that demand is higher than supply; overseas fab dilution guided to widen to 3% to 4% of gross margin. This is market intelligence, not investment advice.",
 "confidence": "high",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "TSMC's customers had paid NT$359.48 billion to retain capacity by the end of September, up from NT$189.86 billion at the end of 2025, and management says demand is higher than supply. Expect accelerator allocations, CoWoS included, to be fixed well ahead; tie accelerator vendors' delivery promises to TSMC capacity, and treat Arizona output from the second fab, due in the third quarter of 2027, as incremental supply.", "cites": ["S5", "S7"]},
  {"persona": "institutional_investors", "implication": "Each extra NT dollar of third-quarter revenue carried 74.5 cents of operating profit, capital spending held at 33.1% of revenue, and grants plus customer deposits funded 26.1% of it. The risks are concentration, with the ten largest customers at 78% of 2025 revenue, and overseas fab dilution widening to 3% to 4% of gross margin.", "cites": ["S1", "S5", "S10", "S7"]},
  {"persona": "competing_vendors", "implication": "Intel Foundry grew 58% to $6.7 billion but lost $1,853 million in the quarter, and GlobalFoundries has chosen to join TSMC's CoWoS chain through a $2 billion five-year interposer deal rather than fight it. The openings are packaging alternatives and US-located capacity, where Wei himself concedes competitors offer a very competitive solution.", "cites": ["S14", "S13", "S7"]},
 ]}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental operating margin, third quarter of 2026 against the third quarter of 2025", "value": "74.5%", "kind": "derived", "formula": "(876,445 - 500,685) / (1,494,243 - 989,918), NT$ million", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental gross margin, third quarter of 2026 against the third quarter of 2025", "value": "80.1%", "kind": "derived", "formula": "(992,379 - 588,543) / (1,494,243 - 989,918)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental operating margin, first nine months of 2026 against the same period of 2025", "value": "82.0%", "kind": "derived", "formula": "((658,966 + 766,603 + 876,445) - (407,081 + 463,423 + 500,685)) / ((1,134,103 + 1,270,381 + 1,494,243) - (839,254 + 933,792 + 989,918))", "cites": ["S1", "S2", "S3"]},
  {"key": "capex_to_sales", "label": "Acquisitions of property, plant and equipment to revenue, first nine months of 2026 (33.1% a year earlier)", "value": "33.1%", "kind": "derived", "formula": "1,289,970,777 / 3,898,726,974, NT$ thousand; 915,504,525 / 2,762,963,851 in 2025", "cites": ["S5"]},
  {"key": "capex_to_sales", "label": "Capital expenditure to revenue, full year 2025", "value": "33.4%", "kind": "derived", "formula": "1,272,411 / (839,254 + 933,792 + 989,918 + 1,046,090), NT$ million", "cites": ["S10", "S1", "S2", "S3", "S4"]},
  {"key": "capex_to_sales", "label": "Capital spending net of government grants to revenue, first nine months of 2026", "value": "28.8%", "kind": "derived", "formula": "(1,289,970,777 - 167,586,589) / 3,898,726,974", "cites": ["S5"]},
  {"key": "incremental_roic", "label": "Incremental after-tax return: annualised nine-month rise in operating income, taxed at the third-quarter effective rate, over the twelve-month rise in property, plant and equipment", "value": "~101%", "kind": "estimate", "formula": "(930,825 x 4/3 x (1 - 0.162)) / 1,027,148, NT$ million; rough, ignores working capital and the lag between spending and output", "cites": ["S1", "S2", "S3", "S5", "S6"]},
  {"key": "customer_funding", "label": "Temporary receipts from customers (payments to retain capacity), 30 September 2026", "value": "NT$359.48 billion", "kind": "derived", "formula": "359,480,679 thousand; NT$189.86 billion at the end of 2025", "cites": ["S5"]},
  {"key": "customer_funding", "label": "Rise in customer capacity deposits plus government grants received, as a share of nine-month capital spending", "value": "26.1%", "kind": "derived", "formula": "(169,622,468 + 167,586,589) / 1,289,970,777", "cites": ["S5"]},
  {"key": "other", "label": "Revenue per 12-inch equivalent wafer shipped, third quarter of 2026 (NT$242,330 a year earlier)", "value": "NT$333,835", "kind": "derived", "formula": "1,494,243 million / 4,476 thousand wafers", "cites": ["S1", "S6"]},
  {"key": "other", "label": "Return on equity, third quarter of 2026", "value": "45.5%", "kind": "reported", "formula": "", "cites": ["S7"]},
 ],
 "absorption": [
  {"scenario": "Third-quarter 2026 revenue -10%, operating income falls at the 74.5% incremental margin", "sales": "NT$1,344,818.7 million", "net_income": "NT$765,112.7 million", "margin": "56.9% (est.)", "kind": "estimate"},
  {"scenario": "Third-quarter 2026 revenue -20%, operating income falls at the same margin", "sales": "NT$1,195,394.4 million", "net_income": "NT$653,780.3 million", "margin": "54.7% (est.)", "kind": "estimate"},
  {"scenario": "Fourth-quarter 2026 guidance midpoints: revenue and operating margin", "sales": "US$53.3 billion", "net_income": "US$30.65 billion", "margin": "57.5% (est.)", "kind": "estimate"},
 ],
 "verdict": "On TSMC's own numbers the AI build-out pays at the margin: a 74.5% incremental operating margin in the third quarter, capital intensity steady at 33.1% of revenue, and an estimated after-tax incremental return of about 101% on the year's rise in fixed assets. Customers' capacity deposits and government grants covered 26.1% of nine-month capital spending. The risk is the fixed-cost structure working in reverse: a 10% fall in third-quarter revenue at the same incremental margin would cut the operating margin to about 56.9% (estimate). No cost of capital appears in the sources, so this briefing makes no value-creation claim beyond the reported returns.",
 "cites": ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S10"],
}

change_view = [
 {"title": "AI demand pauses", "text": "TSMC's costs are largely fixed. If third-quarter revenue fell 10% and operating income fell at the 74.5% incremental margin, it would drop from NT$876,445 million to about NT$765,112.7 million (estimate), a 56.9% margin; a 20% fall would leave about NT$653,780.3 million, a 54.7% margin. Watch customer deposits: a fall from NT$359.48 billion would be the earliest sign that customers no longer need to hold capacity."},
 {"title": "Packaging stops being TSMC's alone", "text": "The case for allocation power rests on CoWoS. If a competitor's packaging, which Wei concedes is very competitive, qualifies at large reticle sizes, or if interposer and packaging capacity outside TSMC grows faster than TSMC's own, the queue would shorten and the incremental margin would fall back toward the blended 58.7%."},
 {"title": "Overseas cost outruns pricing", "text": "Management expects overseas fab dilution to widen from closer to 2% of gross margin in 2026 to 3% to 4% in the next few years, while tool supply is tight and capital spending from 2026 to 2028 is set to be significantly higher than in the previous three years. If capital intensity rises well above a third of revenue without matching price gains, Huang's test that revenue growth outpaces capital spending would fail."},
]

watch = [
 {"when": "Mid-January 2027, fourth-quarter 2026 results", "date": "2027-01-15", "estimated": True, "trigger": "Whether revenue lands in the US$52.3 billion to US$54.3 billion range TSMC guided, and the size of the 2027 capital budget against the 2026 budget of up to US$64 billion.", "cites": ["S1", "S7"]},
 {"when": "Mid-April 2027, first-quarter 2027 results", "date": "2027-04-16", "estimated": True, "trigger": "Whether customer capacity deposits keep rising from NT$359.48 billion, and how far N2 and overseas fab dilution pull gross margin below the third quarter's 66.4%.", "cites": ["S5", "S1"]},
 {"when": "Third quarter of 2027, Arizona second fab", "date": "2027-09-30", "estimated": True, "trigger": "Start of volume production at TSMC Arizona's second fab, the first US step beyond N4, and progress on the first US advanced packaging facility.", "cites": ["S7", "S12"]},
 {"when": "First half of 2028, US interposer supply", "date": "2028-06-30", "estimated": True, "trigger": "GlobalFoundries' volume ramp of CoWoS silicon interposers at Malta, New York under its $2 billion agreement, alongside A14 volume production and the 3-nanometer second fab in Kumamoto.", "cites": ["S13", "S7"]},
]

sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-01": r["event"] = "Fourth-quarter 2025 results"
    if x["month"] == "2026-04": r["event"] = "First-quarter results"
    if x["month"] == "2026-07": r["event"] = "Second-quarter results"
    if x["month"] == "2026-10": r["event"] = "Third-quarter results"
    sv_rows.append(r)

figures = [
 {"type": "financials", "title": "Net revenue and net income, by quarter",
  "caption": "NT$ million, as reported in each quarter's results release (consolidated, TIFRS). The latest quarter's figures had not yet been approved by the board when released.",
  "labels": {"series": {"sales": "Net revenue", "net_income": "Net income"}, "margin": "net margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"period": "Q4 2024", "sales": 868461, "net_income": 374680},
   {"period": "Q1 2025", "sales": 839254, "net_income": 361564},
   {"period": "Q2 2025", "sales": 933792, "net_income": 398273},
   {"period": "Q3 2025", "sales": 989918, "net_income": 452302},
   {"period": "Q4 2025", "sales": 1046090, "net_income": 505744},
   {"period": "Q1 2026", "sales": 1134103, "net_income": 572480},
   {"period": "Q2 2026", "sales": 1270381, "net_income": 706562},
   {"period": "Q3 2026", "sales": 1494243, "net_income": 763064},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the TSMC unit economics bridge",
  "caption": "Left: operating margin on the base, on the increment and blended, third quarters. Centre: nine-month capital spending against operating cash flow, government grants and the rise in customer deposits. Right: third-quarter operating income under three scenarios (estimates).",
  "method": "Revenue and operating income from the third-quarter 2026 release; capital spending, operating cash flow, grants and temporary receipts from the third-quarter consolidated financial statements (NT$ thousand, shown in billions). Absorption scenarios move operating income at the third-quarter incremental margin of 74.5%, or apply fourth-quarter guidance midpoints.",
  "labels": {"funding": "Operating cash flow, grants and customer deposits, first nine months of 2026", "series": {"sales": "Net revenue", "net_income": "Operating income"}, "margin": "operating margin"},
  "cites": ["S1", "S5", "S6"],
  "rows": [
   {"panel": "margin", "label": "Q3 2025, base", "value": "50.6%", "kind": "reported"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "74.5%", "kind": "derived"},
   {"panel": "margin", "label": "Q3 2026, blended", "value": "58.7%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Acquisitions of property, plant and equipment, nine months", "value": "NT$1,289.97 billion", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Net cash generated by operating activities, nine months", "value": "NT$2,402.12 billion", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Proceeds from government grants, nine months", "value": "NT$167.59 billion", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Rise in customer capacity deposits, nine months", "value": "NT$169.62 billion", "kind": "derived"},
   {"panel": "absorption", "label": "Q3 2026, actual", "sales": "NT$1,494,243 million", "net_income": "NT$876,445 million", "margin": "58.7%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where TSMC sits in an AI data center",
  "caption": "TSMC manufactures the accelerator and processor silicon and packages it with memory through CoWoS; everything else on the campus is supplied by others. Its mature-node chips reach the hall through many customers' products and are not drawn.",
  "cites": ["S5", "S6", "S7", "S13"],
  "rows": [
   {"area": "compute", "role": "plays", "label": "Leading-edge wafers for AI accelerators and processors", "note": "High-performance computing was 68% of third-quarter 2026 revenue."},
   {"area": "compute", "role": "plays", "label": "CoWoS advanced packaging", "note": "Processor dies and high-bandwidth memory on a silicon interposer; in production at 5x reticle size."},
   {"area": "storage", "role": "adjacent", "label": "High-bandwidth memory stacks", "note": "Made by memory suppliers and integrated in TSMC's packages."},
   {"area": "rack_row", "role": "adjacent", "label": "Servers and rack-scale systems", "note": "Built by accelerator designers and system makers."},
   {"area": "power_train", "role": "adjacent", "label": "Power and electrical plant", "note": "Supplied by others."},
   {"area": "cooling", "role": "adjacent", "label": "Cooling", "note": "Supplied by others."},
   {"area": "building_shell", "role": "adjacent", "label": "Data halls and shells", "note": "Not a TSMC business."},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what AI accelerator demand changes",
  "caption": "Latest reported quarter. In this briefing the passive layer is mature and specialty foundry, active/system is leading-edge foundry and advanced packaging, and compute is the accelerator designers that buy the wafers. Currencies differ.",
  "method": "Figures from each company's release: TSMC and UMC for the quarter ended 30 September 2026, GlobalFoundries and Intel for their third quarters of 2026, NVIDIA for its third fiscal quarter ended 25 October 2026.",
  "labels": {"layers": {"passive": "Mature and specialty foundry", "active_system": "Leading-edge foundry and packaging", "compute": "AI accelerator designers"}, "shift": "AI accelerator demand"},
  "cites": ["S1", "S5", "S6", "S14", "S15", "S16", "S17"],
  "rows": [
   {"layer": "passive", "item": "GlobalFoundries, quarter gross profit", "value": "$571 million", "unit": "USD", "kind": "reported", "cpo_effect": "Revenue up 12.5%; now also an interposer supplier into TSMC's CoWoS chain"},
   {"layer": "passive", "item": "UMC, quarter net income attributable to shareholders", "value": "NT$16.43 billion", "unit": "TWD", "kind": "reported", "cpo_effect": "Utilization at 92%; 22/28nm 35% of revenue"},
   {"layer": "active_system", "item": "TSMC, quarter operating income", "value": "NT$876.45 billion", "unit": "TWD", "kind": "reported", "cpo_effect": "High-performance computing up 81.5% and 68% of revenue; incremental operating margin 74.5%"},
   {"layer": "active_system", "item": "Intel Foundry, quarter operating loss", "value": "$(1,853) million", "unit": "USD", "kind": "reported", "cpo_effect": "Revenue up 58% to $6.7 billion"},
   {"layer": "compute", "item": "NVIDIA, quarter Data Center revenue", "value": "$107.6 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Group revenue $115.8 billion at a 74.8% GAAP gross margin"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year growth in reporting currency. Layers: passive here means mature and specialty foundry; active/system means leading-edge foundry and packaging. TSMC appears in both through its node and platform splits. Periods and currencies differ, so the comparison is directional.",
  "method": "Reported growth from each release, or derived from reported revenue: TSMC platform and node rows from Note 20 of its third-quarter financial statements; GlobalFoundries from revenue of $1,899 million against $1,688 million.",
  "labels": {"layers": {"passive": "Mature and specialty foundry", "active_system": "Leading-edge foundry and packaging"}},
  "cites": ["S1", "S5", "S6", "S14", "S15", "S17"],
  "rows": [
   {"company": "TSMC", "segment": "Wafer revenue, 16-nanometer and above", "layer": "passive", "currency": "TWD", "growth": 17.1, "growth_basis": "reported", "revenue": "NT$259.77 billion", "note": "Third quarter of 2026; growth derived"},
   {"company": "UMC", "segment": "Company", "layer": "passive", "currency": "TWD", "growth": 25.6, "growth_basis": "reported", "revenue": "NT$74.24 billion", "note": "Third quarter of 2026; operating margin 25.1%"},
   {"company": "GlobalFoundries", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 12.5, "growth_basis": "reported", "revenue": "$1.899 billion", "note": "Third quarter of 2026; growth derived; gross margin 30.1%"},
   {"company": "TSMC", "segment": "High Performance Computing", "layer": "active_system", "currency": "TWD", "growth": 81.5, "growth_basis": "reported", "revenue": "NT$1,013.95 billion", "note": "Third quarter of 2026; growth derived; 68% of revenue"},
   {"company": "TSMC", "segment": "Wafer revenue, 7-nanometer and below", "layer": "active_system", "currency": "TWD", "growth": 50.2, "growth_basis": "reported", "revenue": "NT$960.00 billion", "note": "Third quarter of 2026; growth derived"},
   {"company": "TSMC", "segment": "Company, US dollars", "layer": "active_system", "currency": "USD", "growth": 41.2, "growth_basis": "reported", "revenue": "US$46.72 billion", "note": "Third quarter of 2026; operating margin 58.7%"},
   {"company": "Intel", "segment": "Intel Foundry", "layer": "active_system", "currency": "USD", "growth": 58, "growth_basis": "reported", "revenue": "$6.7 billion", "note": "Third quarter of 2026; mostly intersegment revenue; operating loss"},
  ]},
 {"type": "agreements_timeline", "title": "Capacity, packaging and capital moves, 2026",
  "caption": "Each row starts in the month TSMC or its counterparty disclosed it. Values are as disclosed; investment approvals are ceilings.",
  "cites": ["S6", "S8", "S13"],
  "rows": [
   {"who": "Sony Semiconductor Solutions joint venture for next-generation image sensors", "date": "2026-08", "value": "Agreed to establish", "note": "Announced 2026/08/11", "start": None, "end": None, "kind": "joint_venture"},
   {"who": "ASML initiative on large-format photomasks for High NA EUV", "date": "2026-09", "value": "Initiative announced", "note": "Announced 2026/09/08", "start": None, "end": None, "kind": "partnership"},
   {"who": "GlobalFoundries silicon interposers for CoWoS, Malta, New York", "date": "2026-10", "value": "$2 billion over five years", "note": "Volume ramp expected in the first half of 2028", "start": None, "end": None, "kind": "supply"},
   {"who": "Board capital appropriations", "date": "2026-11", "value": "Approximately US$40,926.70 million", "note": "Advanced technology and packaging capacity, fab construction, 2027 research and development", "start": None, "end": None, "kind": "capital"},
   {"who": "Anthropic, PBC common shares at the initial public offering price", "date": "2026-11", "value": "Not to exceed US$500 million", "note": "Board approval", "start": None, "end": None, "kind": "investment"},
   {"who": "OpenAI Group PBC preferred stock", "date": "2026-11", "value": "Not to exceed US$500 million", "note": "Board approval", "start": None, "end": None, "kind": "investment"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S11"],
  "rows": sv_rows},
]

SEC = "https://www.sec.gov/Archives/edgar/data/1046179/"
sources = [
 {"id": "S1", "title": "TSMC third quarter 2026 results release (Form 6-K exhibit 99.1)", "url": SEC + "000104617926000726/a3q26e_withguidancexfinal.htm", "date": "2026-10-15", "tier": "VRF", "used_for": "Third-quarter 2026 results, node mix, margins and fourth-quarter guidance"},
 {"id": "S2", "title": "TSMC second quarter 2026 results release (Form 6-K exhibit 99.1)", "url": SEC + "000104617926000451/a2q26e_withguidancexfinal.htm", "date": "2026-07-16", "tier": "VRF", "used_for": "Second-quarter 2026 and 2025 results and third-quarter guidance"},
 {"id": "S3", "title": "TSMC first quarter 2026 results release (Form 6-K exhibit 99.1)", "url": SEC + "000104617926000199/a1q26e_withguidancexfinal.htm", "date": "2026-04-16", "tier": "VRF", "used_for": "First-quarter 2026 and 2025 results"},
 {"id": "S4", "title": "TSMC fourth quarter 2025 results release (Form 6-K exhibit 99.1)", "url": SEC + "000104617926000008/a4q25e_withguidancexfinal.htm", "date": "2026-01-15", "tier": "VRF", "used_for": "Fourth-quarter 2025 and 2024 results"},
 {"id": "S5", "title": "TSMC consolidated financial statements for the third quarter of 2026 (Form 6-K)", "url": SEC + "000104617926000801/a2026q3consolidatedreport-.htm", "date": "2026-11-13", "tier": "VRF", "used_for": "Cash flows, property, plant and equipment, government grants, revenue by platform and resolution, customer temporary receipts, subsidiaries"},
 {"id": "S6", "title": "TSMC 3Q26 Management Report", "url": "https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf", "date": "2026-10-15", "tier": "VRF", "used_for": "Platform and geography mix, wafer shipments, margin drivers, tax rate, cash flow, free cash flow and capital expenditure in US dollars"},
 {"id": "S7", "title": "TSMC third quarter 2026 earnings conference call transcript (LSEG StreetEvents, posted by TSMC)", "url": "https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf", "date": "2026-10-15", "tier": "VRF", "used_for": "Capital budget, overseas margin dilution, full-year growth, fab build-out, AI demand and CoWoS comments"},
 {"id": "S8", "title": "TSMC Board of Directors meeting resolutions (Form 6-K)", "url": SEC + "000104617926000797/tsm-boardx202611xx.htm", "date": "2026-11-10", "tier": "VRF", "used_for": "Capital appropriations, dividend and investments in Anthropic and OpenAI"},
 {"id": "S9", "title": "TSMC October 2026 revenue report (Form 6-K)", "url": SEC + "000104617926000796/tsm-revenue20261110.htm", "date": "2026-11-10", "tier": "VRF", "used_for": "October and year-to-date revenue"},
 {"id": "S10", "title": "TSMC annual report for 2025 (Form 20-F)", "url": SEC + "000162828026025362/tsm-20251231.htm", "date": "2026-04-16", "tier": "VRF", "used_for": "Fixed-cost structure, customer concentration, CHIPS Act and European aid, facilities, capacity and capital expenditure"},
 {"id": "S11", "title": "Faraday evidence pack for TSMC, weighted signal computation", "url": "faraday:evidence-pack/7652958e-4854-4664-999e-2aaab9a6d563", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S12", "title": "Converge Digest: TSMC posts $46.72B Q3 revenue, reaffirms CapEx budget", "url": "https://convergedigest.com/tsmc-q3-2026-capex-taiwan-arizona-japan/", "date": "2026-10-18", "tier": "SRC", "used_for": "Capital budget allocation, Arizona investment and fab programme, Japan programme"},
 {"id": "S13", "title": "Converge Digest: GlobalFoundries signs $2B TSMC deal for CoWoS interposer manufacturing", "url": "https://convergedigest.com/globalfoundries-tsmc-2b-cowos-silicon-interposers/", "date": "2026-10-08", "tier": "SRC", "used_for": "GlobalFoundries interposer agreement and CoWoS description"},
 {"id": "S14", "title": "Intel third-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/50863/000005086326000188/q326earningsrelease.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Intel Foundry revenue, growth and operating loss"},
 {"id": "S15", "title": "GlobalFoundries third-quarter 2026 results release (Form 6-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1709048/000170904826000259/globalfoundries3q2026earni.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Revenue, gross profit and gross margin"},
 {"id": "S16", "title": "NVIDIA third-quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm", "date": "2026-11-17", "tier": "VRF", "used_for": "Revenue, Data Center revenue and gross margin"},
 {"id": "S17", "title": "UMC third-quarter 2026 results announcement (Form 6-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1033767/000119312526434992/umc-ex99.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Revenue, growth, margins and utilization"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]
def nums(expr, src):
    return [(t, src) for t in sorted(set(re.findall(r"\d+(?:\.\d+)?", expr))) if t != "0"]

q3 = I("S1", "876,445", "500,685", "1,494,243", "989,918")
inc_q3 = "(876445 - 500685) / (1494243 - 989918)"
o26 = "(658966 + 766603 + 876445)"; o25 = "(407081 + 463423 + 500685)"
s26 = "(1134103 + 1270381 + 1494243)"; s25 = "(839254 + 933792 + 989918)"
nine = I("S1", "876,445", "500,685", "1,494,243", "989,918") + I("S2", "766,603", "463,423", "1,270,381", "933,792") + I("S3", "658,966", "407,081", "1,134,103", "839,254")
fy25 = I("S4", "1,046,090") + I("S1", "989,918") + I("S2", "933,792") + I("S3", "839,254")
o_sum = "16.2 + 5.4 + 8.8 + 26.3 + 35.5 + 24.3 + 49 + 24.45 + 30.7 + 42.9 + 22.1"
m_sum = "2.7 + 0.6 + 1.8 + 3.5 + 5.05 + 2.65 + 2.65 + 3.25 + 4 + 6.2 + 11.1"
w_sum = "21.7 + 9 + 12.2 + 33.8 + 46.55 + 29.95 + 55.65 + 30.5 + 40.95 + 57.3 + 42.6"
mature26 = "(69309975 + 774630 + 67944075 + 25974402 + 46532974 + 17507458 + 31724948)"
mature25 = "(57307151 + 1293465 + 59227140 + 26220755 + 32568409 + 17799941 + 27508806)"
adv26 = "(103129543 + 396618245 + 337110388 + 123141757)"
adv25 = "(198608328 + 323170791 + 117257604)"
roic = f"(({o26} - {o25}) * 4 / 3 * (1 - 0.162)) / ((4526488375 - 3499340761) / 1000)"

derived = [
 # incremental margins
 D("74.5%", inc_q3, *q3),
 D("NT$375,760 million", "876445 - 500685", *I("S1", "876,445", "500,685")),
 D("NT$504,325 million", "1494243 - 989918", *I("S1", "1,494,243", "989,918")),
 D("80.1%", "(992379 - 588543) / (1494243 - 989918)", *I("S1", "992,379", "588,543", "1,494,243", "989,918")),
 D("NT$930,825 million", f"{o26} - {o25}", *nine),
 D("NT$1,135,763 million", f"{s26} - {s25}", *nine),
 D("82.0%", f"({o26} - {o25}) / ({s26} - {s25})", *nine),
 D("50.6%", "500685 / 989918", *I("S1", "500,685", "989,918")),
 D("NT$876.45 billion", "876445 / 1000", *I("S1", "876,445")),
 D("NT$476.56 billion", "476.56", ("476.56", "S6")),
 D("$6.7 billion", "6697 / 1000", ("6,697", "S14")),
 D("48.5%", "407081 / 839254", *I("S3", "407,081", "839,254")),
 # demand
 D("NT$359.48 billion", "359480679 / 1000000", *I("S5", "359,480,679")),
 D("NT$189.86 billion", "189858211 / 1000000", *I("S5", "189,858,211")),
 D("NT$223.30 billion", "223299056 / 1000000", *I("S5", "223,299,056")),
 D("NT$127.53 billion", "127534664 / 1000000", *I("S5", "127,534,664")),
 D("89.3%", "(359480679 - 189858211) / 189858211", *I("S5", "359,480,679", "189,858,211")),
 D("NT$1,013.95 billion", "1013950280 / 1000000", *I("S5", "1,013,950,280")),
 D("NT$558.59 billion", "558592346 / 1000000", *I("S5", "558,592,346")),
 D("81.5%", "1013950280 / 558592346 - 1", *I("S5", "1,013,950,280", "558,592,346")),
 D("90.3%", "(1013950280 - 558592346) / (1494243284 - 989918318)", *I("S5", "1,013,950,280", "558,592,346", "1,494,243,284", "989,918,318")),
 D("5.3%", "312387506 / 296745654 - 1", *I("S5", "312,387,506", "296,745,654")),
 # nine months
 D("NT$3,898.73 billion", "3898726974 / 1000000", *I("S5", "3,898,726,974")),
 D("NT$2,762.96 billion", "2762963851 / 1000000", *I("S5", "2,762,963,851")),
 D("NT$2,402.12 billion", "2402116725 / 1000000", *I("S5", "2,402,116,725")),
 D("NT$1,549.47 billion", "1549466838 / 1000000", *I("S5", "1,549,466,838")),
 D("NT$1,289.97 billion", "1289970777 / 1000000", *I("S5", "1,289,970,777")),
 D("NT$915.50 billion", "915504525 / 1000000", *I("S5", "915,504,525")),
 # capital
 D("33.1%", "1289970777 / 3898726974", *I("S5", "1,289,970,777", "3,898,726,974")),
 D("33.1%", "915504525 / 2762963851", *I("S5", "915,504,525", "2,762,963,851")),
 D("33.4%", "1272411 / (839254 + 933792 + 989918 + 1046090)", *(I("S10", "1,272,411 million") + fy25)),
 D("14.8%", "577300259 / 3898726974", *I("S5", "577,300,259", "3,898,726,974")),
 D("NT$167.59 billion", "167586589 / 1000000", *I("S5", "167,586,589")),
 D("13.0%", "167586589 / 1289970777", *I("S5", "167,586,589", "1,289,970,777")),
 D("28.8%", "(1289970777 - 167586589) / 3898726974", *I("S5", "1,289,970,777", "167,586,589", "3,898,726,974")),
 D("NT$169.62 billion", "(359480679 - 189858211) / 1000000", *I("S5", "359,480,679", "189,858,211")),
 D("13.1%", "(359480679 - 189858211) / 1289970777", *I("S5", "359,480,679", "189,858,211", "1,289,970,777")),
 D("26.1%", "(359480679 - 189858211 + 167586589) / 1289970777", *I("S5", "359,480,679", "189,858,211", "167,586,589", "1,289,970,777")),
 D("NT$1,027.15 billion", "(4526488375 - 3499340761) / 1000000", *I("S5", "4,526,488,375", "3,499,340,761")),
 D("~101%", roic, *(nine + I("S6", "16.2%") + I("S5", "4,526,488,375", "3,499,340,761"))),
 D("NT$1,027,148", "(4526488375 - 3499340761) / 1000", *I("S5", "4,526,488,375", "3,499,340,761")),
 # per wafer
 D("NT$333,835", "1494243000000 / 4476000", ("1,494,243", "S1"), ("4,476", "S6")),
 D("NT$242,330", "989918000000 / 4085000", ("989,918", "S1"), ("4,085", "S6")),
 D("37.8%", "(1494243 / 4476) / (989918 / 4085) - 1", ("1,494,243", "S1"), ("989,918", "S1"), ("4,476", "S6"), ("4,085", "S6")),
 # capital budget (the transcript prints USD60 billion, which the number reader cannot see)
 D("US$60 billion", "60", ("USD60 billion", "S7")),
 D("US$64 billion", "64", ("USD64 billion", "S7")),
 # peers and wallet
 D("2.5 times", "115.8 / 46.72", ("$115.8 billion", "S16"), ("$46.72 billion", "S1")),
 D("-27.7%", "1853 / 6697", *I("S14", "1,853", "6,697")),
 D("NT$259.77 billion", f"{mature26} / 1000000", *nums(mature26, "S5")),
 D("17.1%", f"{mature26} / {mature25} - 1", *(nums(mature26, "S5") + nums(mature25, "S5"))),
 D("NT$960.00 billion", f"{adv26} / 1000000", *nums(adv26, "S5")),
 D("50.2%", f"{adv26} / {adv25} - 1", *(nums(adv26, "S5") + nums(adv25, "S5"))),
 D("12.5%", "(1899 - 1688) / 1688", ("$ 1,899", "S15"), ("$ 1,688", "S15")),
 # signal
 D("2.64 times", "57.3 / 21.7", ("57.3", "S11"), ("21.7", "S11")),
 D("75.1%", f"({o_sum}) / ({w_sum})", *(nums(o_sum, "S11") + nums(w_sum, "S11"))),
 D("11.4%", f"({m_sum}) / ({w_sum})", *(nums(m_sum, "S11") + nums(w_sum, "S11"))),
 D("26.1%", "11.1 / 42.6", ("11.1", "S11"), ("42.6", "S11")),
 # absorption
 D("NT$1,344,818.7 million", "1494243 * 0.9", ("1,494,243", "S1")),
 D("NT$765,112.7 million", f"876445 - 1494243 * 0.1 * {inc_q3}", *q3),
 D("56.9% (est.)", f"(876445 - 1494243 * 0.1 * {inc_q3}) / (1494243 * 0.9)", *q3),
 D("NT$1,195,394.4 million", "1494243 * 0.8", ("1,494,243", "S1")),
 D("NT$653,780.3 million", f"876445 - 1494243 * 0.2 * {inc_q3}", *q3),
 D("54.7% (est.)", f"(876445 - 1494243 * 0.2 * {inc_q3}) / (1494243 * 0.8)", *q3),
 D("US$53.3 billion", "(52.3 + 54.3) / 2", *I("S1", "US$52.3 billion", "US$54.3 billion")),
 D("US$30.65 billion", "(52.3 + 54.3) / 2 * (56.5 + 58.5) / 2 / 100", *I("S1", "US$52.3 billion", "US$54.3 billion", "56.5%", "58.5%")),
 D("57.5% (est.)", "(56.5 + 58.5) / 2", *I("S1", "56.5%", "58.5%")),
]

spec = {
 "company_uid": "cmp_dbcb5386990857bf",
 "title": "TSMC: the AI accelerator's factory, and its packaging bottleneck",
 "subtitle": "High-performance computing is now 68% of revenue at record margins; the limits are CoWoS packaging, the cost of overseas fabs and a 2026 capital budget of up to US$64 billion.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack 7652958e-4854-4664-999e-2aaab9a6d563, SEC EDGAR primary documents and TSMC investor-relations PDFs fetched the same day.",
}

# Identity entries: release tables print bare NT$ millions, so every "$N million" written in the text is restated once
# against the first source that prints N bare.
NUM = re.compile(r"\$\s?(\(?)(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\)?\s?million")
def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d.,]?\d)(?![A-Za-z_])(?!\s?(?:[Mm]illion|[Bb]illion|[Tt]rillion|[Tt]housand|bn|mn|tn|[BMKTkx]\b|%))", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
have = {x["value"] for x in derived}
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
for m in NUM.finditer(texts):
    val = f"${m.group(2)}{m.group(3) or ''} million"
    if val in have: continue
    n = float(m.group(2).replace(",", "") + (m.group(3) or ""))
    for sid in [f"S{i}" for i in range(1, 18)]:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(2).replace(",", "") + (m.group(3) or ""), (m.group(2) + (m.group(3) or ""), sid)))
            have.add(val)
            break
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
