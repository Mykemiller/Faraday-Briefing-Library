import json, sys
d = sys.argv[1]
vel = json.load(open(f"{d}/raw/velocity.json"))

derived = []
def D(value, formula, inputs):
    derived.append({"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]})

S1 = "S1"
# --- core unit economics
D("44.6%", "(1572052 - 1480677) / ((2159457 + 540129) - (2041820 + 453018))",
  [("1,572,052", S1), ("1,480,677", S1), ("2,159,457", S1), ("540,129", S1), ("2,041,820", S1), ("453,018", S1)])
D("58.9%", "(4903461 - 4202236) / ((6542561 + 1821618) - (5953830 + 1218983))",
  [("4,903,461", S1), ("4,202,236", S1), ("6,542,561", S1), ("1,821,618", S1), ("5,953,830", S1), ("1,218,983", S1)])
D("58.2%", "1572052 / (2159457 + 540129)", [("1,572,052", S1), ("2,159,457", S1), ("540,129", S1)])
D("59.3%", "1480677 / (2041820 + 453018)", [("1,480,677", S1), ("2,041,820", S1), ("453,018", S1)])
D("0.95%", "111344 / 11724461", [("111,344", "S4"), ("11,724,461", S1)])
D("27.4%", "(4903461 - 4202236) / (111344 + 2451967)",
  [("4,903,461", S1), ("4,202,236", S1), ("111,344", "S4"), ("2,451,967", "S4")])
D("0.31%", "3061 / (989.7 * 1000)", [("3,061", S1), ("$989.7 billion", S1)])
D("99.7%", "100 - 3061 / (989.7 * 1000) * 100", [("3,061", S1), ("$989.7 billion", S1)])
D("$3,061 million", "3061", [("3,061", S1)])
D("2.09 times", "6.4 * 1000 / 3061", [("$6.4 billion", S1), ("3,061", S1)])
D("44 times", "4895387 / 111344", [("4,895,387", "S4"), ("111,344", "S4")])
D("1.05 times", "5130751 / 4895387", [("5,130,751", "S4"), ("4,895,387", "S4")])
D("$235.4 million", "(5130751 - 4895387) / 1000", [("5,130,751", "S4"), ("4,895,387", "S4")])
D("$701.2 million", "(4903461 - 4202236) / 1000", [("4,903,461", S1), ("4,202,236", S1)])
D("$2,563.3 million", "(111344 + 2451967) / 1000", [("111,344", "S4"), ("2,451,967", "S4")])
D("$111.3 million", "111344 / 1000", [("111,344", "S4")])
D("$4,895.4 million", "4895387 / 1000", [("4,895,387", "S4")])
D("$5,130.8 million", "5130751 / 1000", [("5,130,751", "S4")])
D("$2,467.2 million", "2467226 / 1000", [("2,467,226", "S4")])
D("$11,724.5 million", "11724461 / 1000", [("11,724,461", S1)])
D("37.1%", "549841 / 1480677", [("549,841", S1), ("1,480,677", S1)])
D("31.8%", "499235 / 1572052", [("499,235", S1), ("1,572,052", S1)])
D("$24.1 million", "((688799 + 124647) - (628812 + 160551)) / 1000",
  [("688,799", S1), ("124,647", S1), ("628,812", S1), ("160,551", S1)])
D("$50.6 million", "(549841 - 499235) / 1000", [("549,841", S1), ("499,235", S1)])
D("2.1 times", "(549841 - 499235) / ((688799 + 124647) - (628812 + 160551))",
  [("549,841", S1), ("499,235", S1), ("688,799", S1), ("124,647", S1), ("628,812", S1), ("160,551", S1)])
D("$499.2 million", "499235 / 1000", [("499,235", S1)])
D("$618.9 million", "618943 / 1000", [("618,943", S1)])
D("$628.8 million", "628812 / 1000", [("628,812", S1)])
D("$160.6 million", "160551 / 1000", [("160,551", S1)])
D("$3,216.6 million", "3216571 / 1000", [("3,216,571", S1)])
D("$4,903.5 million", "4903461 / 1000", [("4,903,461", S1)])
D("$1,262.1 million", "1262056 / 1000", [("1,262,056", "S3")])
D("$1,572.1 million", "1572052 / 1000", [("1,572,052", S1)])
D("$1,783.4 million", "1783428 / 1000", [("1,783,428", S1)])
D("$793.4 million", "793391 / 1000", [("793,391", S1)])
D("$2,699.6 million", "(2159457 + 540129) / 1000", [("2,159,457", S1), ("540,129", S1)])
# --- BXDC arithmetic (cap rate = first-year base rent / aggregate gross value, per the summary's endnote b)
D("$350 million", "5.0 * 0.07 * 1000", [("$5.0B", "S6"), ("7.0%", "S6")])
D("$0.54 million", "5.0 * 0.07 * 1000 / 647", [("$5.0B", "S6"), ("7.0%", "S6"), ("647 MW", "S6")])
D("$262.9 million", "5.0 * 0.07 * 0.751 * 1000", [("$5.0B", "S6"), ("7.0%", "S6"), ("75.1%", "S6")])
D("24.9%", "100 - 75.1", [("75.1%", "S6")])
# --- absorption scenarios (estimates), base = Q3 2026 fee revenue and FRE
D("$2,429.6 million", "(2159457 + 540129) * 0.9 / 1000", [("2,159,457", S1), ("540,129", S1)])
D("$1,302.1 million", "(1572052 - (2159457 + 540129) * 0.1) / 1000", [("1,572,052", S1), ("2,159,457", S1), ("540,129", S1)])
D("53.6%", "(1572052 - (2159457 + 540129) * 0.1) / ((2159457 + 540129) * 0.9)", [("1,572,052", S1), ("2,159,457", S1), ("540,129", S1)])
D("$2,159.5 million", "2159457 / 1000", [("2,159,457", S1)])
D("$1,031.9 million", "(1572052 - 540129) / 1000", [("1,572,052", S1), ("540,129", S1)])
D("47.8%", "(1572052 - 540129) / 2159457", [("1,572,052", S1), ("540,129", S1), ("2,159,457", S1)])
D("$1,376.6 million", "(1572052 - (2159457 + 540129) * 0.1 + 745083 * 0.1) / 1000",
  [("1,572,052", S1), ("2,159,457", S1), ("540,129", S1), ("745,083", S1)])
D("56.7%", "(1572052 - (2159457 + 540129) * 0.1 + 745083 * 0.1) / ((2159457 + 540129) * 0.9)",
  [("1,572,052", S1), ("2,159,457", S1), ("540,129", S1), ("745,083", S1)])
# --- financials ($ millions)
fin = [("Q1 2025", 2763846, 1262056, "S3"), ("Q2 2025", 3074604, 1459503, "S2"), ("Q3 2025", 3302326, 1480677, "S1"),
       ("Q4 2025", 3935973, 1535301, "S1"), ("Q1 2026", 3433373, 1547981, "S1"), ("Q2 2026", 3802071, 1783428, "S1"),
       ("Q3 2026", 3216571, 1572052, "S1")]
fin_rows = []
for p, rev, fre, src in fin:
    r1, r2 = round(rev / 1000, 1), round(fre / 1000, 1)
    D(f"{r1:,.1f}", f"{rev} / 1000", [(f"{rev:,}", src)])
    D(f"{r2:,.1f}", f"{fre} / 1000", [(f"{fre:,}", src)])
    fin_rows.append({"period": p, "sales": r1, "net_income": r2})

def P(text, cites):
    return {"text": text, "cites": cites}

sections = [
 {"heading": "The order book: what Blackstone bought", "kicker": "Blackstone sells no capacity; its demand evidence is the capital it commits, and in 2026 that capital moved from developing data centers to buying hyperscalers' finished halls.", "paragraphs": [
  P("Blackstone's order book is the money its funds and vehicles put to work. In the first quarter of 2026 Real Estate deployed $7.0 billion, including a U.S. developer of hyperscale data centers. In the second quarter it deployed $5.8 billion, including a joint venture with Related Digital to develop a data center campus in Michigan, and it raised $2.0 billion from the initial public offering of Blackstone Digital Infrastructure Trust, the listed data center REIT that trades as BXDC. The same quarter's realizations included the Digital Realty joint venture, so the firm is selling older data center stakes while it buys new ones.", ["S3", "S2"]),
  P("November brought the largest single disclosure. BXDC agreed to acquire a 75% controlling interest in two newly developed powered shell data center campuses of 647 MW in a sale-leaseback with a cloud provider rated S&P AA, which BXDC's chief executive named as Amazon. The aggregate gross value is $5.0B at 100% share, including transaction costs, across 13 buildings at about $385M each. The terms are a 7.0% initial cap rate, 2.75% annual rent escalators, a triple-net lease and a 12 year initial term that extends to 32 years. More than two thirds of the capacity sits in Northern Indiana and less than a third in Mississippi.", ["S5", "S6"]),
  P("This is a lease, not a purchase commitment by a customer, and no minimum spend is published. Because BXDC defines the cap rate as first-year base rent over aggregate gross value, the 7.0% rate implies first-year base rent of about $350 million at 100% share, or about $0.54 million per MW, and about $262.9 million for BXDC's 75.1% interest. Amazon keeps the other 24.9% and the tenant pays taxes, insurance and maintenance under the triple-net structure. For a hyperscaler the trade is cash today for rent over 12 to 32 years; for Blackstone it is a new, fee-earning asset class sourced directly from the tenant.", ["S6", "S19"]),
  P("The rest of the year's pipeline is larger but softer. AirTrunk, the Australian hyperscale operator Blackstone backs, signed a memorandum with the Government of Andhra Pradesh for two data centers totaling 1.8 GW, including a 1.4 GW campus. Blackstone announced a plan to invest US$ 30 billion in Japan's AI data centers over three to five years, and Blackstone-backed Neysa plans a 2 GW AI compute factory in Andhra Pradesh with CleanMax, an investment of ₹8,000 crore. These are memoranda and plans: each figure is a ceiling, and none publishes a minimum purchase or a committed lease.", ["S18", "S22", "S17"]),
 ]},
 {"heading": "The numbers", "kicker": "Fee related earnings grew 17% in the first nine months of 2026, but Real Estate, the segment that holds most of the data center book, fell 9% in the third quarter.", "paragraphs": [
  P("Blackstone reported fee related earnings of $1.6 billion, or $1.26 a share, for the third quarter of 2026, up 6% on a year earlier. Distributable earnings fell 9% to $1.7 billion as realized performance revenues dropped, and total segment revenues fell 3% to $3,216.6 million. Over the first nine months fee related earnings rose 17% to $4,903.5 million, which is the line that best captures the recurring economics of the data center platforms Blackstone manages.", ["S1"]),
  P("The capital base keeps growing. Total assets under management reached $1,368.3 billion, up 10%, and fee-earning assets $989.7 billion, up 9%. Perpetual capital reached $562.3 billion, up 12%, and fee-earning perpetual capital was $469.5 billion, 47% of fee-earning assets. Inflows were $63.3 billion in the quarter and $271.6 billion over twelve months. Perpetual vehicles such as BXDC matter because their fees do not depend on raising a new fund every few years.", ["S1"]),
  P("The segment mix shows where the momentum sits. Real Estate fee related earnings fell 9% to $499.2 million, management fees fell 9%, and the opportunistic real estate funds declined 3.2% in the quarter and 4.0% over twelve months; Real Estate assets fell 4% to $309.0 billion. Private Equity, which includes infrastructure, grew fee related earnings 26% to $618.9 million, with infrastructure up 6.4% in the quarter and 28.9% over twelve months and $3.7 billion of infrastructure inflows. Real Estate's share of firm fee related earnings fell from 37.1% to 31.8% in a year.", ["S1"]),
  P("Seven quarters of results show a rising but uneven line. Fee related earnings climbed from $1,262.1 million in the first quarter of 2025 to $1,783.4 million in the second quarter of 2026, lifted that quarter by $793.4 million of fee related performance revenues, then eased to $1,572.1 million in the third quarter. The swing comes from performance-linked fees on perpetual vehicles, which the absorption cases in the next section stress.", ["S1", "S2", "S3"]),
 ]},
 {"heading": "Unit economics: a capital-light toll on data center capital", "kicker": "Each extra dollar of fee revenue earned 44.6 cents of fee related earnings in the third quarter and 58.9 cents over nine months, while Blackstone's own capital spending ran at under 1% of revenues.", "paragraphs": [
  P("We measure fee revenue as management and advisory fees plus fee related performance revenues, the two lines that feed fee related earnings. On that basis the incremental margin was 44.6% in the third quarter against a year earlier and 58.9% over the first nine months. The quarter's margin was 58.2%, down from 59.3%, because fee related compensation rose 13% while management fees rose 6%. Over nine months the operating leverage held, which is what a manager of large perpetual vehicles should show.", ["S1"]),
  P("Blackstone itself spends almost nothing on the buildings. Purchases of furniture, equipment and leasehold improvements were $111.3 million in the first nine months, 0.95% of total revenues of $11,724.5 million; the data center capital sits in the funds and in BXDC. Blackstone's own GP and fund investments were $3,061 million at quarter end, 0.31% of fee-earning assets, so outside investors provide about 99.7% of the capital it earns fees on. That ratio is the customer funding line for an asset manager.", ["S1", "S4"]),
  P("A rough incremental return follows. The nine-month gain in fee related earnings of $701.2 million, set against capital spending plus investments purchased of $2,563.3 million, gives about 27.4% before tax (estimate, same-period basis; we assume most investments purchased are fund and treasury positions rather than data center equity). Cash discipline is tighter than the earnings imply: dividends of $5,130.8 million exceeded net cash from operating activities of $4,895.4 million by $235.4 million, and Blackstone drew $2,467.2 million of loan proceeds in the same nine months.", ["S1", "S4"]),
  P("The leverage cuts both ways. In Real Estate, fee revenue fell $24.1 million in the third quarter while fee related earnings fell $50.6 million, 2.1 times as much, because Real Estate fee related compensation rose 16% even as management fees fell. Fee related performance revenues in the segment still rose 29% to $160.6 million. A slowdown in data center and property fundraising therefore reaches earnings faster than it reaches revenue.", ["S1"]),
 ]},
 {"heading": "Capacity and the value chain", "kicker": "Blackstone owns the shell, the land and increasingly the power behind data centers; it leaves the IT and interconnection to tenants and operators.", "paragraphs": [
  P("Through QTS and AirTrunk Blackstone plays the building and the campus. QTS assembled 1,700 acres in Pennsylvania near a nuclear plant at roughly $330,000/acre, a land price set by power access rather than soil. AirTrunk counts 3+ GW of operating and planned capacity. On the power side, Blackstone's latest energy transition fund closed at $8.7bn, 50 percent higher than the previous fund, and the third quarter brought $2.5 billion for the fifth energy transition fund.", ["S16", "S15", "S20", "S1"]),
  P("Blackstone's own filings describe how the pieces fit. Its opportunistic real estate funds have made significant investments in logistics, data centers and other property, and its Core+ strategy now includes a NYSE-listed REIT focused on acquiring and owning data centers. BXDC calls its manager the largest financial investor in data center and digital infrastructure assets globally. The servers, networks and interconnection hubs belong to tenants and to operators such as Equinix and Digital Realty.", ["S4", "S5"]),
 ]},
 {"heading": "The wallet: what each layer earns", "kicker": "", "paragraphs": [
  P("Data center economics reach Blackstone's income statement in three streams: management fees, Real Estate's $628.8 million in the quarter; fee related performance revenues, $160.6 million; and realized carried interest when assets are sold. The tenant's rent, about $350 million in the first year on the BXDC portfolio at 100% share, accrues to BXDC and its shareholders; Blackstone earns a management fee on top as external manager, but no source in this briefing gives the fee rate, so Blackstone's cut of that rent is not sized.", ["S1", "S5", "S6"]),
  P("The architecture shift is the hyperscaler sale-leaseback. BXDC's chief executive says the channel doubles the company's total addressable market, and BXDC's buy-box targets asset yields of 5.75% - 7.0%+ and $250M - $1.5B+ per building. Rivals have noticed: Blue Owl plans a data center REIT seeded with approximately $6.5 billion of its own assets on a similar model. If more capital chases the same buildings, entry yields fall and the fee stream grows while the funds' returns shrink.", ["S5", "S6", "S21"]),
 ]},
 {"heading": "Against the peer set", "kicker": "", "paragraphs": [
  P("Among alternative asset managers Blackstone grew fee related earnings 6% in the third quarter, against 23.0% at Apollo and 14% at Blue Owl, whose fee related earnings margins were 58.4% and 58.8% against Blackstone's 58.2% on our fee-revenue basis. The data center owner-operators grew faster at the top line: Equinix 12% on a normalized and constant currency basis (11% reported), Digital Realty 21% and Iron Mountain 12.8% organically (13.5% reported). The layers are not substitutes and their measures differ, so the comparison is not like for like.", ["S1", "S7", "S8", "S9", "S10", "S11"]),
 ]},
 {"heading": "Market dynamics", "kicker": "Coverage of Blackstone rose from 21 distinct headlines in January to 132 in November, and operating news outweighs market commentary in every month.", "paragraphs": [
  P("Faraday's weighted signal rose from 13 in January to 70 in November. The operating strand, data center deals, fund closes and results, peaked at 50.9 in October and stood at 46.15 in November, against 17.45 for market commentary. The one month in which commentary came close was June, at 21.8. The record says the story is being driven by transactions rather than by the share price.", ["S12"]),
  P("The capital markets read is cooler than the operating record. QTS cut a planned private debt sale from roughly $800 million to about $300 million rather than pay higher yields, and AirTrunk delayed a $1.5 billion Singapore REIT listing amid higher rates and an AI stock selloff. Insurance is a further constraint: AI campuses may need $15–30B of coverage, and KKR and Blackstone have walked away from data center loans where natural disaster insurance was insufficient.", ["S14", "S15", "S13"]),
 ]},
]

figures = [
 {"type": "agreements_timeline", "title": "Data center commitments and capital raises, 2026",
  "caption": "Each row starts in the month or quarter Blackstone or the reporting publisher disclosed it. Memoranda and plans are ceilings; no row publishes a minimum purchase or committed lease amount.",
  "cites": ["S2", "S3", "S5", "S6", "S14", "S15", "S17", "S18", "S20"],
  "rows": [
   {"who": "U.S. developer of hyperscale data centers (Real Estate funds)", "date": "2026-Q1", "value": "Not disclosed", "note": "Part of $7.0 billion deployed by Real Estate in the quarter", "start": None, "end": None, "kind": "investment"},
   {"who": "BXDC initial public offering", "date": "2026-05", "value": "$2.0 billion", "note": "Counted in Real Estate inflows; IPO closed May 15, 2026", "start": None, "end": None, "kind": "financing"},
   {"who": "Related Digital joint venture, Michigan campus", "date": "2026-Q2", "value": "Not disclosed", "note": "Joint venture to develop a data center campus", "start": None, "end": None, "kind": "investment"},
   {"who": "Energy transition fund close", "date": "2026-10", "value": "$8.7bn", "note": "50 percent higher than the previous fund", "start": None, "end": None, "kind": "fund"},
   {"who": "AirTrunk Singapore REIT listing", "date": "2026-10", "value": "$1.5 billion", "note": "Reported delayed amid higher rates and market volatility", "start": None, "end": None, "kind": "financing"},
   {"who": "AirTrunk memorandum, Andhra Pradesh", "date": "2026-11", "value": "1.8 GW", "note": "Two proposed data centers, including a 1.4 GW campus", "start": None, "end": None, "kind": "memorandum"},
   {"who": "Neysa and CleanMax AI compute factory", "date": "2026-11", "value": "₹8,000 crore", "note": "2 GW; commissioning targeted for March 2028", "start": None, "end": None, "kind": "memorandum"},
   {"who": "QTS private debt sale", "date": "2026-11", "value": "About $300 million", "note": "Cut from roughly $800 million", "start": None, "end": None, "kind": "financing"},
   {"who": "BXDC sale-leaseback with Amazon", "date": "2026-11", "value": "$5.0 billion gross value", "note": "75% interest, 647 MW, 7.0% initial cap rate, 12-year initial lease", "start": None, "end": None, "kind": "lease"},
  ]},
 {"type": "financials", "title": "Blackstone segment revenues and fee related earnings, by quarter",
  "caption": "$ millions, total segments, as reported in each quarter's results release (converted from $ thousands). The lower bar is fee related earnings, the recurring fee line; the ratio printed is fee related earnings over total segment revenues, which include realized performance revenues.",
  "labels": {"series": {"sales": "Total segment revenues", "net_income": "Fee related earnings"}, "margin": "fee related earnings to segment revenues"},
  "cites": ["S1", "S2", "S3"], "rows": fin_rows},
 {"type": "unit_economics_bridge", "title": "From fee margin to capital: the unit economics bridge",
  "caption": "Left: fee related earnings margin on the base, the increment and the blend, third quarters. Centre: Blackstone's own capital spending against its operating cash flow, nine months 2026. Right: fee related earnings under three stress cases (estimates).",
  "method": "Fee revenue is management and advisory fees, net, plus fee related performance revenues, from the third-quarter 2026 release. Capital spending is purchases of furniture, equipment and leasehold improvements; operating cash is net cash provided by operating activities, both from the 10-Q. Absorption cuts third-quarter fee revenue by 10% with costs fixed, removes fee related performance revenues, or cuts fee revenue by 10% with fee related compensation falling in proportion.",
  "labels": {"funding": "Net cash from operating activities", "capital_head": "Capital: Blackstone's own capex vs operating cash", "absorption_head": "Absorption: fee related earnings if fees slip", "series": {"sales": "Fee revenue", "net_income": "Fee related earnings"}, "margin": "fee related earnings margin"},
  "cites": ["S1", "S4"],
  "rows": [
   {"panel": "margin", "label": "Q3 2025, base", "value": "59.3%", "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "44.6%", "kind": "derived"},
   {"panel": "margin", "label": "Q3 2026, blended", "value": "58.2%", "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Capital spending, nine months 2026", "value": "$111.3 million", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Net cash from operating activities, nine months 2026", "value": "$4,895.4 million", "kind": "derived"},
   {"panel": "absorption", "label": "Q3 2026, actual", "sales": "$2,699.6 million", "net_income": "$1,572.1 million", "margin": "58.2%", "kind": "derived"},
  ]},
 {"type": "where_they_play", "title": "Where Blackstone plays on a data center campus",
  "caption": "Blackstone's funds own the shell, the land and a growing share of the power; tenants own the compute and operators run interconnection.",
  "cites": ["S1", "S6", "S9", "S10", "S16", "S17", "S20"],
  "rows": [
   {"area": "building_shell", "role": "plays", "label": "Powered shells and campuses", "note": "BXDC is buying 75% of 13 AWS powered shell buildings, 647 MW, $5.0 billion gross value."},
   {"area": "campus_backbone", "role": "plays", "label": "Land and site assembly", "note": "QTS assembled 1,700 acres in Pennsylvania at roughly $330,000/acre."},
   {"area": "power_train", "role": "plays", "label": "Energy and power", "note": "Energy transition fund closed at $8.7bn; $2.5 billion raised for the fifth fund in the third quarter."},
   {"area": "compute", "role": "plays", "label": "AI cloud (Neysa)", "note": "Blackstone-backed Neysa plans a 2 GW AI compute factory with CleanMax."},
   {"area": "rack_row", "role": "adjacent", "label": "IT fit-out", "note": "Tenants own servers; BXDC's lease is triple net."},
   {"area": "meet_me", "role": "adjacent", "label": "Interconnection", "note": "Run by operators such as Equinix and Digital Realty."},
  ]},
 {"type": "profit_pool", "title": "Where the data center money sits, and what sale-leasebacks change",
  "caption": "USD. Quarterly fee earnings, an asset value and a capital raise are shown side by side for scale only; they are different kinds of number. First-year rent is derived from BXDC's cap rate definition. Blackstone's fee share of tenant spending is not sized: no source gives BXDC's fee rate or the data center share of Blackstone's fees.",
  "method": "Fee related earnings from the third-quarter 2026 release, converted from $ thousands where derived; BXDC terms from its transaction summary; AirTrunk from a secondary publisher.",
  "labels": {"layers": {"passive": "Blackstone fee streams", "active_system": "Data center assets and capital raises", "compute": "Tenant compute"}, "shift": "Hyperscaler sale-leasebacks"},
  "cites": ["S1", "S6", "S15"],
  "rows": [
   {"layer": "passive", "item": "Blackstone fee related earnings, Q3 2026", "value": "$1.6 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Sale-leasebacks turn hyperscalers' finished halls into fee-earning perpetual capital, already 47% of fee-earning assets"},
   {"layer": "passive", "item": "Real Estate fee related earnings, Q3 2026", "value": "$499.2 million", "unit": "USD", "kind": "derived", "cpo_effect": ""},
   {"layer": "passive", "item": "Private Equity fee related earnings, including infrastructure, Q3 2026", "value": "$618.9 million", "unit": "USD", "kind": "derived", "cpo_effect": ""},
   {"layer": "active_system", "item": "BXDC and AWS powered shell portfolio, gross value at 100% share", "value": "$5.0 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Hyperscalers sell built shells and lease them back; the 7.0% initial cap rate prices the capital"},
   {"layer": "active_system", "item": "First-year base rent implied by the 7.0% cap rate", "value": "$350 million", "unit": "USD", "kind": "derived", "cpo_effect": ""},
   {"layer": "active_system", "item": "First-year base rent per MW, 647 MW", "value": "$0.54 million", "unit": "USD per MW", "kind": "derived", "cpo_effect": ""},
   {"layer": "active_system", "item": "AirTrunk Singapore REIT listing, delayed", "value": "$1.5 billion", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "Blackstone's fee share of tenant AI spending", "value": "Not sized: no source gives BXDC's fee rate or the data center share of Blackstone's fees", "unit": "USD", "kind": "unsized", "cpo_effect": ""},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year growth in US dollars. Layers: passive here means alternative asset managers, measured on fee related earnings; active/system means data center owner-operators, measured on revenue. The measures differ, so the comparison is not like for like.",
  "method": "Asset managers: growth in fee related earnings as reported. Operators: revenue growth, organic or constant-currency where given (Equinix normalized and constant currency, Iron Mountain organic).",
  "labels": {"layers": {"passive": "Alternative asset managers", "active_system": "Data center owner-operators"}},
  "cites": ["S1", "S7", "S8", "S9", "S10", "S11"],
  "rows": [
   {"company": "Blackstone", "segment": "Fee related earnings", "layer": "passive", "currency": "USD", "growth": 6, "growth_basis": "reported", "revenue": "FRE $1.6 billion", "note": "17% over nine months"},
   {"company": "Apollo", "segment": "Fee related earnings", "layer": "passive", "currency": "USD", "growth": 23.0, "growth_basis": "reported", "revenue": "FRE $802 (US$ millions)", "note": "FRE margin 58.4%"},
   {"company": "Blue Owl", "segment": "Fee related earnings", "layer": "passive", "currency": "USD", "growth": 14, "growth_basis": "reported", "revenue": "FRE 427,457 (US$ thousands)", "note": "FRE margin 58.8%"},
   {"company": "Equinix", "segment": "Revenue", "layer": "active_system", "currency": "USD", "growth": 12, "growth_basis": "organic", "revenue": "$2.571 billion", "note": "Normalized and constant currency; 11% reported"},
   {"company": "Digital Realty", "segment": "Revenue", "layer": "active_system", "currency": "USD", "growth": 21, "growth_basis": "reported", "revenue": "$1.9 billion"},
   {"company": "Iron Mountain", "segment": "Revenue", "layer": "active_system", "currency": "USD", "growth": 12.8, "growth_basis": "organic", "revenue": "$2.0 billion", "note": "Whole company, mostly storage; 13.5% reported"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (data centers, campuses, funds, deals, capacity, results), market commentary (share price, ratings, analysts, stakes) or other.",
  "cites": ["S12"],
  "rows": [{"month": x["m"], "raw": x["raw"], "weighted": float(x["weighted"]), "by_theme": {"operating": float(x["operating"]), "market": float(x["market"]), "other": float(x["other"])}} for x in vel]},
]

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental fee related earnings margin, Q3 2026 against Q3 2025", "value": "44.6%", "kind": "derived", "formula": "(1,572,052 - 1,480,677) / ((2,159,457 + 540,129) - (2,041,820 + 453,018)); $ thousands, fee revenue = management fees plus fee related performance revenues", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental fee related earnings margin, first nine months of 2026 against 2025", "value": "58.9%", "kind": "derived", "formula": "(4,903,461 - 4,202,236) / ((6,542,561 + 1,821,618) - (5,953,830 + 1,218,983))", "cites": ["S1"]},
  {"key": "other", "label": "Fee related earnings margin, Q3 2026 (Q3 2025: 59.3%)", "value": "58.2%", "kind": "derived", "formula": "1,572,052 / (2,159,457 + 540,129)", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Blackstone's own capital spending to total revenues, first nine months of 2026", "value": "0.95%", "kind": "derived", "formula": "111,344 / 11,724,461; purchases of furniture, equipment and leasehold improvements over GAAP total revenues", "cites": ["S1", "S4"]},
  {"key": "incremental_roic", "label": "Incremental pre-tax return on capital spending plus investments purchased, first nine months of 2026", "value": "27.4%", "kind": "estimate", "formula": "(4,903,461 - 4,202,236) / (111,344 + 2,451,967); nine-month gain in fee related earnings over nine-month capex plus investments purchased, same-period basis, before tax; most investments purchased are fund and treasury positions", "cites": ["S1", "S4"]},
  {"key": "customer_funding", "label": "Share of fee-earning assets funded by investors other than Blackstone's GP and fund investments", "value": "99.7%", "kind": "derived", "formula": "100 - 3,061 / (989.7 x 1,000) x 100; GP and fund investments of $3,061 million against fee-earning assets of $989.7 billion", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Amazon's retained interest in the BXDC portfolio", "value": "24.9%", "kind": "derived", "formula": "100 - 75.1", "cites": ["S6"]},
  {"key": "other", "label": "Real Estate fee related earnings lost per dollar of Real Estate fee revenue lost, Q3 2026", "value": "2.1 times", "kind": "derived", "formula": "(549,841 - 499,235) / ((688,799 + 124,647) - (628,812 + 160,551))", "cites": ["S1"]},
  {"key": "other", "label": "Dividends paid over net cash from operating activities, first nine months of 2026", "value": "1.05 times", "kind": "derived", "formula": "5,130,751 / 4,895,387", "cites": ["S4"]},
  {"key": "other", "label": "Twelve-month fee related earnings over GP and fund investments", "value": "2.09 times", "kind": "derived", "formula": "6.4 x 1,000 / 3,061; $6.4 billion over $3,061 million", "cites": ["S1"]},
 ],
 "absorption": [
  {"scenario": "Fee revenue -10% against Q3 2026, costs held fixed", "sales": "$2,429.6 million", "net_income": "$1,302.1 million", "margin": "53.6% (est.)", "kind": "estimate"},
  {"scenario": "Fee related performance revenues fall to zero, costs held fixed", "sales": "$2,159.5 million", "net_income": "$1,031.9 million", "margin": "47.8% (est.)", "kind": "estimate"},
  {"scenario": "Fee revenue -10%, fee related compensation falls by the same 10%", "sales": "$2,429.6 million", "net_income": "$1,376.6 million", "margin": "56.7% (est.)", "kind": "estimate"},
 ],
 "verdict": "The data center build looks attractive for Blackstone's own shareholders because it needs almost none of their capital: capital spending runs at 0.95% of revenues and extra fee revenue earned 58.9 cents of fee related earnings over nine months. No cost of capital appears in the sources, so this briefing makes no accretion claim for the funds or for BXDC. The proof would be Real Estate fee related earnings growing again as BXDC and the data center funds add fee-earning assets, with performance-linked fees holding up.",
 "cites": ["S1", "S4"],
}

take = {
 "position": "We think Blackstone's data center business is best read as a toll on other people's capital: extra fee revenue earns 44.6 to 58.9 cents of fee related earnings with almost no Blackstone capital, so the risk is not construction but whether hyperscalers, lenders and REIT buyers keep pricing finished halls near a 7% yield.",
 "basis": "Third-quarter 2026 fee related earnings of $1.6 billion, up 6%, and up 17% over nine months; Real Estate fee related earnings down 9%; BXDC's $5.0 billion sale-leaseback at a 7.0% initial cap rate; QTS's debt sale cut to about $300 million; Blackstone's capital spending at 0.95% of revenues. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Blackstone is now a ready buyer of finished shells: BXDC accepted a 7.0% initial cap rate with 2.75% annual escalators on a 12 year initial lease for 647 MW of AWS buildings, about $385M a building. Its stated buy-box, asset yields of 5.75% - 7.0%+ and $250M - $1.5B+ per building, is the price band for recycling data center capex through a sale-leaseback.", "cites": ["S6"]},
  {"persona": "institutional_investors", "implication": "Data center exposure reaches Blackstone shareholders through fees, not property: Real Estate fee related earnings fell 9% in the third quarter while Private Equity's, which include infrastructure, rose 26%, and fee-earning perpetual capital reached $469.5 billion, 47% of fee-earning assets. Track whether BXDC and the data center funds return Real Estate to growth; no source gives BXDC's management fee rate.", "cites": ["S1", "S5"]},
  {"persona": "competing_vendors", "implication": "For rival managers and developers the bar is rising: Apollo grew fee related earnings 23.0% and Blue Owl 14% in the third quarter against Blackstone's 6%, and Blue Owl plans a data center REIT seeded with approximately $6.5 billion of assets on the BXDC model. Developers selling to Blackstone should expect pricing discipline: QTS cut a debt sale rather than pay higher yields.", "cites": ["S1", "S7", "S8", "S21", "S14"]},
 ],
}

change_view = [
 {"title": "Data center capital stops clearing near 7%", "text": "If lenders and REIT buyers demand higher yields, as QTS's cut debt sale and AirTrunk's delayed listing suggest they might, inflows to the data center vehicles slow and fee growth with them. Our estimate: fee revenue 10% below the third-quarter level with costs held would cut quarterly fee related earnings from $1,572.1 million to about $1,302.1 million and the margin from 58.2% to 53.6%."},
 {"title": "Performance-linked fees dry up", "text": "Fee related performance revenues, $540 million in the third quarter, depend on returns in perpetual vehicles. If valuations fall, as Real Estate's opportunistic funds did by 3.2% in the quarter, and those fees went to zero with costs held, fee related earnings would fall to about $1,031.9 million and the margin to 47.8% (estimate)."},
 {"title": "Insurance and lending capacity bind", "text": "AI campuses may need $15–30B of insurance each, and Blackstone has already walked away from loans where disaster cover was short. If insurers and lenders cap their exposure, construction finance for QTS-style campuses tightens, the sale-leaseback pipeline thins and Real Estate fee related earnings, already down 9%, keep falling at twice the rate of fee revenue."},
]

watch = [
 {"when": "By the end of 2026, BXDC sale-leaseback closing", "date": "2026-12-31", "estimated": True, "trigger": "Whether the $5.0B AWS transaction closes on the announced 7.0% initial cap rate and 2.75% escalators, or is repriced.", "cites": ["S6"]},
 {"when": "Late January 2027, Blackstone fourth-quarter 2026 results", "date": "2027-01-28", "estimated": True, "trigger": "Whether Real Estate fee related earnings recover from the 9% third-quarter decline and whether fee related earnings per share beats the third quarter's $1.26.", "cites": ["S1"]},
 {"when": "Late February 2027, BXDC fourth-quarter results", "date": "2027-02-25", "estimated": True, "trigger": "First results with rent from the 647 MW portfolio; whether AFFO per share moves well above the third quarter's $0.17.", "cites": ["S5", "S6"]},
 {"when": "First half of 2027, AirTrunk listing", "date": "2027-06-30", "estimated": True, "trigger": "Whether the delayed $1.5 billion Singapore REIT listing launches, a test of public demand for Blackstone-backed data center equity.", "cites": ["S15"]},
]

sources = [
 {"id": "S1", "title": "Blackstone third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1393818/000119312526428297/d160590dex991.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Third-quarter 2026 GAAP and segment results, five-quarter total segments table, AUM, capital metrics, Real Estate and Private Equity segments, balance sheet"},
 {"id": "S2", "title": "Blackstone second quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1393818/000119312526313250/d153439dex991.htm", "date": "2026-07-23", "tier": "VRF", "used_for": "BXDC IPO inflow, Related Digital joint venture, Digital Realty JV realization, second-quarter 2025 results"},
 {"id": "S3", "title": "Blackstone first quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1393818/000119312526171788/d60443dex991.htm", "date": "2026-04-23", "tier": "VRF", "used_for": "Hyperscale data center developer investment, first-quarter 2025 results"},
 {"id": "S4", "title": "Blackstone quarterly report for the period ended 30 September 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/1393818/000119312526451802/d179995d10q.htm", "date": "2026-11-06", "tier": "VRF", "used_for": "Cash flow statement, organization note, Real Estate strategy description including BXDC"},
 {"id": "S5", "title": "Blackstone Digital Infrastructure Trust third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/2100161/000210016126000015/exhibit991-20260930.htm", "date": "2026-11-16", "tier": "VRF", "used_for": "Amazon sale-leaseback announcement, BXDC strategy, external management by Blackstone, AFFO per share"},
 {"id": "S6", "title": "Blackstone Digital Infrastructure Trust transaction summary (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/2100161/000210016126000015/bxdc-transactionsummary.htm", "date": "2026-11-16", "tier": "VRF", "used_for": "Sale-leaseback terms: 647 MW, $5.0B gross value, 7.0% cap rate, escalators, lease term, buy-box"},
 {"id": "S7", "title": "Apollo third quarter 2026 earnings release (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/1858681/000185868126000063/agmearningsrelease3q2026.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer fee related earnings growth and margin"},
 {"id": "S8", "title": "Blue Owl third quarter 2026 earnings presentation (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/1823945/000182394526000050/blueowlearningsdeck93026.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer fee related earnings growth and margin"},
 {"id": "S9", "title": "Equinix third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1101239/000110123926000178/a991eqix-q326xpr.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer revenue growth"},
 {"id": "S10", "title": "Digital Realty third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1297996/000110465926120212/dlr-ex99d1.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer revenue growth"},
 {"id": "S11", "title": "Iron Mountain third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1020569/000102056926000081/q32026earningspressrelea.htm", "date": "2026-11-05", "tier": "VRF", "used_for": "Peer revenue growth"},
 {"id": "S12", "title": "Faraday evidence pack: Blackstone, distinct headlines per month, tier-weighted", "url": "faraday:evidence-pack/defa8fc8-299b-4bb1-9de5-4ed76b0c53e8", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity"},
 {"id": "S13", "title": "Investing.com: AI data centers are running into an insurance problem", "url": "https://www.investing.com/analysis/ai-data-centers-are-running-into-an-insurance-problem-200691349", "date": "2026-11-12", "tier": "SRC", "used_for": "Insurance capacity and loans Blackstone walked away from"},
 {"id": "S14", "title": "investingLive: Blackstone's QTS cuts AI data center debt sale", "url": "https://investinglive.com/stocks/weekend-blackstone-s-qts-cuts-ai-data-center-debt-sale-60-as-investors-push-back-on-pricing/", "date": "2026-11-15", "tier": "SRC", "used_for": "QTS private debt sale reduced"},
 {"id": "S15", "title": "Bisnow: Blackstone-backed AirTrunk reportedly delaying $1.5B IPO", "url": "https://www.bisnow.com/news/national/data-center-capital-markets/data-center-firm-airtrunk-may-delay-1-5b-ipo", "date": "2026-10-13", "tier": "SRC", "used_for": "AirTrunk capacity and delayed listing"},
 {"id": "S16", "title": "Cashpian: Data center land prices follow megawatts, not soil", "url": "https://www.cashpian.com/data-centers/land-prices", "date": "2026-10-06", "tier": "SRC", "used_for": "QTS Pennsylvania land assemblage"},
 {"id": "S17", "title": "Saur Energy: CleanMax and Neysa plan 2 GW net-zero AI compute factory in Andhra Pradesh", "url": "https://www.saurenergy.com/solar-energy-news/cleanmax-and-neysa-plan-2-gw-net-zero-ai-compute-factory-in-andhra-pradesh-12805590", "date": "2026-11-13", "tier": "SRC", "used_for": "Neysa AI compute factory"},
 {"id": "S18", "title": "W.Media: AirTrunk planning 1.8 GW of data center capacity in Andhra Pradesh", "url": "https://w.media/airtrunk-planning-1-8-gw-of-data-center-capacity-in-andhra-pradesh/", "date": "2026-11-16", "tier": "SRC", "used_for": "AirTrunk Andhra Pradesh memorandum"},
 {"id": "S19", "title": "Electroneconomics: M&A notes, Amazon and Blackstone AWS sale-leaseback at 7.0% cap rate", "url": "https://electroneconomics.substack.com/p/m-and-a-notes-from-amzn-nrg-d-dbrg", "date": "2026-11-20", "tier": "SRC", "used_for": "Secondary account of the sale-leaseback (cross-check)"},
 {"id": "S20", "title": "DCD: Blackstone closes latest energy transition fund at $8.7bn", "url": "https://www.datacenterdynamics.com/en/news/blackstone-closes-latest-energy-transition-fund-at-87bn-backs-several-data-center-focused-energy-firms/", "date": "2026-10-20", "tier": "SRC", "used_for": "Energy transition fund size"},
 {"id": "S21", "title": "Data Center View: Blue Owl plans data center REIT seeded with $6.5B of its own assets", "url": "https://news.datacenterview.com/p/october-1-2026-blue-owl-plans-data-center-reit-with-6-5b-of-its-own-assets", "date": "2026-10-01", "tier": "SRC", "used_for": "Competing data center REIT"},
 {"id": "S22", "title": "W.Media: Japan Rising!", "url": "https://w.media/japan-rising/", "date": "2026-10-06", "tier": "SRC", "used_for": "Blackstone's Japan AI data center investment plan"},
 {"id": "S23", "title": "GCN: AWS sells majority stake in data centers to Blackstone in sale-leaseback REIT deal", "url": "https://gcn.com/aws-sells-majority-stake-data-centers/23512", "date": "2026-11-16", "tier": "SRC", "used_for": "Secondary account of the sale-leaseback (cross-check)"},
]

spec = {
 "company_uid": "cmp_aad787abb88334f6",
 "title": "Blackstone: a toll on the data center build, paid in fees",
 "subtitle": "BXDC's $5.0 billion AWS sale-leaseback shows how Blackstone turns hyperscalers' finished halls into fee-earning perpetual capital, while its own capital spending stays near 1% of revenues.",
 "punchline": "Blackstone profits from data centers mainly as a fee collector on other people's capital, so its edge lasts only while hyperscalers and investors keep pricing finished halls near a 7% yield; QTS's cut debt sale shows where that tolerance ends.",
 "tier": "standard",
 "as_of": "2026-12-03",
 "byline": "Faraday Intelligence",
 "thesis": "Blackstone, which its listed data center REIT calls the largest financial investor in data center and digital infrastructure assets globally, earns from the AI build mainly as a manager of other people's capital. Fee related earnings rose 17% in the first nine months of 2026 while its own capital spending stayed near 1% of revenues, but Real Estate earnings fell 9% in the third quarter. The franchise now depends on buyers accepting yields like BXDC's 7.0% sale-leaseback cap rate.",
 "logo": None,
 "tiles": [
  {"value": "$5.0 billion", "label": "Gross value of the 647 MW AWS powered shell portfolio in which BXDC agreed to buy a 75% interest, at a 7.0% initial cap rate", "cites": ["S6"]},
  {"value": "44.6%", "label": "Incremental fee related earnings margin, Q3 2026 against Q3 2025 (derived; 58.9% over nine months)", "cites": ["S1"]},
  {"value": "0.95%", "label": "Blackstone's own capital spending as a share of total revenues, first nine months of 2026 (derived)", "cites": ["S1", "S4"]},
  {"value": "-9%", "label": "Real Estate fee related earnings, Q3 2026 against Q3 2025, while Private Equity's rose 26%", "cites": ["S1"]},
 ],
 "sections": sections,
 "figures": figures,
 "take": take,
 "unit_economics": unit_economics,
 "change_view": change_view,
 "watch": watch,
 "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack defa8fc8-299b-4bb1-9de5-4ed76b0c53e8 and SEC EDGAR primary documents fetched the same day.",
}
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
