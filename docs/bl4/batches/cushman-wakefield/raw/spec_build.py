import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("Cushman & Wakefield earns from the data center build-out mainly as a broker and adviser. Leasing revenue, where it credits data centers among the drivers, rose 15% in the third quarter of 2026, "
  "and group Adjusted EBITDA rose 15%. It reports no data center revenue line and runs a smaller services business than CBRE or JLL, so its exposure is transactional and sensitive to the leasing cycle.")

punchline = ("Cushman & Wakefield sells data center expertise by the deal, not by the megawatt: leasing and capital markets carry the upside, while its larger services arm grows at 5%.")

tiles = [
 {"value": "15%", "label": "Leasing revenue growth in the third quarter of 2026, to $625.9 million; the company credits office and industrial leasing, including data centers", "cites": ["S1"]},
 {"value": "14.0%", "label": "Incremental Adjusted EBITDA margin on revenue net of client-reimbursed costs, third quarter of 2026 against a year earlier (derived)", "cites": ["S1"]},
 {"value": "0.72%", "label": "Capital expenditure as a share of revenue, first nine months of 2026 (derived); 'funding our operating activities is not capital intensive'", "cites": ["S1", "S5"]},
 {"value": "$584,000 per MW", "label": "Average value of powered land in primary U.S. markets in 2026 year-to-date, 51% higher year-over-year (Cushman & Wakefield research, not results)", "cites": ["S8"]},
]

sections = [
 {"heading": "Data center demand runs through leasing, not a separate line",
  "kicker": "The company names data centers in each of its three quarterly results releases for 2026, but only as one driver of leasing growth; it publishes no data center revenue figure.",
  "paragraphs": [
   P("Cushman & Wakefield describes itself as a leading global commercial real estate services firm for occupiers and investors, with approximately 53,000 employees in over 350 offices and nearly 60 countries, and revenue of $10.3 billion in 2025 across Services, Leasing, Capital markets, and Valuation and other. "
     "Its data center exposure shows up in leasing. In the third quarter of 2026 leasing revenue increased 15% to $625.9 million, principally driven by 19% growth in the Americas spread across all deal sizes, with continued strength in office and industrial leasing, including data centers. "
     "The same phrase, including data centers, appears in the first-quarter release, when leasing rose 19%, and the second, when it rose 27%.", "S1", "S2", "S3"),
   P("Chief executive Michelle MacKay put the ambition plainly in August: \"We advise and operate across the entire built world, from data centers and infrastructure to energy and housing.\" "
     "The financial statements do not yet show that breadth as a number. Leasing was 22.3% of third-quarter revenue and leasing plus capital markets 30.9% (derived); neither line is split by property type, and the quarterly report attributes the strength to office and industrial leasing, including data centers, without sizing the data center share.", "S1", "S2", "S5"),
   P("Data center deal flow is visible in trade reports. Cushman & Wakefield arranged the sale of a 98,555-sq-ft data center in Scottsdale, Arizona for $30.5 million, a fully leased asset with 11MW of power capacity, to ViaWest and Mancal Properties. "
     "In Vietnam it will jointly undertake, with connectivity specialist APTelecom, a feasibility study for Stavian Digital Park in Ho Chi Minh City, a proposed campus that could become a 300MW AI and cloud campus by 2030 if the study backs it. "
     "In Asia Pacific it appointed Leon Ikeda as Head of Advisory for its Asia Pacific Data Centre Group.", "S14", "S15", "S16", "S17"),
   P("Those are single mandates, reported by secondary publishers, and none of them is material to a company with $2,807.8 million of quarterly revenue. "
     "The honest reading is that data centers are one of several asset classes lifting a brokerage business that was already recovering: capital markets revenue rose 18% in the third quarter on 24% growth in the Americas, which experienced growth in all major asset classes.", "S1", "S14", "S16"),
  ]},
 {"heading": "The numbers",
  "kicker": "Revenue is growing about 10% a year and Adjusted EBITDA about 15%, but reported net income has been held back by one-off charges.",
  "paragraphs": [
   P("Third-quarter 2026 revenue rose 8% to $2,807.8 million. Services revenue rose 5% to $1,821.7 million, leasing 15% to $625.9 million and capital markets 18% to $241.3 million, while valuation and other was flat at $118.9 million. "
     "Adjusted EBITDA rose 15% to $183.7 million and adjusted earnings per share 28% to $0.37, which management called the seventh consecutive quarter of double-digit adjusted earnings per share growth. Net income was $52.1 million, up 1%.", "S1"),
   P("Over the first nine months revenue rose 10% to $8,106.2 million, with leasing up 20%, and Adjusted EBITDA rose 15% to $478.6 million. Net income fell 17% to $92.2 million, principally because of a non-cash settlement loss of $17.2 million on a pension buy-out in the U.K., an $11.8 million servicing liability on the receivables securitization and higher tax. "
     "The fourth quarter of 2025 carried a bigger item: a one-time impairment loss of $177.0 million on the Greystone JV, which turned that quarter into a net loss of $22.4 million even as Adjusted EBITDA rose 7% to $238.7 million.", "S1", "S4"),
   P("The Americas earn almost all of the profit. Americas revenue rose 7% to $2,053.9 million in the third quarter and its Adjusted EBITDA 18% to $146.1 million, 79.5% of the group total (derived). "
     "EMEA revenue rose 4% to $269.5 million but its Adjusted EBITDA fell 15% to $17.0 million; APAC revenue rose 15% to $484.4 million and its Adjusted EBITDA rose 34% to $20.6 million. Approximately 31% of revenue was transacted in currencies other than the U.S. dollar.", "S1", "S5"),
   P("Guidance has moved up once. In August the company raised 2026 Adjusted EPS guidance to 18%-23% growth from 15%-20%, and it maintained that range in November. On 2025 Adjusted EPS of $1.22 that implies $1.44 to $1.50 for 2026 (derived), and, after $0.87 in the first nine months, $0.57 to $0.63 in the fourth quarter (derived), against $0.54 a year earlier.", "S1", "S2", "S4"),
  ]},
 {"heading": "Unit economics: an asset-light broker with a pass-through services arm",
  "kicker": "Measured on the revenue it keeps, the business turns about 14 cents of each added dollar into Adjusted EBITDA and needs almost no capital; working capital, not capex, absorbs the cash.",
  "paragraphs": [
   P("Gross contract costs, reimbursed client costs including client-dedicated labor, subcontractor costs and third-party consumables, were $1,119.0 million in the third quarter, 39.9% of revenue (derived), and they primarily relate to Services. "
     "Revenue net of those costs was $1,688.8 million against $1,517.2 million a year earlier (derived). Adjusted EBITDA rose $24.1 million on $171.6 million of added net revenue, an incremental margin of 14.0% (derived), against 11.9% on gross revenue. Over nine months the net figure was 12.3% (derived).", "S1"),
   P("The increment is concentrated where the brokers sit. Americas Adjusted EBITDA rose $21.9 million on $130.8 million of added revenue, an incremental margin of 16.7% on gross revenue (derived), and that region's leasing grew 19% and capital markets 24%. "
     "The quarterly report says a substantial portion of costs are variable compensation expenses, specifically commissions and bonuses paid to professionals in Leasing and Capital markets, which is why the margin can hold when transaction volumes fall, but also why it rises less steeply than at a fixed-cost operator.", "S1", "S5"),
   P("Capital intensity is low. Total capital expenditures were $58.5 million in the first nine months of 2026, 0.72% of revenue (derived), and the increase was primarily related to the relocation of the company's office in New York. "
     "The cash pull is working capital: the company used net working capital for operations of $336.0 million, an increase of $173.0 million, and operating cash flow fell to $24.4 million from $83.1 million. Trailing twelve-month free cash flow was $200.2 million.", "S1", "S5"),
   P("There is no acquisition price to measure a return against, so the return estimate here uses the money the business actually put in this year. Nine-month operating income rose $47.1 million (derived); taxed at the 26% adjusted rate management uses and divided by nine-month capex plus working capital used, that is a return of about 8.8% (estimate). "
     "On Adjusted EBITDA before tax the same arithmetic gives about 15.5% (estimate). Neither figure is a full return on invested capital, and the sources give no cost of capital, so this briefing makes no value-creation claim.", "S1", "S5"),
  ]},
 {"heading": "Capacity and the value chain: where Cushman & Wakefield plays",
  "kicker": "It advises on, leases, sells and values data center land and buildings, and publishes the research that prices them; it builds and runs nothing inside the hall.",
  "paragraphs": [
   P("Cushman & Wakefield sits at the real estate layer of a data center: site selection, leasing, capital markets, valuation and, in Vietnam, campus feasibility work. "
     "It supplies no power, cooling, network or computing equipment, and the sources give no data center facilities management revenue, although the company's Services line, led by facilities management and project management, is its largest. The feasibility study shows the division of labor: connectivity in that project sits with APTelecom.", "S1", "S16"),
   P("Its research arm sets reference prices for the wallet it brokers. Its 2026 Data Center Development Cost Guide reports that powered land in primary U.S. markets achieved average values of $584,000 per MW in 2026 year-to-date, 35% above the five-year average and 51% higher year-over-year, "
     "and that the global data center development pipeline represents approximately $2.3 trillion in investment capital, with $492 billion under construction; the release headline cites a 21% rise in per-MW construction costs. "
     "The U.S. guide puts the weighted average land cost at $244,000 per acre, with parcels of 50 acres or larger up 23% and average transaction sizes grown to 224 acres. These are market statistics from its research, not its results.", "S8", "S11"),
   P("Outside the U.S. the research points to where future mandates sit. The Asia Pacific Data Centre Investment Landscape projects asset values above $950 billion by 2030, requiring $280 billion in new construction capex, with more than 77% of future investment in Japan, Malaysia, Australia, India and Indonesia and pre-leasing volumes up 115% year-on-year. "
     "Its EMEA update counts a committed pipeline of 18.3 GW, 3.8 GW under construction and 14.5 GW planned, up more than 34% since the first half of 2025, and its Asia Pacific update a regional pipeline of 26,455 MW.", "S9", "S12", "S13"),
   P("The firm cannot size its own share of that wallet from the sources. A broker's fee on a land sale or lease is a small fraction of the asset value, and the company discloses neither data center deal counts nor fees, so the profit pool figure leaves the data center revenue cell empty rather than guess.", "S1", "S8"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("On leasing, Cushman & Wakefield is growing faster than CBRE and Colliers but slower than the two peers that tie their leasing growth most directly to data centers. JLL's Leasing Advisory revenue rose 27% to $941.8 million, led by U.S. growth in industrial, office and data centers, and Newmark's leasing was up 26.5%, led by higher demand from investor and occupier clients across artificial intelligence, data centers, and other technology sectors. "
     "CBRE's global leasing revenue increased 6% and Colliers' leasing was up 6%; Cushman & Wakefield's rose 15%.", "S1", "S19", "S20", "S21", "S22"),
   P("On services the gap runs the other way. CBRE's Building Operations & Experience revenue rose 17.4% to $6,856 million, with critical infrastructure services up 80%, driven by data center services solutions, and Colliers' Engineering revenue rose 33% to $497.6 million. "
     "JLL's Real Estate Management Services grew 9% and ABM, a facility, engineering and infrastructure provider, 4.2% to $2.3 billion. Cushman & Wakefield's Services revenue grew 5% to $1,821.7 million. It has no disclosed equivalent of CBRE's critical infrastructure line, so on these figures it is not yet capturing data center operations at the rate CBRE is.", "S1", "S19", "S20", "S22", "S23"),
   P("At group level the five are close on revenue growth: Cushman & Wakefield 8%, CBRE 12.7%, JLL 12%, Newmark 12.7% and Colliers 12% in the third quarter. Cushman & Wakefield's quarterly revenue of $2,807.8 million is well under CBRE's $11,517 million and JLL's $7,281.2 million and above Colliers' $1,637.6 million and Newmark's $973.2 million. None of the sources states a market share.", "S1", "S19", "S20", "S21", "S22"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Most of what is written about Cushman & Wakefield is its own research; coverage of its operating news peaked in November.",
  "paragraphs": [
   P("The evidence pack holds 376 distinct headlines from January to November 2026: 223 at the top weight (the company's own pages and filings, and newswires), 133 from named trade or business publishers and 20 from aggregators, social posts or stock-commentary sites. "
     "Weighted by source tier, other items, which are mostly the company's own MarketBeat reports, cost guides and market updates, took 59.5% of the weight, operating news 36.4% and market commentary 4.2% (derived). Weighted volume peaked at 109.15 in July, when the second-quarter MarketBeat reports were published; other items were 82.5% of that month (derived).", "S24"),
   P("Operating news grew through the year, to a weighted 23.85 in November from 1.6 in January, as trade publishers covered data center transactions, debt actions and hires. "
     "The research flow is also a market voice: the Global Data Center Market Comparison evaluated 107 markets across 24 variables and ranked Dallas, Texas the No. 1 primary data center market in the world, and other publishers quote its figures, such as the estimate that every 100 MW of new data center development creates approximately 1,300 local jobs generating $110 million in annual wages.", "S10", "S18", "S24"),
   P("The clearest change in how lenders and rating agencies treat the company is on the balance sheet. The company redeemed the remaining $150 million of its 6.75% Senior Secured Notes due May 2028, bringing total debt repayments since 2024 to more than $800 million and leaving no maturities until 2030, and it said that steps including swaps covering approximately 80% of its debt earned credit rating upgrades from both S&P and Moody's. "
     "Net debt was $2.1 billion at the end of September, about 2.9 times trailing Adjusted EBITDA (derived). The sources carry no share-price data, so this briefing draws no valuation conclusion.", "S1", "S4", "S6"),
  ]},
]

take = {
 "position": "We think Cushman & Wakefield is a leveraged way to own the data center leasing cycle rather than the build-out itself: its leasing growth of 15% and an incremental margin of about 14% on net revenue show the upside, but it has no disclosed data center services line to make that exposure recurring. Judge it on whether leasing growth holds into 2027 and whether services start to report data center work.",
 "basis": "Third-quarter 2026 leasing revenue of $625.9 million, up 15%, with data centers named as a driver; incremental Adjusted EBITDA margin of 14.0% on net revenue (derived); nine-month capex of 0.72% of revenue (derived); Services growth of 5% against 17.4% at CBRE's Building Operations & Experience segment; 2026 Adjusted EPS guidance of 18%-23% growth. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Treat Cushman & Wakefield as a site-selection, leasing and capital markets adviser, not an operator: it arranged an 11MW data center sale in Scottsdale and is running campus feasibility work in Vietnam, but the sources show no data center facilities management line comparable to CBRE's critical infrastructure services. Its cost guides are useful negotiating references, with powered land at $584,000 per MW in primary U.S. markets.", "cites": ["S8", "S14", "S16", "S19"]},
  {"persona": "institutional_investors", "implication": "The earnings lever is transactional. Leasing and capital markets were 30.9% of third-quarter revenue (derived) and the Americas carried 79.5% of Adjusted EBITDA (derived). A 20% fall in leasing at the Americas incremental margin would take quarterly Adjusted EBITDA to about $162.7 million (estimate); the fourth-quarter guide implies adjusted EPS of $0.57 to $0.63 (derived).", "cites": ["S1", "S4"]},
  {"persona": "competing_vendors", "implication": "On data center leasing Cushman & Wakefield is behind JLL, whose Leasing Advisory grew 27%, and Newmark, at 26.5%, and its Services arm grew 5% while CBRE's building operations grew 17.4%. Specialist data center brokers and facility operators face a competitor with global research reach but, on disclosed figures, no dedicated data center operations business.", "cites": ["S1", "S19", "S20", "S21"]},
 ],
}

# ---- unit economics ----
inc_g = "((183.7 - 159.6) / (2807.8 - 2605.9))"
inc_am = "((146.1 - 124.2) / (2053.9 - 1923.1))"
unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental Adjusted EBITDA margin on revenue net of gross contract costs, third quarter 2026 against third quarter 2025", "value": "14.0%", "kind": "derived", "formula": "(183.7 - 159.6) / ((2,807.8 - 1,119.0) - (2,605.9 - 1,088.7))", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental Adjusted EBITDA margin on gross revenue, same periods", "value": "11.9%", "kind": "derived", "formula": "(183.7 - 159.6) / (2,807.8 - 2,605.9)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Americas incremental Adjusted EBITDA margin on gross revenue, same periods", "value": "16.7%", "kind": "derived", "formula": "(146.1 - 124.2) / (2,053.9 - 1,923.1)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental Adjusted EBITDA margin on net revenue, first nine months of 2026 against 2025", "value": "12.3%", "kind": "derived", "formula": "(478.6 - 417.5) / ((8,106.2 - 3,335.4) - (7,374.4 - 3,099.8))", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Capital expenditure (payment for property and equipment) to revenue, first nine months of 2026", "value": "0.72%", "kind": "derived", "formula": "58.5 / 8,106.2", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Increase in nine-month operating income after tax at the 26% adjusted rate, over nine-month capex plus net working capital used; not a return on invested capital", "value": "~8.8%", "kind": "estimate", "formula": "(322.7 - 275.6) * (1 - 0.26) / (58.5 + 336.0)", "cites": ["S1", "S5"]},
  {"key": "incremental_roic", "label": "Increase in nine-month Adjusted EBITDA over the same capital, pre-tax", "value": "~15.5%", "kind": "estimate", "formula": "(478.6 - 417.5) / (58.5 + 336.0)", "cites": ["S1", "S5"]},
  {"key": "customer_funding", "label": "Gross contract costs reimbursed by clients as a share of revenue, third quarter 2026", "value": "39.9%", "kind": "derived", "formula": "1,119.0 / 2,807.8", "cites": ["S1"]},
  {"key": "customer_funding", "label": "The same, first nine months of 2026", "value": "41.1%", "kind": "derived", "formula": "3,335.4 / 8,106.2", "cites": ["S1"]},
  {"key": "other", "label": "Leasing plus capital markets as a share of revenue, third quarter 2026", "value": "30.9%", "kind": "derived", "formula": "(625.9 + 241.3) / 2,807.8", "cites": ["S1"]},
 ],
 "absorption": [
  {"scenario": "Revenue falls 10% from the third quarter of 2026 and Adjusted EBITDA falls at the 11.9% incremental margin on gross revenue", "sales": "$2,527.0 million", "net_income": "$150.2 million", "margin": "5.9% (est.)", "kind": "estimate"},
  {"scenario": "Leasing revenue falls 20%, with Adjusted EBITDA lost at the 16.7% Americas incremental margin", "sales": "$2,682.6 million", "net_income": "$162.7 million", "margin": "6.1% (est.)", "kind": "estimate"},
  {"scenario": "Leasing and capital markets revenue both fall 25%, at the 16.7% Americas incremental margin", "sales": "$2,591.0 million", "net_income": "$147.4 million", "margin": "5.7% (est.)", "kind": "estimate"},
 ],
 "verdict": "On its own segment figures Cushman & Wakefield's growth is profitable at the margin and nearly capital-free: Adjusted EBITDA rose 14.0 cents for each added dollar of revenue net of client-reimbursed costs in the third quarter (derived), and capex was 0.72% of nine-month revenue (derived). The weak points are cash conversion, with working capital absorbing $336.0 million in nine months, and dependence on transactions: if leasing and capital markets revenue fell 25%, quarterly Adjusted EBITDA would drop to about $147.4 million, a 5.7% margin (estimates). The data center contribution inside those numbers is not disclosed.",
 "cites": ["S1", "S5"],
}

change_view = [
 {"title": "The leasing cycle turns", "text": "Leasing grew 27% in the second quarter and 15% in the third, and leasing plus capital markets were 30.9% of third-quarter revenue (derived). A 25% fall in both, at the 16.7% Americas incremental margin, would cut quarterly Adjusted EBITDA to about $147.4 million (estimate), and data center leasing is one of the drivers the company names."},
 {"title": "Peers capture the data center operations wallet", "text": "CBRE's critical infrastructure services rose 80% and Colliers' Engineering 33%, while Cushman & Wakefield's Services grew 5%. If hyperscale clients consolidate facilities and project work with those firms, Cushman & Wakefield is left with the transaction fees and the research, which recur less reliably."},
 {"title": "Cash conversion stays weak", "text": "Nine-month operating cash flow fell to $24.4 million as working capital absorbed $336.0 million. If that does not reverse in the seasonally strong fourth quarter, the deleveraging that earned the rating upgrades slows, with net debt at about 2.9 times trailing Adjusted EBITDA (derived)."},
]

watch = [
 {"when": "Late February 2027, fourth-quarter and full-year 2026 results", "date": "2027-02-18", "estimated": True, "trigger": "Whether 2026 Adjusted EPS lands within the 18%-23% growth guided, implying $0.57 to $0.63 in the fourth quarter, and whether leasing growth and data center commentary hold.", "cites": ["S1", "S4"]},
 {"when": "Early May 2027, first-quarter 2027 results", "date": "2027-05-06", "estimated": True, "trigger": "The first quarter against a 19% leasing comparison; whether Services growth moves above 5% and any data center facilities or project work is disclosed.", "cites": ["S1", "S3"]},
 {"when": "May 2027, next Global Data Center Market Comparison", "date": "2027-05-19", "estimated": True, "trigger": "The next edition of the research that ranked Dallas the No. 1 primary market across 107 markets, and any change in where power and policy steer development.", "cites": ["S10"]},
 {"when": "2027, Vietnam feasibility study outcome", "date": "2027-06-30", "estimated": True, "trigger": "Whether the Stavian Digital Park study backs a campus that could reach 300MW by 2030, which would show Cushman & Wakefield converting advisory work into a development mandate.", "cites": ["S15", "S16"]},
]

sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-02": r["event"] = "Fourth-quarter 2025 results"
    if x["month"] == "2026-05": r["event"] = "First-quarter results; market comparison research"
    if x["month"] == "2026-07": r["event"] = "Second-quarter MarketBeat research"
    if x["month"] == "2026-08": r["event"] = "Second-quarter results"
    if x["month"] == "2026-11": r["event"] = "Third-quarter results"
    sv_rows.append(r)

figures = [
 {"type": "agreements_timeline", "title": "Debt actions and data center mandates, 2026",
  "caption": "Each row starts in the month the action was completed or reported. Values are as disclosed; the data center rows are from secondary publishers, and none discloses a fee.",
  "cites": ["S3", "S5", "S6", "S7", "S14", "S16", "S17"],
  "rows": [
   {"who": "Receivables securitization amended", "date": "2026-03", "value": "$300.0 million facility limit", "note": "Unused portion $225.0 million at the end of September", "start": "2026-03", "end": "2029-03-18", "kind": "financing"},
   {"who": "2028 Notes partially redeemed", "date": "2026-05", "value": "$100.0 million", "note": "Redemption at 100% of principal", "start": None, "end": None, "kind": "debt"},
   {"who": "Term loan tranche upsized and extended", "date": "2026-06", "value": "$1.2 billion tranche", "note": "Upsized by $353 million; pricing cut 50 basis points; maturity extended to 2033", "start": "2026-06", "end": "2033", "kind": "debt"},
   {"who": "Asia Pacific Data Centre Group advisory head appointed", "date": "2026-07", "value": "Leon Ikeda", "note": "Reported by Data Center Knowledge", "start": None, "end": None, "kind": "hire"},
   {"who": "Ho Chi Minh City campus feasibility study with APTelecom", "date": "2026-10", "value": "Feasibility study", "note": "Stavian Digital Park, a proposed data centre campus", "start": None, "end": None, "kind": "mandate"},
   {"who": "2028 Notes fully redeemed", "date": "2026-10", "value": "$150 million", "note": "No maturities until 2030", "start": None, "end": None, "kind": "debt"},
   {"who": "Scottsdale data center sale arranged", "date": "2026-12", "value": "$30.5 million", "note": "98,555-sq-ft, fully leased, 11MW of power capacity", "start": None, "end": None, "kind": "transaction"},
  ]},
 {"type": "financials", "title": "Cushman & Wakefield revenue and Adjusted EBITDA, by quarter",
  "caption": "$ millions, as reported in each quarter's results release. Revenue includes gross contract costs reimbursed by clients. Adjusted EBITDA is the company's non-GAAP measure, used here because GAAP net income was depressed by one-off items in two of the quarters shown.",
  "labels": {"series": {"sales": "Revenue", "net_income": "Adjusted EBITDA"}, "margin": "Adjusted EBITDA margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"period": "Q4 2024", "sales": 2629.5, "net_income": 222.3},
   {"period": "Q1 2025", "sales": 2284.6, "net_income": 96.2},
   {"period": "Q2 2025", "sales": 2483.9, "net_income": 161.7},
   {"period": "Q3 2025", "sales": 2605.9, "net_income": 159.6},
   {"period": "Q4 2025", "sales": 2913.8, "net_income": 238.7},
   {"period": "Q1 2026", "sales": 2535.8, "net_income": 111.3},
   {"period": "Q2 2026", "sales": 2762.6, "net_income": 183.6},
   {"period": "Q3 2026", "sales": 2807.8, "net_income": 183.7},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the Cushman & Wakefield unit economics bridge",
  "caption": "Left: Adjusted EBITDA margin on revenue net of gross contract costs a year ago, on the increment and in the third quarter of 2026. Centre: nine-month capital expenditure and working capital used against operating cash flow. Right: third-quarter Adjusted EBITDA under three scenarios (estimates).",
  "method": "Net revenue is revenue less gross contract costs, from the third-quarter release. Capital figures are nine-month totals from the release and the quarterly report. Scenarios move Adjusted EBITDA at the third-quarter incremental margin on gross revenue (11.9%) or the Americas incremental margin (16.7%).",
  "labels": {"funding": "Operating cash flow", "capital_head": "Capital: capex and working capital vs operating cash flow", "series": {"sales": "Revenue", "net_income": "Adjusted EBITDA"}, "margin": "Adjusted EBITDA margin"},
  "cites": ["S1", "S5"],
  "rows": [
   {"panel": "margin", "label": "Third quarter 2025, base", "value": "10.5%", "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "14.0%", "kind": "derived"},
   {"panel": "margin", "label": "Third quarter 2026", "value": "10.9%", "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Capital expenditures, nine months", "value": "$58.5 million", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Net working capital used for operations, nine months", "value": "$336.0 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, nine months", "value": "$24.4 million", "kind": "reported"},
   {"panel": "absorption", "label": "Third quarter 2026, actual", "sales": "$2,807.8 million", "net_income": "$183.7 million", "margin": "6.5%", "kind": "derived"},
  ]},
 {"type": "where_they_play", "title": "Where Cushman & Wakefield plays in a data center",
  "caption": "Cushman & Wakefield works at the land and building layer: site advice, leasing, sales, valuation and feasibility studies, backed by its research. It supplies none of the equipment and the sources give no data center operations revenue.",
  "cites": ["S1", "S8", "S10", "S14", "S16"],
  "rows": [
   {"area": "building_shell", "role": "plays", "label": "Land and buildings: leasing, sales, valuation and feasibility advice", "note": "Arranged a $30.5 million Scottsdale data center sale; feasibility study for a Ho Chi Minh City campus."},
   {"area": "power_train", "role": "adjacent", "label": "Power availability, assessed in site advice", "note": "Its market comparison weighs power policy across 107 markets; power is supplied by utilities and developers."},
   {"area": "campus_backbone", "role": "adjacent", "label": "Connectivity", "note": "In the Vietnam study connectivity sits with partner APTelecom."},
   {"area": "cooling", "role": "adjacent", "label": "Cooling plant", "note": "Supplied and run by others; not disclosed as a Cushman & Wakefield service."},
   {"area": "compute", "role": "adjacent", "label": "Servers and accelerators", "note": "Owned by its clients."},
   {"area": "carrier_longhaul", "role": "adjacent", "label": "Long-haul carrier networks", "note": "Not part of its business."},
  ]},
 {"type": "profit_pool", "title": "Where the money sits, and what the data center build-out changes",
  "caption": "Third quarter of 2026, $ millions as reported, except the research rows. Cushman & Wakefield reports revenue by service line but profit only by region, so its rows, like the Colliers and ABM rows, are revenue; CBRE's row is segment operating profit. The data center build-out effect describes each line's link to data center demand. In this briefing the first layer is transactions, the second services and the third the data center capital pool its research tracks.",
  "method": "Revenue and profit figures from each company's third-quarter 2026 release; research rows from Cushman & Wakefield publications (company estimates, not results). Cushman & Wakefield's data center revenue is not disclosed and is left unsized.",
  "labels": {"layers": {"passive": "Transactions: leasing and capital markets", "active_system": "Services: facilities, project and engineering work", "compute": "Data center capital (research estimates)"}, "shift": "Data center build-out"},
  "cites": ["S1", "S8", "S9", "S19", "S22", "S23"],
  "rows": [
   {"layer": "passive", "item": "Cushman & Wakefield leasing revenue", "value": "$625.9 million", "unit": "USD", "kind": "reported", "cpo_effect": "Up 15%; strength in office and industrial leasing, including data centers"},
   {"layer": "passive", "item": "Cushman & Wakefield capital markets revenue", "value": "$241.3 million", "unit": "USD", "kind": "reported", "cpo_effect": "Up 18%, with growth in all major asset classes in the Americas"},
   {"layer": "passive", "item": "CBRE Advisory Services, segment operating profit", "value": "$467 million", "unit": "USD", "kind": "reported", "cpo_effect": "Global leasing revenue up 6%"},
   {"layer": "active_system", "item": "Cushman & Wakefield services revenue", "value": "$1,821.7 million", "unit": "USD", "kind": "reported", "cpo_effect": "Up 5%; no data center line disclosed"},
   {"layer": "active_system", "item": "Colliers Engineering revenue", "value": "$497.6 million", "unit": "USD", "kind": "reported", "cpo_effect": "Up 33% on acquisitions and internal growth"},
   {"layer": "active_system", "item": "ABM revenue, fiscal third quarter", "value": "$2.3 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Up 4.2%; growth in technology-related markets"},
   {"layer": "compute", "item": "Global data center development pipeline", "value": "$2.3 trillion (company est.)", "unit": "USD", "kind": "company_estimate", "cpo_effect": "$492 billion under construction"},
   {"layer": "compute", "item": "Asia Pacific new construction capex needed by 2030", "value": "$280 billion (company est.)", "unit": "USD", "kind": "company_estimate", "cpo_effect": "More than 77% in five markets"},
   {"layer": "compute", "item": "Cushman & Wakefield data center revenue", "value": "Not disclosed: no data center revenue line, deal count or fee is reported", "unit": "USD", "kind": "unsized", "cpo_effect": "Exposure visible only as a named driver of leasing"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year revenue growth in US dollars as reported (JLL's 27% is also its local-currency figure). Transactions means brokerage-led leasing and advisory lines; services means facilities, project and engineering work. Segment definitions and fiscal periods differ, so the comparison is not like for like, and no source states a market share.",
  "method": "Reported growth and revenue from each company's third-quarter 2026 release; ABM's is its fiscal third quarter to 31 July 2026.",
  "labels": {"layers": {"passive": "Transactions and advisory", "active_system": "Services: facilities, project and engineering"}},
  "cites": ["S1", "S19", "S20", "S21", "S22", "S23"],
  "rows": [
   {"company": "Cushman & Wakefield", "segment": "Leasing", "layer": "passive", "currency": "USD", "growth": 15, "growth_basis": "reported", "revenue": "$625.9 million", "note": "Third quarter; data centers named as a driver"},
   {"company": "JLL", "segment": "Leasing Advisory", "layer": "passive", "currency": "USD", "growth": 27, "growth_basis": "reported", "revenue": "$941.8 million", "note": "Third quarter; led by industrial, office and data centers"},
   {"company": "Newmark", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 12.7, "growth_basis": "reported", "revenue": "$973.2 million", "note": "Third quarter; leasing up 26.5%"},
   {"company": "CBRE", "segment": "Advisory Services", "layer": "passive", "currency": "USD", "growth": 11.0, "growth_basis": "reported", "revenue": "$2,441 million", "note": "Third quarter; global leasing up 6%"},
   {"company": "Colliers", "segment": "Commercial Real Estate", "layer": "passive", "currency": "USD", "growth": 5, "growth_basis": "reported", "revenue": "$994.8 million", "note": "Third quarter; leasing up 6%"},
   {"company": "Cushman & Wakefield", "segment": "Services", "layer": "active_system", "currency": "USD", "growth": 5, "growth_basis": "reported", "revenue": "$1,821.7 million", "note": "Third quarter"},
   {"company": "CBRE", "segment": "Building Operations & Experience", "layer": "active_system", "currency": "USD", "growth": 17.4, "growth_basis": "reported", "revenue": "$6,856 million", "note": "Third quarter; critical infrastructure services up 80%"},
   {"company": "JLL", "segment": "Real Estate Management Services", "layer": "active_system", "currency": "USD", "growth": 9, "growth_basis": "reported", "revenue": "$5,497.4 million", "note": "Third quarter"},
   {"company": "Colliers", "segment": "Engineering", "layer": "active_system", "currency": "USD", "growth": 33, "growth_basis": "reported", "revenue": "$497.6 million", "note": "Third quarter"},
   {"company": "ABM", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 4.2, "growth_basis": "reported", "revenue": "$2.3 billion", "note": "Fiscal third quarter; organic growth 2.1%"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder, mostly the company's own research, in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: Cushman & Wakefield page, research publication, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (data centers, leasing, sales, financings, hires, results), market commentary (share price, ratings, analysts, notes) or other, which includes the company's own research reports.",
  "cites": ["S24"],
  "rows": sv_rows},
]

SEC = "https://www.sec.gov/Archives/edgar/data/"
sources = [
 {"id": "S1", "title": "Cushman & Wakefield third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": SEC + "1628369/000162836926000133/cwk-ex991q32026.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Third-quarter and nine-month results, service lines, regional segments, gross contract costs, cash flow, capex, net debt, guidance"},
 {"id": "S2", "title": "Cushman & Wakefield second quarter 2026 results release (Form 8-K exhibit 99.1)", "url": SEC + "1628369/000162836926000116/cwk-ex991q22026.htm", "date": "2026-08-05", "tier": "VRF", "used_for": "Second-quarter results, leasing growth, raised guidance, chief executive comment"},
 {"id": "S3", "title": "Cushman & Wakefield first quarter 2026 results release (Form 8-K exhibit 99.1)", "url": SEC + "1628369/000162836926000058/cwk-ex991q12026.htm", "date": "2026-05-07", "tier": "VRF", "used_for": "First-quarter results, leasing growth, securitization amendment, notes redemption"},
 {"id": "S4", "title": "Cushman & Wakefield fourth quarter and full year 2025 results release (Form 8-K exhibit 99.1)", "url": SEC + "1628369/000162836926000005/cwk-ex991q42025.htm", "date": "2026-02-19", "tier": "VRF", "used_for": "Fourth-quarter and full-year 2025 results, Greystone impairment, 2025 Adjusted EPS"},
 {"id": "S5", "title": "Cushman & Wakefield quarterly report for the quarter ended 30 September 2026 (Form 10-Q)", "url": SEC + "1628369/000162836926000136/cwk-20260930.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Cost structure, Americas commentary, capital expenditures, working capital, liquidity, securitization, currency mix"},
 {"id": "S6", "title": "Cushman & Wakefield completes redemption of 2028 Notes (Form 8-K exhibit 99.1)", "url": SEC + "1628369/000162836926000130/exhibit991-october212026re.htm", "date": "2026-10-21", "tier": "VRF", "used_for": "Debt repayments, maturities, fixed-rate share, rating upgrades"},
 {"id": "S7", "title": "Cushman & Wakefield term loan extension and partial notes redemption (Form 8-K exhibit 99.1)", "url": SEC + "1628369/000162836926000102/exhibit991-june152026.htm", "date": "2026-06-15", "tier": "VRF", "used_for": "Term loan upsizing, pricing and maturity"},
 {"id": "S8", "title": "Cushman & Wakefield releases 2026 Data Center Development Cost Guide (investor relations)", "url": "https://ir.cushmanwakefield.com/news/press-release-details/2026/Cushman--Wakefield-Releases-2026-Data-Center-Development-Cost-Guide-Citing-21-Rise-in-Per-MW-Construction-Costs/default.aspx", "date": "2026-09-01", "tier": "VRF", "used_for": "Research: powered land values per MW, global development pipeline, construction cost rise"},
 {"id": "S9", "title": "Cushman & Wakefield: APAC data centre asset values projected to exceed US$950 billion by 2030", "url": "https://www.cushmanwakefield.com/en/singapore/news/2026/08/dcil", "date": "2026-08-25", "tier": "VRF", "used_for": "Research: Asia Pacific asset values, capex need, investment concentration, pre-leasing"},
 {"id": "S10", "title": "Cushman & Wakefield 2026 Global Data Center Market Comparison", "url": "https://www.cushmanwakefield.com/en/insights/global-data-center-market-comparison", "date": "2026-05-19", "tier": "VRF", "used_for": "Research: 107-market comparison and Dallas ranking"},
 {"id": "S11", "title": "Cushman & Wakefield U.S. Data Center Development Cost Guide 2026", "url": "https://www.cushmanwakefield.com/en/united-states/insights/data-center-development-cost-guide", "date": "2026-03-28", "tier": "VRF", "used_for": "Research: land cost per acre, large-parcel prices, transaction size"},
 {"id": "S12", "title": "Cushman & Wakefield H1 2026 EMEA Data Centre Market Update", "url": "https://www.cushmanwakefield.com/en/insights/emea-data-centre-update", "date": "2026-09-15", "tier": "VRF", "used_for": "Research: EMEA committed pipeline"},
 {"id": "S13", "title": "Cushman & Wakefield APAC Data Centre Update: H1 2026", "url": "https://www.cushmanwakefield.com/en/singapore/insights/apac-data-centre-update", "date": "2026-07-30", "tier": "VRF", "used_for": "Research: Asia Pacific pipeline"},
 {"id": "S14", "title": "Inbusiness Phoenix: Investment firm acquires Scottsdale data center in $30.5M deal", "url": "https://inbusinessphx.com/commercial-real-estate/investment-firm-acquires-scottsdale-data-center-in-30-5m-deal", "date": "2026-12-03", "tier": "SRC", "used_for": "Scottsdale data center sale arranged by Cushman & Wakefield"},
 {"id": "S15", "title": "DataCenterNews Asia: Cushman Wakefield to assess Vietnam AI campus plan", "url": "https://datacenternews.asia/story/cushman-wakefield-to-assess-vietnam-ai-campus-plan", "date": "2026-09-25", "tier": "SRC", "used_for": "Potential size of the Ho Chi Minh City campus"},
 {"id": "S16", "title": "W.Media: Cushman & Wakefield, APTelecom to undertake feasibility study on Ho Chi Minh City data center", "url": "https://w.media/cushman-wakefield-aptelecom-to-undertake-feasibility-study-on-ho-chi-minh-city-data-center/", "date": "2026-10-02", "tier": "SRC", "used_for": "Feasibility study scope and partner"},
 {"id": "S17", "title": "Data Center Knowledge: Key data center and cloud appointments (Q3 2026)", "url": "https://www.datacenterknowledge.com/operations-and-management/leadership-updates-key-data-center-cloud-appointments-q3-2026-", "date": "2026-07-01", "tier": "SRC", "used_for": "Asia Pacific Data Centre Group appointment"},
 {"id": "S18", "title": "CNBC: The blue-collar AI job market is booming", "url": "https://www.cnbc.com/2026/09/26/blue-collar-jobs-ai-data-center-backlash.html", "date": "2026-09-26", "tier": "SRC", "used_for": "Cushman & Wakefield research quoted on jobs per 100 MW"},
 {"id": "S19", "title": "CBRE Group third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": SEC + "1138118/000113811826000028/cbre-20261022x8kexx991.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Peer revenue, Advisory and Building Operations & Experience growth, critical infrastructure"},
 {"id": "S20", "title": "JLL third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": SEC + "1037976/000103797626000187/exhibit991thirdquarter2026.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer revenue, Leasing Advisory and Real Estate Management Services growth"},
 {"id": "S21", "title": "Newmark Group third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": SEC + "1690680/000162828026068053/nmrkex991secversion.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer revenue and leasing growth"},
 {"id": "S22", "title": "Colliers International third quarter 2026 results release (Form 6-K exhibit 99.1)", "url": SEC + "913353/000117184326007096/exh_991.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Peer revenue, Commercial Real Estate and Engineering growth"},
 {"id": "S23", "title": "ABM Industries fiscal third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": SEC + "771497/000119312526384364/abm-ex99_1.htm", "date": "2026-09-08", "tier": "VRF", "used_for": "Peer facility services revenue and growth"},
 {"id": "S24", "title": "Faraday evidence pack for Cushman & Wakefield, weighted signal computation", "url": "faraday:evidence-pack/100acb17-d965-42ea-8f2b-0fd4e15dc1a6", "date": "2026-12-05", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]

q3 = I("S1", "183.7", "159.6", "2,807.8", "1,119.0", "2,605.9", "1,088.7")
derived = [
 D("22.3%", "625.9 / 2807.8", *I("S1", "625.9", "2,807.8")),
 D("30.9%", "(625.9 + 241.3) / 2807.8", *I("S1", "625.9", "241.3", "2,807.8")),
 D("39.9%", "1119.0 / 2807.8", *I("S1", "1,119.0", "2,807.8")),
 D("41.1%", "3335.4 / 8106.2", *I("S1", "3,335.4", "8,106.2")),
 D("$1,688.8 million", "2807.8 - 1119.0", *I("S1", "2,807.8", "1,119.0")),
 D("$1,517.2 million", "2605.9 - 1088.7", *I("S1", "2,605.9", "1,088.7")),
 D("$171.6 million", "(2807.8 - 1119.0) - (2605.9 - 1088.7)", *I("S1", "2,807.8", "1,119.0", "2,605.9", "1,088.7")),
 D("$24.1 million", "183.7 - 159.6", *I("S1", "183.7", "159.6")),
 D("14.0%", "(183.7 - 159.6) / ((2807.8 - 1119.0) - (2605.9 - 1088.7))", *q3),
 D("11.9%", inc_g, *I("S1", "183.7", "159.6", "2,807.8", "2,605.9")),
 D("16.7%", inc_am, *I("S1", "146.1", "124.2", "2,053.9", "1,923.1")),
 D("$21.9 million", "146.1 - 124.2", *I("S1", "146.1", "124.2")),
 D("$130.8 million", "2053.9 - 1923.1", *I("S1", "2,053.9", "1,923.1")),
 D("12.3%", "(478.6 - 417.5) / ((8106.2 - 3335.4) - (7374.4 - 3099.8))", *I("S1", "478.6", "417.5", "8,106.2", "3,335.4", "7,374.4", "3,099.8")),
 D("10.5%", "159.6 / (2605.9 - 1088.7)", *I("S1", "159.6", "2,605.9", "1,088.7")),
 D("10.9%", "183.7 / (2807.8 - 1119.0)", *I("S1", "183.7", "2,807.8", "1,119.0")),
 D("6.5%", "183.7 / 2807.8", *I("S1", "183.7", "2,807.8")),
 D("0.72%", "58.5 / 8106.2", *I("S1", "58.5", "8,106.2")),
 D("$47.1 million", "322.7 - 275.6", *I("S1", "322.7", "275.6")),
 D("~8.8%", "(322.7 - 275.6) * (1 - 0.26) / (58.5 + 336.0)", ("322.7", "S1"), ("275.6", "S1"), ("26%", "S1"), ("58.5", "S1"), ("$336.0 million", "S5")),
 D("~15.5%", "(478.6 - 417.5) / (58.5 + 336.0)", ("478.6", "S1"), ("417.5", "S1"), ("58.5", "S1"), ("$336.0 million", "S5")),
 D("79.5%", "146.1 / 183.7", *I("S1", "146.1", "183.7")),
 D("$1.44", "1.22 * 1.18", ("$1.22", "S4"), ("18%", "S1")),
 D("$1.50", "1.22 * 1.23", ("$1.22", "S4"), ("23%", "S1")),
 D("$0.57", "1.22 * 1.18 - 0.87", ("$1.22", "S4"), ("18%", "S1"), ("$0.87", "S1")),
 D("$0.63", "1.22 * 1.23 - 0.87", ("$1.22", "S4"), ("23%", "S1"), ("$0.87", "S1")),
 D("2.9", "2100 / (478.6 + 238.7)", ("$2.1 billion", "S1"), ("478.6", "S1"), ("238.7", "S4")),
 D("$2,527.0 million", "2807.8 * 0.9", ("2,807.8", "S1")),
 D("$150.2 million", f"183.7 - 2807.8 * 0.1 * {inc_g}", *I("S1", "183.7", "159.6", "2,807.8", "2,605.9")),
 D("5.9% (est.)", f"(183.7 - 2807.8 * 0.1 * {inc_g}) / (2807.8 * 0.9)", *I("S1", "183.7", "159.6", "2,807.8", "2,605.9")),
 D("$2,682.6 million", "2807.8 - 625.9 * 0.2", *I("S1", "2,807.8", "625.9")),
 D("$162.7 million", f"183.7 - 625.9 * 0.2 * {inc_am}", *I("S1", "183.7", "625.9", "146.1", "124.2", "2,053.9", "1,923.1")),
 D("6.1% (est.)", f"(183.7 - 625.9 * 0.2 * {inc_am}) / (2807.8 - 625.9 * 0.2)", *I("S1", "183.7", "625.9", "2,807.8", "146.1", "124.2", "2,053.9", "1,923.1")),
 D("$2,591.0 million", "2807.8 - (625.9 + 241.3) * 0.25", *I("S1", "2,807.8", "625.9", "241.3")),
 D("$147.4 million", f"183.7 - (625.9 + 241.3) * 0.25 * {inc_am}", *I("S1", "183.7", "625.9", "241.3", "146.1", "124.2", "2,053.9", "1,923.1")),
 D("5.7% (est.)", f"(183.7 - (625.9 + 241.3) * 0.25 * {inc_am}) / (2807.8 - (625.9 + 241.3) * 0.25)", *I("S1", "183.7", "625.9", "241.3", "2,807.8", "146.1", "124.2", "2,053.9", "1,923.1")),
 D("59.5%", "183.0 / 307.8", *I("S24", "183", "307.8")),
 D("36.4%", "111.9 / 307.8", *I("S24", "111.9", "307.8")),
 D("4.2%", "12.9 / 307.8", *I("S24", "12.9", "307.8")),
 D("82.5%", "90.0 / 109.15", *I("S24", "90", "109.15")),
]

spec = {
 "company_uid": "cmp_5ec017dfca049062",
 "title": "Cushman & Wakefield: a broker's share of the data center boom",
 "subtitle": "Data centers lift leasing and capital markets at Cushman & Wakefield, but its services business has no disclosed data center line and grows more slowly than CBRE's.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-05", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-05: spec written from BL4 evidence pack 100acb17-d965-42ea-8f2b-0fd4e15dc1a6, SEC EDGAR primary documents fetched the same day and stored pack artifacts.",
}

# Identity entries: "$N million" in prose where a source prints the bare table figure (dollars in millions).
NUM = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?million")
def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d.,]?\d)(?![A-Za-z_])(?!\s?(?:[Mm]illion|[Bb]illion|[Tt]rillion|[Tt]housand|bn|mn|tn|[BMKTkx]\b|%))", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
def scaled(t):
    return {float(m.group(1).replace(",", "") + (m.group(2) or "")) for m in NUM.finditer(t)}
ids = [s["id"] for s in sources]
src_keys = {k: keys(ev[k]) for k in ids}
src_scaled = {k: scaled(ev[k]) for k in ids}
have = {x["value"].replace(" (est.)", "") for x in derived}
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
for m in NUM.finditer(texts):
    val = f"${m.group(1)}{m.group(2) or ''} million"
    if val in have: continue
    n = float(m.group(1).replace(",", "") + (m.group(2) or ""))
    for sid in ids:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(1).replace(",", "") + (m.group(2) or ""), (m.group(1) + (m.group(2) or ""), sid)))
            have.add(val)
            break
    else:
        print("NO SOURCE AT ALL", val)
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
