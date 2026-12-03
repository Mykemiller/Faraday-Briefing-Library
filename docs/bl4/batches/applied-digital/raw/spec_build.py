import json, sys, os
R = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(R)
vel = json.load(open(f"{R}/velocity.json"))["rows"]

def ident(value, formula, inp, src):
    return {"value": value, "formula": formula, "inputs": [{"value": inp, "source": src}]}

def dv(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}

derived = [
  # unit economics
  dv("15.0%", "(33431 + 2022) / (262638 - 26296)", ("33,431", "S2"), ("2,022", "S2"), ("262,638", "S2"), ("26,296", "S2")),
  dv("17.5%", "(37816 + 3616) / (300393 - 64216)", ("37,816", "S1"), ("3,616", "S1"), ("300,393", "S1"), ("64,216", "S1")),
  dv("4.04%", "(183518 - 176100) / 183518", ("183,518", "S2"), ("176,100", "S2")),
  dv("44.6%", "(79120 - 43861) / 79120", ("79,120", "S2"), ("43,861", "S2")),
  dv("35.3%", "13327 / 37755", ("13,327", "S2"), ("37,755", "S2")),
  dv("47.7%", "13327 * 4 / 111850", ("13,327", "S2"), ("111,850", "S2")),
  dv("12.7%", "33431 / 262638", ("33,431", "S2"), ("262,638", "S2")),
  dv("12.9%", "26.2 / 203.0", ("$26.2 million", "S3"), ("$203.0 million", "S3")),
  dv("6.1 times", "2074698 / 341875", ("2,074,698", "S1"), ("341,875", "S1")),
  dv("4.7 times", "2865765 / 611311", ("2,865,765", "S3"), ("611,311", "S3")),
  dv("1.6%", "(33.431 - 26.2) * 4 / (10805.831 - 8999.081)", ("33,431", "S2"), ("$26.2 million", "S3"), ("10,805,831", "S2"), ("8,999,081", "S2")),
  dv("2.44%", "65.8 * 4 / 10805.831", ("$65.8 million", "S1"), ("10,805,831", "S2")),
  dv("$263.2 million", "65.8 * 4", ("$65.8 million", "S1")),
  dv("$10.8 billion", "10805831 / 1000000", ("10,805,831", "S2")),
  dv("$1.8 billion", "(10805831 - 8999081) / 1000000", ("10,805,831", "S2"), ("8,999,081", "S2")),
  dv("10.8%", "5.2 / 15 / 3.2", ("5.2 billion", "S3"), ("15-year", "S1"), ("3.2 billion", "S14")),
  dv("11.1%", "5 / 15 / 3", ("5 billion", "S5"), ("15-year", "S4"), ("3 billion", "S4")),
  dv("9.6%", "5.2 / 15 / 3.2 * 0.89", ("5.2 billion", "S3"), ("15-year", "S1"), ("3.2 billion", "S14"), ("89 %", "S1")),
  dv("9.9%", "5 / 15 / 3 * 0.89", ("5 billion", "S5"), ("15-year", "S4"), ("3 billion", "S4"), ("89 %", "S1")),
  dv("$2.0 million", "5400 / 18 / 150", ("5.4 billion", "S6"), ("18-year", "S6"), ("150 MW", "S6")),
  dv("$1.67 million", "7500 / 15 / 300", ("7.5 billion", "S3"), ("15-year", "S3"), ("300 MW", "S3")),
  dv("$1.65 million", "5200 / 15 / 210", ("5.2 billion", "S3"), ("15-year", "S1"), ("210 MW", "S1")),
  dv("20%", "(5400 / 18 / 150) / (7500 / 15 / 300) - 1", ("5.4 billion", "S6"), ("18-year", "S6"), ("150 MW", "S6"), ("7.5 billion", "S3"), ("15-year", "S3"), ("300 MW", "S3")),
  dv("63.7%", "1825000 / 2865765", ("1,825,000", "S3"), ("2,865,765", "S3")),
  dv("66.8%", "(89685 + 1825000) / 2865765", ("89,685", "S3"), ("1,825,000", "S3"), ("2,865,765", "S3")),
  dv("69.9%", "183518 / 262638", ("183,518", "S2"), ("262,638", "S2")),
  dv("22.6%", "77383 / 341875", ("77,383", "S1"), ("341,875", "S1")),
  dv("67.5%", "7906845 / 11707176", ("7,906,845", "S1"), ("11,707,176", "S1")),
  dv("168.2%", "3661 / 1365 - 1", ("3,661", "S10"), ("1,365", "S10")),
  # thousands -> $ millions, text
  dv("$2,074.7 million", "2074698 / 1000", ("2,074,698", "S1")),
  dv("$2,865.8 million", "2865765 / 1000", ("2,865,765", "S3")),
  dv("$89.7 million", "89685 / 1000", ("89,685", "S3")),
  dv("$1,825.0 million", "1825000 / 1000", ("1,825,000", "S3")),
  dv("$176.1 million", "176100 / 1000", ("176,100", "S2")),
  dv("$79.1 million", "79120 / 1000", ("79,120", "S2")),
  dv("$26.3 million", "26296 / 1000", ("26,296", "S2")),
  dv("$77.4 million", "77383 / 1000", ("77,383", "S1")),
  dv("$8.0 million", "8013 / 1000", ("8,013", "S1")),
  dv("$59.4 million", "59391 / 1000", ("59,391", "S1")),
  dv("$49.5 million", "49511 / 1000", ("49,511", "S1")),
  dv("$41.5 million", "41482 / 1000", ("41,482", "S1")),
  dv("$25.4 million", "25354 / 1000", ("25,354", "S1")),
  dv("$22.9 million", "22900 / 1000", ("22,900", "S2")),
  dv("$3,661 million", "3661", ("3,661", "S10")),
  dv("$980.8 million", "980.8", ("980.8", "S11")),
  # absorption (estimates)
  dv("$26.0 million", "(79120 - 43861 - 9246) / 1000", ("79,120", "S2"), ("43,861", "S2"), ("9,246", "S2")),
  dv("32.9%", "(79120 - 43861 - 9246) / 79120", ("79,120", "S2"), ("43,861", "S2"), ("9,246", "S2")),
  dv("$59.3 million", "79120 * 0.75 / 1000", ("79,120", "S2")),
  dv("$6.2 million", "(79120 * 0.75 - 43861 - 9246) / 1000", ("79,120", "S2"), ("43,861", "S2"), ("9,246", "S2")),
  dv("10.5%", "(79120 * 0.75 - 43861 - 9246) / (79120 * 0.75)", ("79,120", "S2"), ("43,861", "S2"), ("9,246", "S2")),
  dv("$14.6 million", "(79120 - 43861 - 9246 - 22900 * 0.5) / 1000", ("79,120", "S2"), ("43,861", "S2"), ("9,246", "S2"), ("22,900", "S2")),
  dv("18.4%", "(79120 - 43861 - 9246 - 22900 * 0.5) / 79120", ("79,120", "S2"), ("43,861", "S2"), ("9,246", "S2"), ("22,900", "S2")),
]
# financials figure: bare $ millions from tables in thousands
FIN = [("FQ4 2025", "51,076", "53,076", "S3"), ("FQ1 2026", "80,934", "18,502", "S1"), ("FQ2 2026", "126,589", "31,195", "S5"),
       ("FQ3 2026", "126,637", "100,861", "S4"), ("FQ4 2026", "258,748", "110,560", "S3"), ("FQ1 2027", "341,875", "221,028", "S1")]
fin_rows = []
for p, s, n, src in FIN:
    sv = round(int(s.replace(",", "")) / 1000, 1); nv = round(int(n.replace(",", "")) / 1000, 1)
    derived.append(dv(f"{sv}", f"{s.replace(',', '')} / 1000", (s, src)))
    derived.append(dv(f"{nv}", f"{n.replace(',', '')} / 1000", (n, src)))
    fin_rows.append({"period": p, "sales": sv, "net_income": -nv})

def P(text, cites): return {"text": text, "cites": cites}

sections = [
 {"heading": "The order book",
  "kicker": "Applied Digital has signed long take-or-pay leases for more than 1.6 GW, mostly with investment-grade hyperscalers, and its newest lease is priced above the ones before it.",
  "paragraphs": [
   P("Applied Digital's demand evidence is a short list of long leases. At 31 August 2026 it had leases for about 1.41 GW of critical IT load across five campuses: Polaris Forge 1, 2 and 3 in North Dakota, Delta Forge 1 in Louisiana and Delta Forge 2 in Alabama. Those leases represented about $36 billion of contracted revenue over their initial base terms, or about $86 billion if every renewal option is exercised. In November 2026 the company added a 150 MW, 18-year lease with a tier-one investment-grade hyperscaler, worth about $5.4 billion over the base term and about $12.7 billion over a 33-year total term. Contracted base-term lease revenue now exceeds $41 billion, or about $100 billion with all renewals, across more than 1.6 GW of contracted critical IT load and 2.2 GW of grid-connected peak load.", ["S1", "S6"]),
   P("The counterparties are few. Polaris Forge 1 is leased to CoreWeave, Polaris Forge 2 to an investment-grade hyperscaler, and Delta Forge 1, Polaris Forge 3 and Delta Forge 2 to a single tier-one investment-grade hyperscaler, which signed all three, each in a different state, between March and June 2026. The two 300 MW leases at Delta Forge 1 and Polaris Forge 3 each provide about $7.5 billion of base-term revenue, and the 210 MW Delta Forge 2 lease about $5.2 billion; each runs 15 years. The first two are described as take-or-pay. The company says about 75% of its contracted base-term lease revenue is now attributable to investment-grade tenants.", ["S1", "S3", "S6"]),
   P("The newest lease matters more for price than for volume. The company says it contains improved commercial terms over its prior leases, including higher pricing. Dividing contract value by term and capacity gives about $2.0 million per megawatt-year for the November lease, against about $1.67 million for Delta Forge 1 and Polaris Forge 3 and about $1.65 million for Delta Forge 2, an implied rise of about 20%. These are estimates: contract revenue may include items other than base rent, and the newer lease starts later. Delivery is expected to begin in the first half of calendar 2028, subject to development milestones and utility arrangements.", ["S6", "S3", "S1"]),
   P("The weakest credit in the book has been reinforced rather than replaced. CoreWeave holds 400 MW at Polaris Forge 1, about $11 billion of prospective lease revenue over the term of its leases. By its fiscal third-quarter report Applied Digital had restructured those leases through a CoreWeave subsidiary whose refinanced debt received an investment-grade A3 rating, against CoreWeave Inc.'s BB rating, and CoreWeave posted a $50 million letter of credit securing one building's lease. The first 100 MW building at the campus became operational in October 2025; the second, of 150 MW, was delivered in two 75 MW phases, the second on 1 October 2026, taking live capacity at the campus to 250 MW. A third 150 MW building there is under construction.", ["S5", "S4", "S1"]),
  ]},
 {"heading": "The numbers",
  "kicker": "Revenue has risen more than sixfold in five quarters, but most of the new HPC revenue is construction billed to tenants at a thin margin, and the loss has widened as interest costs arrive.",
  "paragraphs": [
   P("Revenue for the fiscal first quarter of 2027, the three months to 31 August 2026, was $341.9 million, up 322% from a year earlier, after $258.7 million in the fiscal fourth quarter, itself up 407%. Revenue for the fiscal year to May 2026 was $611.3 million, up 167%. The net loss attributable to common stockholders from continuing operations widened to $221.0 million in the latest quarter from $18.5 million a year earlier. Interest expense rose to $77.4 million from $8.0 million, or 22.6% of revenue, and the quarter also carried $59.4 million of stock-based compensation and a $49.5 million loss on the fair value of derivatives.", ["S1", "S3"]),
   P("The HPC Hosting segment, which leases AI capacity, produced $262.6 million of the quarter's revenue: $65.8 million of base rent, $183.5 million of tenant fit-out services and $13.3 million of tenant recoveries. Fit-out services, the building of tenant-specific plant billed to the tenant, were 69.9% of segment revenue. In the quarterly report's segment table, $183.5 million of services revenue carried $176.1 million of cost, a margin of 4.04%, while $79.1 million of rental revenue earned 44.6% after rental costs. The segment as a whole earned $33.4 million of operating profit, a 12.7% margin, against 12.9% in the fiscal fourth quarter.", ["S1", "S2", "S3"]),
   P("Net operating income, the company's measure of property-level profit on base rent, was $58.8 million at an 89% margin, and adjusted EBITDA was $64.4 million. Both exclude ChronoScale, the accelerated-compute subsidiary in which Applied Digital owns about 96% and whose results remain in the GAAP figures; adjusted revenue was $300.4 million. The legacy Data Center Hosting business, which supplies energized space to bitcoin miners from a 106 MW site in Jamestown and a 180 MW site in Ellendale, North Dakota, earned $13.3 million of segment profit on $37.8 million of revenue, a 35.3% margin. Management calls it the highest return-on-assets business in the company.", ["S1", "S2", "S3"]),
   P("The quarters are not on one basis. The fiscal second-quarter release treated the cloud business as discontinued, the third-quarter release did not, and later releases exclude ChronoScale only from the non-GAAP measures. The financials figure therefore shows each quarter as printed in its own release, and the trend should be read as a direction rather than a like-for-like series.", ["S5", "S4", "S1"]),
  ]},
 {"heading": "Unit economics: a thin margin now, a lease yield later",
  "kicker": "On the latest quarter each extra dollar of HPC revenue earned about 15 cents of segment profit because pass-through fit-out dominates; the real test is the yield on build cost once only rent remains.",
  "paragraphs": [
   P("Year over year, HPC segment revenue rose from $26.3 million to $262.6 million and segment results swung from a $2.0 million loss to a $33.4 million profit, an incremental margin of 15.0% (derived). On adjusted operating income, which excludes ChronoScale and stock compensation, the increment was 17.5%. Those ratios understate the leases' economics, because fit-out revenue, recognized as each hall is fitted out for its tenant, earns almost nothing: 4.04% in the quarter, against 44.6% on rental revenue.", ["S2", "S1"]),
   P("Capital intensity is extreme while the campuses are being built. Purchases of property and equipment were $2,074.7 million in the quarter, 6.1 times revenue, and $2,865.8 million in fiscal 2026, 4.7 times revenue. HPC segment assets rose by $1.8 billion in the quarter, to $10.8 billion. Annualizing the sequential rise in HPC segment profit, from $26.2 million to $33.4 million, over that rise in assets gives an incremental pre-tax return of about 1.6% (estimate), and annualized base rent of $263.2 million equals 2.44% of HPC assets. Both are low because most of those assets are buildings not yet earning rent.", ["S1", "S2", "S3"]),
   P("The leases point to a better answer once the halls are handed over. The company describes Polaris Forge 2 as a $3 billion, 200 MW campus, leased for about $5 billion over about 15 years, and Delta Forge 2 has been reported as a $3.2 billion project for a 210 MW lease worth about $5.2 billion. Spreading contract value evenly over the term gives a revenue yield on stated project cost of about 11.1% at Polaris Forge 2 and 10.8% at Delta Forge 2, or 9.9% and 9.6% after applying the latest 89% NOI margin (estimates). Those yields assume the stated costs are complete and that contract value is mostly rent; some of it may be fit-out billed separately.", ["S4", "S5", "S14", "S3", "S1"]),
   P("Against that, the project debt is not cheap. The company issued $2.35 billion of 9.25% senior secured notes due 2030 at 97% of par, $2.15 billion of 6.750% notes due 2031 at 98% of par and $1.59 billion of 7.000% notes due 2031 at par, and its November bridge facility bears interest at SOFR plus 300 basis points. The NOI-adjusted yields of 9.6% to 9.9% sit roughly three percentage points above the 6.750% and 7.000% coupons and only slightly above the 9.25% coupon. No cost of equity is disclosed, so the spread over secured debt is as far as the evidence goes.", ["S5", "S3", "S1", "S7"]),
   P("Partners have filled most of the funding gap so far. In fiscal 2026 operating cash flow was $89.7 million against capital spending of $2,865.8 million; contributions from redeemable noncontrolling interests, partner equity at the project level, were $1,825.0 million, covering 63.7% of that spending, and the two together 66.8%. Macquarie Asset Management provides a preferred equity facility of up to $5.0 billion for the North Dakota campuses. Debt filled the rest: at 31 August 2026 the company held $3.7 billion of cash, cash equivalents and restricted cash against $6.4 billion of debt, and total liabilities were 67.5% of total assets. The quarterly report says the company expects sufficient liquidity for at least the next 12 months.", ["S3", "S5", "S1", "S2"]),
  ]},
 {"heading": "Capacity and the value chain",
  "kicker": "Applied Digital builds and runs the shell, the power train and the cooling plant; the GPUs belong to its tenants, except in the ChronoScale cloud it still controls.",
  "paragraphs": [
   P("The product is a powered, liquid-cooled building leased whole to one tenant. Applied Digital secures grid capacity, builds the shell and the electrical and cooling plant, and fits out each hall to the tenant's design; the tenant installs and operates the compute. Management has described Polaris Forge 1's first building as one of the only 100 MW direct-to-chip liquid-cooled data centers online. Live capacity at that campus reached 250 MW in October, and the company expects to deliver 300 MW of critical IT load across its North Dakota campuses by the end of calendar 2026. In November it completed base-build commissioning of the first 75 MW of an initial 150 MW building at Polaris Forge 2.", ["S4", "S1", "S15"]),
   P("Power is the scarce input, and the company is reaching beyond the grid for it. It has signed a power purchase agreement with Base Electron for capacity and energy from an approximately 1,200 MW gas-fired plant to be developed in North Dakota, a producer in which it holds about a 10% equity interest, and it has secured up to about 1 GW of potential power capacity in Finland. It is marketing an additional 1.7 GW across several states. Local acceptance is part of the asset: at Polaris Forge 1 the company says its use of excess regional grid capacity has returned more than $45 million in electricity credits to local ratepayers, and Delta Forge 2 carries a $270 million community benefits commitment in Tuscaloosa County.", ["S1", "S3", "S14"]),
   P("ChronoScale is the exception to the landlord model. The publicly traded accelerated-compute platform, about 96% owned, announced plans with Microsoft for a 50 MW AI compute deployment featuring NVIDIA GB300 NVL72 systems. Its $41.5 million of quarterly revenue is consolidated but excluded from adjusted revenue, and its operating loss of $25.4 million is added back in the non-GAAP measures, so the core business the company asks investors to judge is the landlord business alone.", ["S1"]),
  ]},
 {"heading": "The wallet: what each layer earns",
  "kicker": "",
  "paragraphs": [
   P("Applied Digital sits in the landlord layer of the AI build-out, between the hyperscalers that spend the capital and the GPU clouds that rent out compute. Its HPC segment earned $33.4 million on $262.6 million of revenue in the fiscal first quarter. CoreWeave, its largest tenant by contracted capacity, reported $3,661 million of third-quarter revenue, and Nebius $980.8 million. Applied Digital's chief executive has cited reports that annual capital spending by the largest US hyperscalers rose from about $400 billion to nearly $700 billion.", ["S1", "S10", "S11", "S4"]),
   P("The landlord's share is set by contract. At about $1.65 million to $2.0 million of contract revenue per megawatt-year (estimates), a 15-year to 18-year lease turns that spending into a long, fixed stream. What the landlord does not capture is the upside in compute pricing, which accrues to its tenants; what it cannot avoid is the construction and financing risk that sits with the builder until each hall is handed over and rent starts.", ["S6", "S3", "S1"]),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("Applied Digital is growing far faster than the established landlords because it starts from a small base. Its 322% revenue growth compares with 11% as reported, and 12% on a normalized and constant-currency basis, at Equinix, 21% at Digital Realty and 16.3% cash revenue growth in American Tower's data center business. Among the GPU clouds that rent such capacity, CoreWeave grew 168.2% (derived) and Nebius 571%. The comparison flatters Applied Digital: much of its growth is fit-out revenue that ends when construction does, and its fiscal quarter ends in August while the peers' quarters end in September.", ["S1", "S8", "S9", "S12", "S10", "S11"]),
   P("The difference in model is sharper than the difference in growth. Equinix sells retail colocation and interconnection on short, renewing contracts to thousands of customers; Applied Digital signs a handful of 15-year to 18-year leases for whole buildings with three named tenant relationships. It therefore carries far more customer concentration and far less re-leasing risk than a retail landlord, and its results will move in steps as each building is handed over.", ["S8", "S1", "S6"]),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of Applied Digital rose about tenfold through 2026, peaking in October, and market commentary briefly outweighed operating news over the summer.",
  "paragraphs": [
   P("In the evidence pack, distinct headlines about Applied Digital rose from 12 in January 2026 to 207 in October and 170 in November. Weighted by source tier, the series rose from 8.05 to 92.95 in October and 80.45 in November. Market commentary outweighed operating news from July to September, as the share price became a story in its own right; operating news regained the lead in October, at 50.00 against 37.30, and held it narrowly in November, at 38.65 against 36.70. Of 670 distinct headlines from January to November, 43 came from company releases, filings and newswires, 378 from named trade and business publishers and 249 from aggregators and stock-commentary sites.", ["S13"]),
   P("The market narrative has moved with the wider AI infrastructure trade. On 30 October 2026 a sell-off across networking and neocloud stocks took Applied Digital's shares down 8.22% to $17.82, among 17 selected stocks that all declined. Trade coverage has also framed the company around community acceptance: one headline said it is building in the only US town to say yes to data centers, and quoted its chief executive saying firms must earn the right to launch new projects as it plots expansion into Europe.", ["S16", "S17"]),
   P("On the evidence the momentum is in contracting more than in operations. Leased capacity rose from 600 MW at the fiscal second quarter to more than 1.6 GW by November, while live capacity at the first campus reached 250 MW. The next year tests conversion: financing, building and handing over capacity on schedule, with the project financings the company expects in early calendar 2027 as the first markers.", ["S5", "S6", "S1"]),
  ]},
]

figures = [
 {"type": "agreements_timeline", "title": "Leases and financings, as reported",
  "caption": "Each row is dated to the month the lease or financing was signed where the filings give it, otherwise to the month of the filing that reports it. Contract values are approximate base-term amounts as disclosed.",
  "rows": [
   {"who": "Investment-grade hyperscaler: Polaris Forge 2, 200 MW", "date": "2025-10", "value": "~$5 billion over about 15 years", "note": "Campus described as a $3 billion, 200 MW project", "start": None, "end": None, "kind": "contract"},
   {"who": "CoreWeave: Polaris Forge 1, 400 MW", "date": "2026-01", "value": "~$11 billion of prospective lease revenue", "note": "Leases later restructured through a CoreWeave subsidiary; $50 million letter of credit", "start": None, "end": None, "kind": "contract"},
   {"who": "9.25% senior secured notes due 2030", "date": "2026-01", "value": "$2.35 billion", "note": "Issued at 97% of par", "start": None, "end": None, "kind": "capex"},
   {"who": "Tier-one hyperscaler: Delta Forge 1, 300 MW", "date": "2026-07", "value": "~$7.5 billion base term", "note": "15-year take-or-pay; Boyce, Louisiana", "start": None, "end": None, "kind": "contract"},
   {"who": "Tier-one hyperscaler: Polaris Forge 3, 300 MW", "date": "2026-07", "value": "~$7.5 billion base term", "note": "15-year take-or-pay; North Dakota", "start": None, "end": None, "kind": "contract"},
   {"who": "6.750% senior secured notes due 2031", "date": "2026-07", "value": "$2.15 billion", "note": "Issued at 98% of par", "start": None, "end": None, "kind": "capex"},
   {"who": "Tier-one hyperscaler: Delta Forge 2, 210 MW", "date": "2026-06", "value": "~$5.2 billion base term", "note": "15-year lease; Alabama", "start": None, "end": None, "kind": "contract"},
   {"who": "7.000% senior secured notes due 2031", "date": "2026-10", "value": "$1.59 billion", "note": "Issued at par; funds the third 150 MW building at Polaris Forge 1", "start": None, "end": None, "kind": "capex"},
   {"who": "Tier-one investment-grade hyperscaler: new lease, 150 MW", "date": "2026-11", "value": "~$5.4 billion base term; ~$12.7 billion with renewals", "note": "18-year term; delivery expected from the first half of calendar 2028", "start": None, "end": None, "kind": "contract"},
   {"who": "Senior secured bridge facility", "date": "2026-11", "value": "$300 million", "note": "364-day delayed draw term loan at SOFR plus 300 basis points", "start": None, "end": None, "kind": "capex"},
  ], "cites": ["S1", "S3", "S4", "S5", "S6", "S7"]},
 {"type": "financials", "title": "Applied Digital revenue and net loss, by fiscal quarter",
  "caption": "$ millions, GAAP, as printed in each quarter's results release; the net figure is the net loss attributable to common stockholders from continuing operations. The fiscal year ends 31 May. Bases differ between releases: the fiscal second quarter of 2026 treated the cloud business as discontinued and later releases do not.",
  "labels": {"series": {"sales": "Revenue", "net_income": "Net loss attributable, continuing"}, "margin": "net margin"},
  "rows": fin_rows, "cites": ["S1", "S3", "S4", "S5"]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the unit economics bridge",
  "caption": "Left: HPC segment margins in the fiscal first quarter of 2027, by revenue type, and the year-over-year increment. Centre: fiscal 2026 capital spending against operating cash flow and partner equity. Right: HPC segment profit under three stress cases (estimates).",
  "method": "Segment revenue, costs and profit from the 10-Q segment table for the quarter to 31 August 2026. Capital spending is purchases of property and equipment and other assets; funding is net cash from operating activities plus redeemable noncontrolling interest contributions, fiscal 2026. Stress cases start from rental revenue alone (fit-out ended), then cut rent by 25% with costs fixed, or deduct half of the segment's disclosed depreciation again.",
  "labels": {"funding": "Operating cash flow plus partner equity", "series": {"sales": "HPC revenue", "net_income": "HPC segment profit"}, "margin": "segment margin",
             "capital_head": "Capital: fiscal 2026 capex vs funding", "absorption_head": "Absorption: HPC segment profit"},
  "rows": [
   {"panel": "margin", "label": "Fit-out services", "value": "4.04%", "kind": "derived"},
   {"panel": "margin", "label": "Rental revenue", "value": "44.6%", "kind": "derived"},
   {"panel": "margin", "label": "HPC segment, blended", "value": "12.7%", "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "15.0%", "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Capital spending, fiscal 2026", "value": "$2,865.8 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Operating cash flow, fiscal 2026", "value": "$89.7 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Redeemable noncontrolling interest contributions, fiscal 2026", "value": "$1,825.0 million", "kind": "reported"},
   {"panel": "absorption", "label": "FQ1 2027, actual", "sales": "$262.6 million", "net_income": "$33.4 million", "margin": "12.7%", "kind": "reported"},
  ], "cites": ["S1", "S2", "S3"]},
 {"type": "where_they_play", "title": "Where Applied Digital plays on a data center campus",
  "caption": "Applied Digital owns the land, power, shell and cooling plant and leases whole buildings; tenants own and run the compute, except in its ChronoScale subsidiary.",
  "rows": [
   {"area": "power_train", "role": "plays", "label": "Grid capacity and power supply", "note": "2.2 GW of grid-connected peak load; a 1,200 MW gas plant PPA with Base Electron; up to about 1 GW of potential capacity in Finland."},
   {"area": "building_shell", "role": "plays", "label": "AI Factory campuses", "note": "Five leased campuses in North Dakota, Louisiana and Alabama; more than 1.6 GW contracted."},
   {"area": "cooling", "role": "plays", "label": "Direct-to-chip liquid cooling", "note": "Polaris Forge 1's first building is a 100 MW direct-to-chip liquid-cooled facility."},
   {"area": "rack_row", "role": "plays", "label": "Bitcoin-mining hosting", "note": "106 MW in Jamestown and 180 MW in Ellendale, North Dakota, operating at full capacity."},
   {"area": "compute", "role": "adjacent", "label": "Tenant GPUs and ChronoScale", "note": "Tenants install the compute; ChronoScale, about 96% owned, plans a 50 MW deployment with Microsoft."},
  ], "cites": ["S1", "S3", "S4", "S6"]},
 {"type": "profit_pool", "title": "Where the AI campus profit sits, and what long leases change",
  "caption": "Latest reported quarter, USD. Applied Digital's quarter is its fiscal first quarter to 31 August 2026; CoreWeave's and Nebius's are calendar third quarters. Per-megawatt figures are Faraday estimates from contract value, term and capacity. In this briefing the passive layer is the landlord's leased campus and active/system is the GPU cloud renting it.",
  "method": "Segment profit from the 10-Q; peer revenue from each company's release. Contract revenue per megawatt-year is base-term contract value divided by term and leased capacity.",
  "labels": {"layers": {"passive": "Leased AI campuses (landlord)", "active_system": "GPU clouds (tenants)", "compute": "Hyperscaler capital spending"}, "shift": "Long-term hyperscale leases"},
  "rows": [
   {"layer": "passive", "item": "Applied Digital HPC segment profit, quarter", "value": "$33.4 million", "unit": "USD", "kind": "reported", "cpo_effect": "Long take-or-pay leases fix the landlord's share; fit-out is passed through at a 4.04% margin"},
   {"layer": "passive", "item": "Applied Digital Data Center Hosting segment profit, quarter", "value": "$13.3 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "passive", "item": "Contract revenue per MW-year, November 2026 lease", "value": "$2.0 million (est.)", "unit": "USD per MW-year", "kind": "estimate", "cpo_effect": "The newest lease carries higher pricing"},
   {"layer": "passive", "item": "Contract revenue per MW-year, Delta Forge 1 and Polaris Forge 3", "value": "$1.67 million (est.)", "unit": "USD per MW-year", "kind": "estimate", "cpo_effect": ""},
   {"layer": "active_system", "item": "CoreWeave, quarter revenue", "value": "$3,661 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Nebius, quarter revenue", "value": "$980.8 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "Largest US hyperscalers, annual capital spending", "value": "nearly $700 billion (company est., citing reports)", "unit": "USD", "kind": "company_estimate", "cpo_effect": ""},
   {"layer": "passive", "item": "Equity return per megawatt", "value": "Not sized: no source gives all-in build cost per megawatt or the cost of equity", "unit": "USD per MW", "kind": "unsized", "cpo_effect": ""},
  ], "cites": ["S1", "S2", "S3", "S4", "S6", "S10", "S11"]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year revenue growth in reporting currency. Layers: passive here means data center developers and landlords; active/system means GPU clouds that rent such capacity. Fiscal periods differ, so the comparison is not like for like.",
  "method": "Organic or constant-currency growth where given; Equinix uses its normalized and constant currency rate. American Tower's is Data Centers cash revenue growth. CoreWeave's growth is derived from its revenue table.",
  "labels": {"layers": {"passive": "Data center developers and landlords", "active_system": "GPU clouds: tenants and rivals"}},
  "rows": [
   {"company": "Applied Digital", "segment": "Company, fiscal Q1 2027", "layer": "passive", "currency": "USD", "growth": 322, "growth_basis": "reported", "revenue": "$341.9 million", "note": "Includes tenant fit-out revenue"},
   {"company": "Equinix", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 12, "growth_basis": "organic", "revenue": "$2.571 billion", "note": "Normalized and constant currency; 11% as reported"},
   {"company": "Digital Realty", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 21, "growth_basis": "reported", "revenue": "$1.9 billion"},
   {"company": "American Tower", "segment": "Data Centers", "layer": "passive", "currency": "USD", "growth": 16.3, "growth_basis": "reported", "note": "Cash revenue growth"},
   {"company": "CoreWeave", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 168.2, "growth_basis": "reported", "revenue": "$3,661 million", "note": "Derived from the revenue table"},
   {"company": "Nebius", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 571, "growth_basis": "reported", "revenue": "$980.8 million"},
  ], "cites": ["S1", "S8", "S9", "S10", "S11", "S12"]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.",
  "rows": [{"month": r["month"], "raw": r["raw"], "weighted": r["weighted"], "by_theme": {"operating": r["operating"], "market": r["market"], "other": r["other"]}} for r in vel],
  "cites": ["S13"]},
]

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental HPC segment margin, fiscal Q1 2027 against fiscal Q1 2026", "value": "15.0%", "kind": "derived", "formula": "(33,431 + 2,022) / (262,638 - 26,296)", "cites": ["S2"]},
  {"key": "incremental_margin", "label": "Incremental adjusted operating margin, same quarters", "value": "17.5%", "kind": "derived", "formula": "(37,816 + 3,616) / (300,393 - 64,216)", "cites": ["S1"]},
  {"key": "other", "label": "Fit-out services margin, HPC segment, fiscal Q1 2027", "value": "4.04%", "kind": "derived", "formula": "(183,518 - 176,100) / 183,518", "cites": ["S2"]},
  {"key": "other", "label": "Rental revenue margin after rental costs, HPC segment, fiscal Q1 2027", "value": "44.6%", "kind": "derived", "formula": "(79,120 - 43,861) / 79,120", "cites": ["S2"]},
  {"key": "capex_to_sales", "label": "Capital spending to revenue, fiscal Q1 2027", "value": "6.1 times", "kind": "derived", "formula": "2,074,698 / 341,875", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Capital spending to revenue, fiscal 2026", "value": "4.7 times", "kind": "derived", "formula": "2,865,765 / 611,311", "cites": ["S3"]},
  {"key": "incremental_roic", "label": "Incremental pre-tax return on HPC assets, fiscal Q1 2027, annualized", "value": "1.6%", "kind": "estimate", "formula": "(33.431 - 26.2) x 4 / (10,805.831 - 8,999.081), $ millions; most new assets are not yet earning rent", "cites": ["S2", "S3"]},
  {"key": "incremental_roic", "label": "Revenue yield on stated project cost, Polaris Forge 2 and Delta Forge 2", "value": "11.1% and 10.8%", "kind": "estimate", "formula": "contract value / term / stated cost: 5 / 15 / 3 and 5.2 / 15 / 3.2; 9.9% and 9.6% after the 89% NOI margin", "cites": ["S4", "S5", "S14", "S3", "S1"]},
  {"key": "other", "label": "Annualized base rent over HPC segment assets, fiscal Q1 2027", "value": "2.44%", "kind": "derived", "formula": "65.8 x 4 / 10,805.831, $ millions", "cites": ["S1", "S2"]},
  {"key": "customer_funding", "label": "Partner equity share of fiscal 2026 capital spending", "value": "63.7%", "kind": "derived", "formula": "1,825,000 / 2,865,765; redeemable noncontrolling interest contributions over purchases of property and equipment", "cites": ["S3"]},
  {"key": "other", "label": "Data Center Hosting segment return on segment assets, annualized", "value": "47.7%", "kind": "derived", "formula": "13,327 x 4 / 111,850", "cites": ["S2"]},
 ],
 "absorption": [
  {"scenario": "Fit-out ends, rent only: rental revenue less rental costs and segment overhead, FQ1 2027 basis", "sales": "$79.1 million", "net_income": "$26.0 million", "margin": "32.9% (est.)", "kind": "estimate"},
  {"scenario": "Rent only, rent -25% with costs held fixed", "sales": "$59.3 million", "net_income": "$6.2 million", "margin": "10.5% (est.)", "kind": "estimate"},
  {"scenario": "Rent only, half the segment's depreciation deducted again", "sales": "$79.1 million", "net_income": "$14.6 million", "margin": "18.4% (est.)", "kind": "estimate"},
 ],
 "verdict": "On the evidence, the lease book can create value but has not yet done so in cash. The latest incremental margin is 15.0% only because fit-out is passed through at 4.04%; rental revenue earns 44.6%, and stated project costs imply revenue yields of about 10.8% to 11.1%, or 9.6% to 9.9% at the NOI margin (estimates). The latter sit roughly three points above the 6.750% and 7.000% notes, while capital spending runs at 6.1 times revenue. No cost of equity is disclosed, so we make no accretion claim. The proof would be rent rising as buildings open, with net operating income growing faster than interest expense.",
 "cites": ["S1", "S2", "S3", "S4", "S5", "S14"],
}

take = {
 "position": "We think Applied Digital has won the hard part, long leases with investment-grade tenants at rising prices, but has not yet shown the economics: on our estimates the leases yield about 10.8% to 11.1% of stated build cost, a thin spread over 6.750% to 9.25% secured debt that delays or cost overruns could erase.",
 "basis": "Leases for about 1.41 GW and more than $41 billion of base-term revenue; HPC segment margin of 12.7% with fit-out at 4.04%; capital spending at 6.1 times quarterly revenue; $6.4 billion of debt against $3.7 billion of cash. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Applied Digital's newest lease carries what it calls higher pricing, about $2.0 million of contract revenue per megawatt-year against about $1.67 million on its earlier 15-year leases (estimates), so earlier terms are unlikely to be repeated. Its CoreWeave restructuring, backed by a $50 million letter of credit, shows it will ask weaker tenants for credit support.", "cites": ["S6", "S3", "S4"]},
  {"persona": "institutional_investors", "implication": "Track net operating income, $58.8 million in the fiscal first quarter at an 89% margin on base rent, against interest expense of $77.4 million and $6.4 billion of debt. Management targets $1 billion of NOI within five years; reaching it needs most of the 1.41 GW in service and financed at close to the 6.750% and 7.000% coupons.", "cites": ["S1", "S4", "S3"]},
  {"persona": "competing_vendors", "implication": "Rival developers face a builder that signed three campuses with one tier-one hyperscaler in three states in roughly four months and is marketing an additional 1.7 GW. Its edge is power: 2.2 GW of grid-connected peak load in hand and a 1,200 MW gas plant agreement in North Dakota, where few rivals have sites.", "cites": ["S3", "S6", "S1"]},
 ],
}

watch = [
 {"when": "End of calendar 2026", "date": "2026-12-31", "estimated": False, "trigger": "Whether delivered critical IT load across the North Dakota campuses reaches the 300 MW the company expects by year end.", "cites": ["S1"]},
 {"when": "Early January 2027, fiscal second-quarter results", "date": "2027-01-07", "estimated": True, "trigger": "Whether base rent rises from $65.8 million as Polaris Forge 1's second building earns a full quarter, and whether net operating income keeps its 89% margin.", "cites": ["S1"]},
 {"when": "First quarter of calendar 2027, project financing", "date": "2027-03-31", "estimated": True, "trigger": "Project financing the company expects for Delta Forge 1 and Polaris Forge 3, with Delta Forge 2 to follow in the second quarter; the coupon will set the spread over the lease yields.", "cites": ["S6"]},
 {"when": "Late 2027, bridge maturity", "date": "2027-11-22", "estimated": True, "trigger": "The 364-day maturity of the $300 million bridge facility, whose draws depend on state commission approval of electrical rates.", "cites": ["S7"]},
 {"when": "First half of calendar 2028, delivery of the newest lease", "date": "2028-06-30", "estimated": True, "trigger": "Whether delivery of the 150 MW, 18-year lease begins on schedule, subject to development milestones and utility arrangements.", "cites": ["S6"]},
]

change_view = [
 {"title": "Fit-out revenue fades before rent arrives", "text": "If construction finishes faster than new rent starts, reported HPC revenue would fall sharply. Our estimate on the latest quarter: with fit-out gone, segment revenue would be $79.1 million and segment profit about $26.0 million, a higher 32.9% margin on far lower revenue, while interest expense of $77.4 million a quarter keeps running."},
 {"title": "A tenant weakens or rents reset", "text": "Concentration cuts both ways. If rent on the rental base fell 25% with costs held fixed, our estimate is that HPC segment profit would drop to about $6.2 million on $59.3 million of revenue, a 10.5% margin, which would not cover the company's interest bill."},
 {"title": "Depreciation and financing costs arrive first", "text": "New buildings depreciate from the day they open. Deducting half of the segment's $22.9 million of quarterly depreciation again would cut rent-only segment profit to about $14.6 million (estimate), and any project financing priced near the 9.25% coupon rather than 6.750% would close most of the spread over the lease yields."},
]

sources = [
 {"id": "S1", "title": "Applied Digital fiscal first quarter 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1144879/000114487926000057/apldq127earningsrelease.htm", "date": "2026-10-07", "tier": "VRF", "used_for": "Fiscal Q1 2027 results, leases, capacity, financing, ChronoScale, statements of operations and cash flows, non-GAAP reconciliations"},
 {"id": "S2", "title": "Applied Digital quarterly report on Form 10-Q for the quarter ended 31 August 2026", "url": "https://www.sec.gov/Archives/edgar/data/1144879/000114487926000059/apld-20260831.htm", "date": "2026-10-08", "tier": "VRF", "used_for": "Segment revenue, costs, profit, depreciation and assets; liquidity and financing"},
 {"id": "S3", "title": "Applied Digital fiscal fourth quarter and fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1144879/000114487926000044/apldq426earningsreleaseasf.htm", "date": "2026-07-27", "tier": "VRF", "used_for": "Delta Forge 1, Polaris Forge 3 and Delta Forge 2 leases; fiscal 2026 results and cash flows; 6.750% notes"},
 {"id": "S4", "title": "Applied Digital fiscal third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1144879/000114487926000029/apldq326earningsrelease.htm", "date": "2026-04-08", "tier": "VRF", "used_for": "Polaris Forge 2 cost and lease, CoreWeave credit enhancement, NOI goal, hyperscaler capital spending comment"},
 {"id": "S5", "title": "Applied Digital fiscal second quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1144879/000114487926000002/apldq226earningsrelease.htm", "date": "2026-01-07", "tier": "VRF", "used_for": "CoreWeave and Polaris Forge 2 leases, 9.25% notes, Macquarie preferred equity facility"},
 {"id": "S6", "title": "Applied Digital announces new 150 MW, 18-year lease (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1144879/000149315226054002/ex99-1.htm", "date": "2026-11-23", "tier": "VRF", "used_for": "Newest lease terms, contracted base-term revenue, contracted and grid-connected capacity, planned project financings"},
 {"id": "S7", "title": "Applied Digital announces $300 million senior secured bridge facility (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/1144879/000149315226054002/ex99-2.htm", "date": "2026-11-23", "tier": "VRF", "used_for": "Bridge facility size, maturity, pricing and draw conditions"},
]
eqx = json.load(open(f"{D}/../equinix/spec.json"))
neb = json.load(open(f"{D}/../nebius/spec.json"))
def src_from(spec, sid):
    return next(s for s in spec["sources"] if s["id"] == sid)
for new_id, spec, sid, used in [("S8", eqx, "S1", "Equinix revenue growth and model"), ("S9", eqx, "S7", "Digital Realty revenue growth"),
                                ("S10", eqx, "S10", "CoreWeave revenue"), ("S11", neb, "S1", "Nebius revenue growth"), ("S12", eqx, "S6", "American Tower Data Centers growth")]:
    s = dict(src_from(spec, sid)); s["id"] = new_id; s["used_for"] = used; sources.append(s)
sources += [
 {"id": "S13", "title": "Faraday evidence pack for Applied Digital, signal velocity computation", "url": "faraday:evidence-pack/22a8f5d3-93ff-40e9-9b4d-9691bcc4c5de", "date": "2026-12-03", "tier": "VRF", "used_for": "Signal velocity figure and market dynamics"},
 {"id": "S14", "title": "DCD: Applied Digital reveals $3.2bn Delta Forge 2 AI data center will be built in Alabama", "url": "https://www.datacenterdynamics.com/en/news/applied-digital-reveals-32bn-delta-forge-2-ai-data-center-will-be-built-in-alabama/", "date": "2026-09-25", "tier": "SRC", "used_for": "Delta Forge 2 project cost, location and community benefits"},
 {"id": "S15", "title": "W.Media: Applied Digital completes 75 MW commissioning at Polaris Forge 2", "url": "https://w.media/applied-digital-completes-75-mw-commissioning-at-polaris-forge-2/", "date": "2026-11-25", "tier": "SRC", "used_for": "Polaris Forge 2 commissioning"},
 {"id": "S16", "title": "Converge Digest: AI infrastructure stocks, networking and neocloud sell-off", "url": "https://convergedigest.com/ai-infrastructure-stocks-networking-neocloud-selloff-october-30-2026/", "date": "2026-10-30", "tier": "SRC", "used_for": "Share-price move in the sector sell-off"},
 {"id": "S17", "title": "DCD: Applied Digital is building in the only US town to say yes to data centers", "url": "https://www.datacenterdynamics.com/en/analysis/data-center-harwood-north-dakota-applied-digital-us-midterm-elections/", "date": "2026-11-10", "tier": "SRC", "used_for": "Community-acceptance framing (headline and standfirst)"},
]

spec = {
 "company_uid": "cmp_dd683466625f4131",
 "title": "Applied Digital: the bitcoin host that became an AI landlord",
 "subtitle": "Leases for more than 1.6 GW and over $41 billion of base-term revenue, built with secured notes, partner equity and a bridge loan while the halls go up.",
 "punchline": "Applied Digital has sold the capacity; what it has not yet shown is that it can build and finance more than 1.6 GW cheaply enough for long leases to earn well above their debt costs.",
 "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": "Applied Digital has turned from a host for bitcoin miners into a landlord for AI. It holds leases for more than 1.6 GW and over $41 billion of base-term revenue, about 75% from investment-grade tenants, and its newest lease is priced higher. But fit-out pass-through holds the HPC segment margin near 13%, capital spending runs at six times revenue, and stated project costs imply operating yields only about three points above its cheapest secured debt.",
 "logo": None,
 "tiles": [
  {"value": "$41 billion", "label": "Contracted base-term lease revenue after the November 2026 lease; about $100 billion with all renewal options", "cites": ["S6"]},
  {"value": "$341.9 million", "label": "Fiscal first-quarter 2027 revenue, the quarter to August 2026, up 322% year over year", "cites": ["S1"]},
  {"value": "15.0%", "label": "Incremental HPC segment margin, fiscal Q1 2027 against a year earlier (derived); fit-out services earned 4.04%", "cites": ["S2"]},
  {"value": "6.1 times", "label": "Capital spending to revenue in fiscal Q1 2027 (derived: $2,074.7 million of purchases over $341.9 million of revenue)", "cites": ["S1"]},
 ],
 "sections": sections, "figures": figures, "take": take, "unit_economics": unit_economics,
 "change_view": change_view, "watch": watch, "sources": sources, "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack 22a8f5d3-93ff-40e9-9b4d-9691bcc4c5de and SEC EDGAR primary documents fetched the same day.",
}
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    spec["logo"] = json.load(open(sys.argv[1]))
json.dump(spec, open(f"{D}/spec.json", "w"), indent=1, ensure_ascii=False)
print("written", len(derived), "derived")
