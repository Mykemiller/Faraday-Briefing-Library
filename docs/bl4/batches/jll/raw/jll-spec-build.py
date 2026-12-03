import json, sys
d = sys.argv[1]
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
P = lambda text, *cites: {"text": text, "cites": list(cites)}

derived = []
_seen = set()
def _add(value, formula, inputs):
    if value in _seen: return
    _seen.add(value)
    derived.append({"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]})

def M(x, src):
    """Restate a bare table figure (in millions) in scaled form, e.g. M('7,281.2','S1') -> '$7,281.2 million'."""
    v = f"${x} million"
    _add(v, x.replace(",", ""), [(x, src)])
    return v

def D(value, formula, inputs):
    _add(value, formula, inputs)
    return value

# ---- derived computations (all inputs verbatim in the named source)
LA_INC_Q3 = D("32.1%", "(189.5 - 125.4) / (941.8 - 741.9)", [("189.5", "S1"), ("125.4", "S1"), ("941.8", "S1"), ("741.9", "S1")])
LA_INC_9M = D("28.4%", "(450.2 - 319.3) / (2465.0 - 2004.8)", [("450.2", "S1"), ("319.3", "S1"), ("2,465.0", "S1"), ("2,004.8", "S1")])
CMS_INC_9M = D("42.2%", "(262.3 - 125.3) / (1892.2 - 1567.7)", [("262.3", "S1"), ("125.3", "S1"), ("1,892.2", "S1"), ("1,567.7", "S1")])
REMS_INC_9M = D("2.56%", "(187.9 - 154.3) / (15931.5 - 14617.4)", [("187.9", "S1"), ("154.3", "S1"), ("15,931.5", "S1"), ("14,617.4", "S1")])
CO_INC_9M = D("14.1%", "(886.5 - 591.1) / (20595.6 - 18506.9)", [("886.5", "S1"), ("591.1", "S1"), ("20,595.6", "S1"), ("18,506.9", "S1")])
LA_M_Q3 = D("20.1%", "189.5 / 941.8", [("189.5", "S1"), ("941.8", "S1")])
LA_M_Q3_25 = D("16.9%", "125.4 / 741.9", [("125.4", "S1"), ("741.9", "S1")])
LA_M_9M = D("18.3%", "450.2 / 2465.0", [("450.2", "S1"), ("2,465.0", "S1")])
LA_M_9M_25 = D("15.9%", "319.3 / 2004.8", [("319.3", "S1"), ("2,004.8", "S1")])
LA_ADD_REV = D("$199.9 million", "941.8 - 741.9", [("941.8", "S1"), ("741.9", "S1")])
LA_ADD_OI = D("$64.1 million", "189.5 - 125.4", [("189.5", "S1"), ("125.4", "S1")])
LA_ADD_REV_9M = D("$460.2 million", "2465.0 - 2004.8", [("2,465.0", "S1"), ("2,004.8", "S1")])
ADV_SHARE_OI = D("76.7%", "(189.5 + 128.8) / (189.5 + 128.8 + 81.3 + 15.5)", [("189.5", "S1"), ("128.8", "S1"), ("81.3", "S1"), ("15.5", "S1")])
ADV_SHARE_REV = D("23.1%", "(941.8 + 736.8) / 7281.2", [("941.8", "S1"), ("736.8", "S1"), ("7,281.2", "S1")])
REMS_FEE = D("$814.4 million", "5497.4 - 4683.0", [("5,497.4", "S1"), ("4,683.0", "S1")])
REMS_FEE_M = D("10.0%", "81.3 / (5497.4 - 4683.0)", [("81.3", "S1"), ("5,497.4", "S1"), ("4,683.0", "S1")])
CAPEX_FY25 = D("0.83%", "215.6 / 26115.6", [("215.6", "S4"), ("26,115.6", "S4")])
CAPEX_9M = D("0.82%", "168.6 / 20595.6", [("168.6", "S1"), ("20,595.6", "S1")])
NOPAT_ADD = D("$187.3 million", "1098.0 * (1 - 0.193) - 868.1 * (1 - 0.195)", [("1,098.0", "S4"), ("868.1", "S4"), ("19.3%", "S4"), ("19.5%", "S4")])
IC_ADD = D("$231.5 million", "(7623.0 + 304.2) - (6895.1 + 800.6)", [("7,623.0", "S4"), ("304.2", "S4"), ("6,895.1", "S4"), ("800.6", "S4")])
ROIC = D("80.9%", "(1098.0 * (1 - 0.193) - 868.1 * (1 - 0.195)) / ((7623.0 + 304.2) - (6895.1 + 800.6))", [("1,098.0", "S4"), ("868.1", "S4"), ("19.3%", "S4"), ("19.5%", "S4"), ("7,623.0", "S4"), ("304.2", "S4"), ("6,895.1", "S4"), ("800.6", "S4")])
GCC_SHARE = D("66.1%", "13614.1 / 20595.6", [("13,614.1", "S1"), ("20,595.6", "S1")])
# absorption (Leasing Advisory, first nine months of 2026)
A1_S = D("$2,218.5 million", "2465.0 * 0.9", [("2,465.0", "S1")])
A1_N = D("$380.1 million", "450.2 - 2465.0 * 0.1 * ((450.2 - 319.3) / (2465.0 - 2004.8))", [("450.2", "S1"), ("319.3", "S1"), ("2,465.0", "S1"), ("2,004.8", "S1")])
A1_M = D("17.1%", "(450.2 - 2465.0 * 0.1 * ((450.2 - 319.3) / (2465.0 - 2004.8))) / (2465.0 * 0.9)", [("450.2", "S1"), ("319.3", "S1"), ("2,465.0", "S1"), ("2,004.8", "S1")])
A2_S = D("$1,972.0 million", "2465.0 * 0.8", [("2,465.0", "S1")])
A2_N = D("$310.0 million", "450.2 - 2465.0 * 0.2 * ((450.2 - 319.3) / (2465.0 - 2004.8))", [("450.2", "S1"), ("319.3", "S1"), ("2,465.0", "S1"), ("2,004.8", "S1")])
A2_M = D("15.7%", "(450.2 - 2465.0 * 0.2 * ((450.2 - 319.3) / (2465.0 - 2004.8))) / (2465.0 * 0.8)", [("450.2", "S1"), ("319.3", "S1"), ("2,465.0", "S1"), ("2,004.8", "S1")])
A3_N = D("$392.6 million", "2465.0 * (319.3 / 2004.8)", [("2,465.0", "S1"), ("319.3", "S1"), ("2,004.8", "S1")])

title = "JLL: the data center boom runs through the leasing desk"
subtitle = ("The largest listed real estate services firm after CBRE earns most of its profit from advisory work that AI "
            "demand is accelerating; its data center research is widely cited, but it is not where its revenue comes from.")
subtitle = ("JLL earns most of its profit from leasing and capital markets advice that AI demand is accelerating; its widely cited "
            "data center research describes the market, not its own results.")

thesis = ("JLL earns from the AI build-out mainly as a broker and adviser, not as a builder. In the third quarter of 2026 Leasing "
          f"Advisory revenue rose 27% to {M('941.8','S1')}, led by U.S. industrial, office and data center demand, and the segment kept "
          f"{LA_INC_Q3} of each added dollar as operating income. Its two advisory segments earned {ADV_SHARE_OI} of segment operating income on "
          f"{ADV_SHARE_REV} of revenue. That makes JLL a high-margin, low-capital but cyclical way to follow data center demand.")

punchline = (f"Data center leasing is lifting JLL's most profitable line: Leasing Advisory turned {LA_INC_Q3} of its added third-quarter "
             "revenue into operating income, so scarce capacity now shows up directly in JLL's earnings.")

tiles = [
 {"value": M("941.8", "S1"), "label": f"Leasing Advisory revenue in the third quarter of 2026, up 27% from {M('741.9','S1')}; U.S. growth led by industrial, office and data centers", "cites": ["S1"]},
 {"value": LA_INC_Q3, "label": f"Leasing Advisory incremental operating margin, third quarter of 2026 against a year earlier (derived: {LA_ADD_OI} of added operating income on {LA_ADD_REV} of added revenue)", "cites": ["S1"]},
 {"value": ADV_SHARE_OI, "label": f"Share of third-quarter segment operating income earned by Leasing Advisory and Capital Markets Services, on {ADV_SHARE_REV} of revenue (derived)", "cites": ["S1"]},
 {"value": "25 GW", "label": "JLL Research, not JLL results: North America data center absorption in the first half of 2026, double a year earlier, with vacancy at 1%", "cites": ["S7"]},
]

sections = [
 {"heading": "The demand evidence",
  "kicker": "Data centers are one of the asset classes lifting JLL's leasing business, though JLL does not report them as a separate line.",
  "paragraphs": [
   P("JLL does not disclose a data center revenue line, so the evidence lies in how it describes its fastest-growing segment. "
     f"In the third quarter of 2026 Leasing Advisory revenue rose 27% to {M('941.8','S1')} from {M('741.9','S1')}. JLL attributes the rise to accelerated momentum in the U.S., "
     "most notably in the industrial, office and data center asset classes; U.S. leasing revenue was up 39%, and a meaningful uptick in average deal size drove broad-based growth. "
     "In the second quarter the segment grew 24% in local currency, with increased momentum in office, industrial and data centers globally, most notably in the U.S.", "S1", "S2"),
   P(f"Capital Markets Services, which arranges property sales, debt and equity, grew 20% in dollars to {M('736.8','S1')}, with investment sales, debt and equity advisory up 23%. "
     "JLL calls that growth broad-based and diversified across sectors and does not separate data centers out. "
     f"Real Estate Management Services, the outsourcing business that runs buildings and projects for corporate occupiers, grew 9% to {M('5,497.4','S1')}, "
     "led by Workplace Management, up 10%, and Project Management, up 14%.", "S1"),
   P("JLL is also buying depth in the sector. On 29 October 2026 it completed the purchase of VIPA Digital, a London data centre consultancy whose specialists have delivered "
     "over 200 data centre projects across 31 countries. JLL says VIPA's upstream advice creates natural pull-through to its Capital Markets, Project & Development Services "
     "and Facilities Management platforms, and that the deal follows its 2024 purchase of SKAE Power Solutions, a New York provider of data centre technical and project management services. "
     "No price was disclosed. Separately, CoStar reported in August that JLL had been picked to market a national data center portfolio owned by Mapletree.", "S8", "S14"),
  ]},
 {"heading": "The numbers",
  "kicker": "Revenue grew 12%, and profit grew far faster, because the growth came from JLL's highest-margin lines.",
  "paragraphs": [
   P(f"Third-quarter revenue was {M('7,281.2','S1')}, up 12% from {M('6,510.4','S1')}. Net income attributable to common shareholders rose 44% to {M('319.8','S1')}, "
     f"diluted earnings per share rose 49% to $6.85 and Adjusted EBITDA rose 33% to {M('460.2','S1')}. For the first nine months revenue was {M('20,595.6','S1')} "
     f"against {M('18,506.9','S1')}, and operating income was {M('886.5','S1')} against {M('591.1','S1')}.", "S1"),
   P(f"The profit growth came from the advisory segments. Leasing Advisory segment operating income rose to {M('189.5','S1')} from {M('125.4','S1')}, and Capital Markets Services "
     f"to {M('128.8','S1')} from {M('78.2','S1')}. Real Estate Management Services rose to {M('81.3','S1')} from {M('67.5','S1')}, while Investment Management fell to "
     f"{M('15.5','S1')} from {M('20.8','S1')}. JLL says higher Adjusted EBITDA and margin were primarily driven by Leasing Advisory and Capital Markets Services, "
     "with incremental profit contributions from Real Estate Management Services and enhanced platform leverage.", "S1"),
   P(f"The base year was already strong: 2025 revenue was {M('26,115.6','S4')}, up from {M('23,432.9','S4')}, with net income attributable to common shareholders of "
     f"{M('792.1','S4')} and Adjusted EBITDA of {M('1,452.9','S4')}. JLL then changed its reporting. From 1 January 2026 Software and Technology Solutions, a standalone segment "
     f"that lost {M('42.9','S4')} at the segment operating level on {M('232.3','S4')} of revenue in 2025, became a fifth business line within Real Estate Management Services, "
     "leaving four reporting segments.", "S4", "S3"),
   P(f"Nine-month operating cash flow was {M('342.8','S1')} and free cash flow {M('174.2','S1')}, against 2025 free cash flow of {M('978.5','S4')}. "
     f"Net debt fell to {M('858.7','S1')} at 30 September 2026 from {M('1,190.3','S1')} at the end of June, a net leverage ratio of 0.5x. "
     "JLL intends to execute a new $500 million accelerated share repurchase, bringing full-year repurchases to over $1 billion, and has raised its full-year Adjusted EPS "
     "target range to reflect 37% growth at the midpoint.", "S1", "S4"),
  ]},
 {"heading": f"Unit economics: a {LA_INC_Q3} incremental margin in leasing",
  "kicker": "Advisory work needs little capital and turns added revenue into profit at nearly twice the segment's average margin.",
  "paragraphs": [
   P(f"Leasing Advisory's operating margin rose to {LA_M_Q3} in the third quarter from {LA_M_Q3_25} a year earlier (derived). The segment added {LA_ADD_REV} of revenue and "
     f"{LA_ADD_OI} of operating income, an incremental margin of {LA_INC_Q3} (derived); over nine months the figure was {LA_INC_9M}, on {LA_ADD_REV_9M} of added revenue. "
     f"Capital Markets Services did better still, at {CMS_INC_9M} over nine months, with depreciation and amortization down to {M('30.9','S1')} from {M('46.2','S1')}. "
     "The cost of that leverage is commission: brokers are paid largely on what they produce, and JLL structures some payments to them as loans forgiven against revenue production.", "S1"),
   P(f"Real Estate Management Services works the other way. It booked {M('15,931.5','S1')} of revenue in the first nine months, but {M('13,574.7','S1')} of that was gross contract costs, "
     f"client-dedicated staff and subcontractors that clients reimburse, and its incremental margin over the period was {REMS_INC_9M} of gross revenue (derived). "
     f"On the fee revenue left after those costs it earned about {REMS_FEE_M} in the third quarter (derived: {M('81.3','S1')} on {REMS_FEE}). "
     "JLL classes most of this business as Resilient. It is steadier, but it is not where the AI build-out shows up in profit.", "S1"),
   P(f"The business needs little capital. Net capital additions were {M('215.6','S4')} in 2025, {CAPEX_FY25} of revenue, and {M('168.6','S1')} in the first nine months of 2026, "
     f"{CAPEX_9M} (both derived); this year's higher spending went mainly to technology infrastructure and workspace optimization. After tax, operating income rose by about {NOPAT_ADD} in 2025 against "
     f"a {IC_ADD} rise in equity plus net debt, an incremental return of about {ROIC} (estimate). That ratio flatters a services firm whose main assets are people and client "
     "relationships, but it explains how JLL can buy firms such as VIPA and still return over $1 billion to shareholders this year.", "S4", "S1", "S8"),
  ]},
 {"heading": "Where JLL plays in the data center",
  "kicker": "JLL sits on the real estate and services side of the campus: site, lease, finance, construction management and facilities operation.",
  "paragraphs": [
   P("JLL touches a data center at almost every stage except the equipment. Its leasing brokers represent tenants and landlords; Capital Markets Services sells assets and arranges "
     "debt and equity; Project & Development Services manages construction for owners; Facilities Management runs buildings for occupiers; and LaSalle Investment Management "
     "invests for clients in private assets and publicly traded real estate securities. VIPA adds technical consulting at the start of that chain. JLL makes none of the power, "
     "cooling or IT equipment inside the hall.", "S1", "S8"),
   P(f"Project Management is the most direct link to the build-out within the resilient business. Its third-quarter revenue rose 14% to {M('1,103.0','S1')}, but "
     f"{M('817.6','S1')} of that was gross contract costs, and JLL says the growth came from higher pass-through costs augmenting a mid single-digit management fee increase. "
     "Any data centre project work sits inside that line rather than as a disclosed figure. VIPA's consultants join JLL Work Dynamics, and JLL describes the data centre sector as a core "
     "pillar of its Accelerate 2030 strategy.", "S1", "S8"),
   P("JLL Research's own cost data show why owners pay for management. It says the average global construction cost of a data center rose from $7.7 to $10.7 million per MW "
     "between 2020 and 2025, forecasts $11.3 million per MW for 2026, and notes that tenant technology fit-out can cost as much as $25 million per MW for AI infrastructure. "
     "Those are market estimates from JLL's research arm, not JLL revenue.", "S9"),
  ]},
 {"heading": "Strategy, capital returns and people",
  "kicker": "Accelerate 2030 sets through-the-cycle targets that the current quarter is running well ahead of.",
  "paragraphs": [
   P("At its March investor briefing JLL set long-term targets of 8% annual revenue growth, 12% annual adjusted EBITDA growth and 16% annual adjusted EPS growth, on average "
     "through the cycle, and raised its share repurchase programme to $3 billion, the largest in company history. The third quarter ran well ahead of those targets: revenue "
     "grew 12%, Adjusted EBITDA 33% and adjusted diluted earnings per share 50%.", "S5", "S1"),
   P("Governance is shifting toward infrastructure and technology. JLL elected Nabeel Al-Amudi, a former Saudi minister of transport who spent over two decades at Saudi Aramco, "
     "and Toni Townes-Whitley, most recently chief executive of SAIC and earlier a Microsoft executive, to its board effective 1 December 2026, expanding it to 13 members. "
     "On the operating side, Bisnow reported in September that Matt Landek, JLL's global president of data centers, had been named chief executive of L5 Mission Critical; "
     "JLL's own releases do not comment on the move.", "S6", "S15"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "Every listed broker reports leasing growth with data centers in the mix; CBRE has gone further into data center operations.",
  "paragraphs": [
   P(f"CBRE, the largest rival, reported third-quarter revenue up 13% to $11.5 billion. Its Advisory Services segment grew 11.0% to {M('2,441','S10')}, with global leasing up 6%, "
     f"while Building Operations & Experience grew 17.4% to {M('6,856','S10')} as revenue from critical infrastructure services surged 80%, driven by data center services "
     "solutions and the Pearce Services acquisition. Its Real Estate Investments segment cited strong data center land sale activity.", "S10"),
   P("Cushman & Wakefield's leasing revenue rose 15% in the third quarter, with continued strength in office and industrial leasing, including data centers; its capital markets "
     "revenue rose 18% and its services revenue 5%. Newmark's leasing revenue rose 26.5%, led by demand from clients across artificial intelligence, data centers and other "
     "technology sectors, and its management services, servicing and other revenue rose 18.3%.", "S11", "S12"),
   P("Against that set JLL's 27% leasing growth is the highest, just ahead of Newmark's 26.5%, and its 20% capital markets growth trails only CBRE's 28% rise in property sales, a "
     "narrower measure. The pattern is consistent: the passive advisory lines, paid on transactions, are growing fastest, while the active lines that run buildings and projects "
     "grow more slowly, except at CBRE, which reports a separate critical infrastructure business. JLL has no comparable disclosed line.", "S1", "S10", "S12"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "JLL's research describes a market with almost no vacancy, which is the demand its brokers are paid to clear.",
  "paragraphs": [
   P("The figures in this section are JLL Research market statistics, not JLL financial results. JLL's midyear 2026 North America report counted 25 GW of absorption in the "
     "first half, double the level of a year earlier, with vacancy at 1% for the third consecutive year and 66 GW under construction, 95% of it pre-committed. Hyperscalers "
     "accounted for 59% of 2026 tenant demand, neoclouds 11% and pure-play AI companies 7%. Texas held 26 GW of existing and under-construction capacity and Virginia 13 GW, "
     "and rents have risen nearly 70% since 2020, averaging 9% a year.", "S7"),
   P("The same report names the constraint that could slow the cycle: 79% of Americans support U.S. leadership in artificial intelligence, but only 14% support data center "
     "development in their community, a 65-point gap. For capital markets, JLL expects construction to drive more than $700 billion of permanent debt originations over the next "
     "30 months, and its global outlook projects nearly 100 GW of new capacity between 2026 and 2030, $1.2 trillion of real estate asset value and roughly $870 billion of new "
     "debt financing. Those flows are the deal volume JLL's capital markets teams compete for.", "S7", "S9"),
   P("Coverage of JLL rose through the year. Weighted signal velocity climbed from 29.6 in January to 69.2 in October before easing to 53.65 in November. Market commentary was "
     "a small share: of a weighted total of 349.65 from January to November, operating news contributed 265.65, other items 77 and market commentary 7. Most of the increase "
     "came from named trade and business publishers rather than JLL's own releases.", "S13"),
  ]},
]

velocity_rows = [{"month": r["month"], "raw": r["raw"], "weighted": r["weighted"],
                  "by_theme": {"operating": r["operating"], "market": r["market"], "other": r["other"]}} for r in vel]

figures = [
 {"type": "agreements_timeline", "title": "Acquisitions, mandates and capital returns",
  "caption": "Each row starts in the month JLL disclosed it, or the press reported it. Values are as disclosed; JLL did not disclose prices for its data centre consultancy purchases. The Mapletree mandate is a press report.",
  "cites": ["S1", "S5", "S6", "S8", "S14"],
  "rows": [
   {"who": "SKAE Power Solutions, New York data centre technical and project management services", "date": "2024", "value": "Not disclosed", "note": "Acquisition JLL cites as the precedent for VIPA", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Share repurchase authorization raised under Accelerate 2030", "date": "2026-03", "value": "$3 billion total", "note": "Additional $2.2B authorization; $200M accelerated share repurchase planned", "start": None, "end": None, "kind": "capital return"},
   {"who": "Mapletree national data center portfolio, sale mandate", "date": "2026-08", "value": "Not disclosed", "note": "Reported by CoStar", "start": None, "end": None, "kind": "mandate"},
   {"who": "VIPA Digital, London data centre consultancy", "date": "2026-10", "value": "Not disclosed", "note": "Over 200 data centre projects across 31 countries; joins JLL Work Dynamics", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Accelerated share repurchase", "date": "2026-10", "value": "$500 million", "note": "Brings full-year repurchases to over $1 billion", "start": None, "end": None, "kind": "capital return"},
   {"who": "Board additions: Nabeel Al-Amudi and Toni Townes-Whitley", "date": "2026-12", "value": "Board of 13", "note": "Infrastructure, investment and technology experience", "start": None, "end": None, "kind": "governance"},
  ]},
 {"type": "financials", "title": "JLL revenue and net income, by quarter",
  "caption": "$ millions, GAAP, as reported in each quarter's results release. Net income is net income attributable to common shareholders.",
  "labels": {"series": {"sales": "Revenue", "net_income": "Net income attributable to common shareholders"}, "margin": "net margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"period": "Q3 2025", "sales": 6510.4, "net_income": 222.8},
   {"period": "Q4 2025", "sales": 7608.7, "net_income": 401.7},
   {"period": "Q1 2026", "sales": 6386.5, "net_income": 159.0},
   {"period": "Q2 2026", "sales": 6927.9, "net_income": 215.6},
   {"period": "Q3 2026", "sales": 7281.2, "net_income": 319.8},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the Leasing Advisory unit economics bridge",
  "caption": "Left: Leasing Advisory operating margin a year earlier, on the increment and blended in the third quarter of 2026. Centre: 2025 net capital additions against operating cash flow. Right: Leasing Advisory operating income over the first nine months of 2026 and under three scenarios (estimates).",
  "method": f"Segment revenue and segment operating income from JLL's results releases; net capital additions and operating cash flow from the 2025 cash flow statement. Absorption scenarios move Leasing Advisory operating income at the nine-month incremental margin of {LA_INC_9M}, or apply the nine-month 2025 margin of {LA_M_9M_25}.",
  "labels": {"funding": "Operating cash flow", "series": {"sales": "Leasing Advisory revenue", "net_income": "Leasing Advisory segment operating income"}, "margin": "operating margin"},
  "cites": ["S1", "S4"],
  "rows": [
   {"panel": "margin", "label": "Third quarter of 2025, base", "value": LA_M_Q3_25, "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": LA_INC_Q3, "kind": "derived"},
   {"panel": "margin", "label": "Third quarter of 2026, blended", "value": LA_M_Q3, "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Net capital additions, 2025", "value": M("215.6", "S4"), "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, 2025", "value": M("1,194.1", "S4"), "kind": "reported"},
   {"panel": "absorption", "label": "First nine months of 2026, actual", "sales": M("2,465.0", "S1"), "net_income": M("450.2", "S1"), "margin": LA_M_9M, "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where JLL plays in a data center",
  "caption": "JLL works on the real estate and services side: leasing, sales and financing, construction management and facilities operation. It supplies none of the power, cooling or IT equipment.",
  "cites": ["S1", "S8", "S9"],
  "rows": [
   {"area": "building_shell", "role": "plays", "label": "Leasing Advisory: tenant and landlord representation", "note": f"Revenue {M('941.8','S1')} in the third quarter of 2026, up 27%; U.S. up 39%."},
   {"area": "building_shell", "role": "plays", "label": "Capital Markets Services: asset sales, debt and equity", "note": f"Revenue {M('736.8','S1')} in the third quarter, up 20%."},
   {"area": "building_shell", "role": "plays", "label": "Project & Development Services: construction management", "note": f"Project Management revenue {M('1,103.0','S1')} in the third quarter, up 14%."},
   {"area": "power_train", "role": "adjacent", "label": "Power and technical project management", "note": "SKAE Power Solutions, acquired in 2024; manages projects, does not supply electrical plant."},
   {"area": "cooling", "role": "adjacent", "label": "Facilities Management operates plant for occupiers", "note": "A JLL platform that VIPA's advice is meant to feed; the equipment comes from others."},
   {"area": "compute", "role": "adjacent", "label": "Tenant IT fit-out", "note": "JLL Research puts AI fit-out at up to $25 million per MW; JLL does not supply it."},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what AI data center demand changes",
  "caption": "Third quarter of 2026, segment operating income (JLL) or segment operating profit (CBRE). In this briefing the passive layer is transaction advisory, paid on deals; active/system is managed services, paid to run buildings and projects.",
  "method": "Segment tables in each company's third-quarter 2026 results release, restated in millions of dollars. CBRE's segment operating profit and JLL's segment operating income are defined differently, so the comparison is directional.",
  "labels": {"layers": {"passive": "Transaction advisory (leasing, capital markets)", "active_system": "Managed services (facilities, property and project management)", "compute": "Compute"}, "shift": "AI data center demand"},
  "cites": ["S1", "S7", "S10"],
  "rows": [
   {"layer": "passive", "item": "JLL Leasing Advisory, segment operating income", "value": M("189.5", "S1"), "unit": "USD", "kind": "reported", "cpo_effect": f"Up from {M('125.4','S1')}; data centers named among the asset classes driving U.S. growth"},
   {"layer": "passive", "item": "JLL Capital Markets Services, segment operating income", "value": M("128.8", "S1"), "unit": "USD", "kind": "reported", "cpo_effect": f"Up from {M('78.2','S1')}; JLL Research expects more than $700 billion of data center permanent debt over 30 months"},
   {"layer": "passive", "item": "CBRE Advisory Services, segment operating profit", "value": M("467", "S10"), "unit": "USD", "kind": "reported", "cpo_effect": "Up 15.9%; global leasing up 6%, property sales up 28%"},
   {"layer": "active_system", "item": "JLL Real Estate Management Services, segment operating income", "value": M("81.3", "S1"), "unit": "USD", "kind": "reported", "cpo_effect": f"On {M('5,497.4','S1')} of revenue, of which {M('4,683.0','S1')} was reimbursed contract costs"},
   {"layer": "active_system", "item": "CBRE Building Operations & Experience, segment operating profit", "value": M("349", "S10"), "unit": "USD", "kind": "reported", "cpo_effect": "Critical infrastructure services revenue up 80%, driven by data center services"},
   {"layer": "active_system", "item": "CBRE Project Management, segment operating profit", "value": M("162", "S10"), "unit": "USD", "kind": "reported", "cpo_effect": "Demand for infrastructure program management offset slower corporate capital spending"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Third quarter of 2026, year-over-year revenue growth in US dollars as reported. Layers: passive here means transaction advisory; active/system means managed services. Segment definitions differ, so the comparison is not like for like.",
  "method": "Reported growth from each company's third-quarter 2026 results release; revenue restated in millions of dollars from the segment tables.",
  "labels": {"layers": {"passive": "Transaction advisory", "active_system": "Managed services"}},
  "cites": ["S1", "S10", "S11", "S12"],
  "rows": [
   {"company": "JLL", "segment": "Leasing Advisory", "layer": "passive", "currency": "USD", "growth": 27, "growth_basis": "reported", "revenue": M("941.8", "S1"), "note": "U.S. up 39%"},
   {"company": "JLL", "segment": "Capital Markets Services", "layer": "passive", "currency": "USD", "growth": 20, "growth_basis": "reported", "revenue": M("736.8", "S1")},
   {"company": "CBRE", "segment": "Advisory Services", "layer": "passive", "currency": "USD", "growth": 11.0, "growth_basis": "reported", "revenue": M("2,441", "S10"), "note": "Global leasing up 6%"},
   {"company": "Cushman & Wakefield", "segment": "Leasing", "layer": "passive", "currency": "USD", "growth": 15, "growth_basis": "reported", "revenue": M("625.9", "S11")},
   {"company": "Newmark", "segment": "Leasing and Other Commissions", "layer": "passive", "currency": "USD", "growth": 26.5, "growth_basis": "reported", "revenue": M("308.6", "S12")},
   {"company": "JLL", "segment": "Real Estate Management Services", "layer": "active_system", "currency": "USD", "growth": 9, "growth_basis": "reported", "revenue": M("5,497.4", "S1")},
   {"company": "CBRE", "segment": "Building Operations & Experience", "layer": "active_system", "currency": "USD", "growth": 17.4, "growth_basis": "reported", "revenue": M("6,856", "S10"), "note": "Critical infrastructure services up 80%"},
   {"company": "CBRE", "segment": "Project Management", "layer": "active_system", "currency": "USD", "growth": 2.9, "growth_basis": "reported", "revenue": M("2,035", "S10")},
   {"company": "Cushman & Wakefield", "segment": "Services", "layer": "active_system", "currency": "USD", "growth": 5, "growth_basis": "reported", "revenue": M("1,821.7", "S11")},
   {"company": "Newmark", "segment": "Management Services, Servicing Fees, and Other", "layer": "active_system", "currency": "USD", "growth": 18.3, "growth_basis": "reported", "revenue": M("376.3", "S12")},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer release or filing (jll.com, sec.gov), partner release or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (leasing, capital markets, data centers, research, hires, acquisitions, results), market commentary (share price, ratings, analysts, investors) or other.",
  "cites": ["S13"],
  "rows": velocity_rows},
]

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Leasing Advisory incremental operating margin, third quarter of 2026 against a year earlier", "value": LA_INC_Q3, "kind": "derived", "formula": "(189.5 - 125.4) / (941.8 - 741.9)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Leasing Advisory incremental operating margin, first nine months of 2026 against 2025", "value": LA_INC_9M, "kind": "derived", "formula": "(450.2 - 319.3) / (2,465.0 - 2,004.8)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Capital Markets Services incremental operating margin, first nine months of 2026 against 2025", "value": CMS_INC_9M, "kind": "derived", "formula": "(262.3 - 125.3) / (1,892.2 - 1,567.7)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Real Estate Management Services incremental operating margin on gross revenue, first nine months of 2026 against 2025", "value": REMS_INC_9M, "kind": "derived", "formula": "(187.9 - 154.3) / (15,931.5 - 14,617.4)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Company incremental operating margin, first nine months of 2026 against 2025", "value": CO_INC_9M, "kind": "derived", "formula": "(886.5 - 591.1) / (20,595.6 - 18,506.9)", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Net capital additions to revenue, 2025", "value": CAPEX_FY25, "kind": "derived", "formula": "215.6 / 26,115.6", "cites": ["S4"]},
  {"key": "capex_to_sales", "label": "Net capital additions to revenue, first nine months of 2026", "value": CAPEX_9M, "kind": "derived", "formula": "168.6 / 20,595.6", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Incremental after-tax operating return on the rise in equity plus net debt, 2025 against 2024", "value": f"~{ROIC}", "kind": "estimate", "formula": "(1,098.0 x (1 - 19.3%) - 868.1 x (1 - 19.5%)) / ((7,623.0 + 304.2) - (6,895.1 + 800.6)); effective tax rates as reported; flattered by a people-based balance sheet", "cites": ["S4"]},
  {"key": "customer_funding", "label": "Gross contract costs reimbursed by clients, first nine months of 2026", "value": M("13,614.1", "S1"), "kind": "reported", "formula": "", "cites": ["S1"]},
  {"key": "other", "label": "Gross contract costs as a share of revenue, first nine months of 2026", "value": GCC_SHARE, "kind": "derived", "formula": "13,614.1 / 20,595.6", "cites": ["S1"]},
  {"key": "other", "label": "Leasing Advisory and Capital Markets Services share of third-quarter segment operating income", "value": ADV_SHARE_OI, "kind": "derived", "formula": "(189.5 + 128.8) / (189.5 + 128.8 + 81.3 + 15.5)", "cites": ["S1"]},
  {"key": "other", "label": "Real Estate Management Services operating margin on fee revenue after gross contract costs, third quarter of 2026", "value": REMS_FEE_M, "kind": "derived", "formula": "81.3 / (5,497.4 - 4,683.0)", "cites": ["S1"]},
 ],
 "absorption": [
  {"scenario": f"Leasing Advisory revenue -10% against the first nine months of 2026, profit falls at the {LA_INC_9M} incremental margin", "sales": A1_S, "net_income": A1_N, "margin": f"{A1_M} (est.)", "kind": "estimate"},
  {"scenario": "Leasing Advisory revenue -20% against the first nine months of 2026, profit falls at the same margin", "sales": A2_S, "net_income": A2_N, "margin": f"{A2_M} (est.)", "kind": "estimate"},
  {"scenario": f"Revenue holds but the margin reverts to the nine-month 2025 level of {LA_M_9M_25}", "sales": M("2,465.0", "S1"), "net_income": A3_N, "margin": f"{LA_M_9M_25} (est.)", "kind": "estimate"},
 ],
 "verdict": (f"On JLL's own segment data the AI build-out pays where JLL acts as a broker: Leasing Advisory turned {LA_INC_Q3} of its added third-quarter revenue into operating "
             f"income (derived) and Capital Markets Services {CMS_INC_9M} over nine months, while net capital additions ran at {CAPEX_9M} of revenue. The managed-services side earns "
             f"{REMS_INC_9M} at the margin on gross revenue. The weakness is cyclicality: if leasing revenue fell 20%, the segment's nine-month operating income would fall to about "
             f"{A2_N} (estimate) from {M('450.2','S1')}."),
 "cites": ["S1", "S4"],
}

take = {
 "position": ("We think JLL is a high-margin, low-capital way to follow data center demand through its leasing and capital markets desks rather than through the facilities "
              "themselves; judge it on whether Leasing Advisory keeps growing faster than the 8% through-the-cycle revenue target and whether the VIPA purchase turns into "
              "disclosed data center services revenue."),
 "basis": (f"Leasing Advisory revenue up 27% in the third quarter of 2026, led by U.S. industrial, office and data centers, with a {LA_INC_Q3} incremental operating margin (derived); "
           f"Leasing Advisory and Capital Markets Services earned {ADV_SHARE_OI} of segment operating income (derived); net capital additions of {CAPEX_9M} of revenue in the "
           "first nine months; JLL Research reports North American vacancy at 1% for a third year. This is market intelligence, not investment advice."),
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": ("JLL sits on both sides of scarce capacity. Its research says 95% of the 66 GW under construction in North America is pre-committed "
     "and that tenants securing space today are contracting for 2028 deliveries. When JLL represents a landlord or markets a portfolio, its incentives favour the seller: agree "
     "clear conflict terms, and treat JLL Research figures as a broker's market view rather than neutral statistics."), "cites": ["S7"]},
  {"persona": "institutional_investors", "implication": (f"JLL's earnings now lean on its most cyclical lines: Leasing Advisory and Capital Markets Services earned {ADV_SHARE_OI} of "
     f"third-quarter segment operating income (derived). At the {LA_INC_9M} incremental margin, a 20% fall in leasing revenue would cut that segment's nine-month operating income "
     f"to about {A2_N} (estimate) from {M('450.2','S1')}. Low capital needs and net debt of {M('858.7','S1')} cushion the downside."), "cites": ["S1"]},
  {"persona": "competing_vendors", "implication": ("CBRE has built a reported critical infrastructure business whose revenue surged 80% in the third quarter; JLL is answering with "
     "acquisitions, VIPA Digital and SKAE Power Solutions, that feed its capital markets, project management and facilities platforms. Specialist data center consultancies "
     "and project managers should expect JLL to bundle upstream advice with leasing and finance, and to recruit their people."), "cites": ["S8", "S10"]},
 ],
}

change_view = [
 {"title": "Data center leasing slows",
  "text": (f"JLL Research expects vacancy to remain near zero through 2028. If instead the 65-point community support gap blocks projects, or hyperscalers shift more capacity to "
           f"self-build, where 28 GW of owner-occupied capacity is already under construction, leasing transactions would thin. A 20% fall in Leasing Advisory revenue would cut its "
           f"nine-month operating income to about {A2_N} (estimate) from {M('450.2','S1')}.")},
 {"title": "The advisory mix normalises",
  "text": (f"Leasing Advisory and Capital Markets Services earned {ADV_SHARE_OI} of third-quarter segment operating income on {ADV_SHARE_REV} of revenue (derived). If credit tightens and "
           f"property transactions slow, the mix would swing back toward Real Estate Management Services, which earns about {REMS_FEE_M} on fee revenue (derived), and the "
           "incremental margin story would reverse.")},
 {"title": "Disclosure arrives",
  "text": ("If JLL begins to report data center revenue, or VIPA's pull-through into Capital Markets, Project & Development Services and Facilities Management becomes measurable, "
           "the link argued here from segment commentary would become a reported figure, and it could prove larger or smaller than this inference.")},
]

watch = [
 {"when": "Mid-February 2027, fourth-quarter and full-year 2026 results", "date": "2027-02-17", "estimated": True,
  "trigger": "Whether full-year Adjusted EPS lands in the raised target range, which reflects 37% growth at the midpoint, and whether Leasing Advisory growth stays above 20% in the seasonally largest quarter.", "cites": ["S1", "S4"]},
 {"when": "Early 2027, JLL North America data center report for the second half of 2026", "date": "2027-02-28", "estimated": True,
  "trigger": "Whether JLL Research still reports vacancy near 1% and half-year absorption near the record 25 GW; rising vacancy would be the first sign of the leasing tailwind fading.", "cites": ["S7"]},
 {"when": "Late April 2027, first-quarter 2027 results", "date": "2027-04-29", "estimated": True,
  "trigger": "Whether JLL reports VIPA's contribution or data center work separately, or cites pull-through into Capital Markets and Project & Development Services; without disclosure the data center link stays inferred.", "cites": ["S8"]},
 {"when": "Through 2027, Accelerate 2030 targets", "date": "2027-12-31", "estimated": True,
  "trigger": "Whether revenue growth stays above the 8% through-the-cycle target as comparisons get harder.", "cites": ["S5"]},
]

sources = [
 {"id": "S1", "title": "JLL third-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1037976/000103797626000187/exhibit991thirdquarter2026.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Third-quarter and nine-month results, segment revenue and operating income, gross contract costs, cash flow, net debt, share repurchase and Adjusted EPS target"},
 {"id": "S2", "title": "JLL second-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1037976/000103797626000150/exhibit991secondquarter202.htm", "date": "2026-07-30", "tier": "VRF", "used_for": "Second-quarter results and Leasing Advisory commentary"},
 {"id": "S3", "title": "JLL first-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1037976/000103797626000104/exhibit991firstquarter2026.htm", "date": "2026-04-30", "tier": "VRF", "used_for": "First-quarter results and the change in reporting segments"},
 {"id": "S4", "title": "JLL fourth-quarter and full-year 2025 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1037976/000103797626000016/exhibit991fourthquarter202.htm", "date": "2026-02-18", "tier": "VRF", "used_for": "Full-year 2025 results, segment data, capital additions, cash flow, equity, net debt and tax rates"},
 {"id": "S5", "title": "JLL introduces Accelerate 2030 strategy and long-term financial targets (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/1037976/000103797626000043/exhibit992-2026jllinvestor.htm", "date": "2026-03-12", "tier": "VRF", "used_for": "Long-term targets and share repurchase authorization"},
 {"id": "S6", "title": "JLL elects Nabeel Al-Amudi and Toni Townes-Whitley to its board (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1037976/000103797626000193/exhibit991.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Board changes"},
 {"id": "S7", "title": "JLL Research: data center demand exceeds expectations as H1 2026 absorption hits record 25 GW (North America Data Center Report, Midyear 2026)", "url": "https://www.jll.com/en-us/newsroom/data-center-demand-exceeds-expectations-in-h1-2026", "date": "2026-08-11", "tier": "VRF", "used_for": "JLL Research market statistics: absorption, vacancy, construction, demand mix, rents, debt and community support"},
 {"id": "S8", "title": "JLL enhances data centre capabilities with independent consultancy acquisition (VIPA Digital)", "url": "https://www.jll.com/en-uk/newsroom/jll-enhances-data-centre-capabilities-with-independent-consultancy-acquisition", "date": "2026-10-29", "tier": "VRF", "used_for": "VIPA Digital acquisition, SKAE Power Solutions precedent and data centre strategy"},
 {"id": "S9", "title": "JLL Research: 2026 Global Data Center Outlook", "url": "https://www.jll.com/en-us/insights/market-outlook/data-center-outlook", "date": "2026-01-05", "tier": "VRF", "used_for": "JLL Research market statistics: global capacity, construction and fit-out costs, asset value and debt needs"},
 {"id": "S10", "title": "CBRE third-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1138118/000113811826000028/cbre-20261022x8kexx991.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Peer segment revenue, growth and operating profit"},
 {"id": "S11", "title": "Cushman & Wakefield third-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1628369/000162836926000133/cwk-ex991q32026.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Peer revenue lines and growth"},
 {"id": "S12", "title": "Newmark third-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1690680/000162828026068053/nmrkex991secversion.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer revenue lines and growth"},
 {"id": "S13", "title": "Faraday evidence pack for JLL, weighted signal computation", "url": "faraday:evidence-pack/6d5240cc-f260-46ba-80ee-9e28c474fddb", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S14", "title": "CoStar: JLL picked to market national data center portfolio owned by Mapletree", "url": "https://www.costar.com/article/1597904948/jll-picked-to-market-national-data-center-portfolio-owned-by-mapletree", "date": "2026-08-26", "tier": "SRC", "used_for": "Mapletree portfolio sale mandate (press report)"},
 {"id": "S15", "title": "Bisnow: JLL Global President of Data Centers Matt Landek named CEO at L5 Mission Critical", "url": "https://www.bisnow.com/news/national/data-center-sustainability-operations/matt-landek-named-ceo-at-l5-mission-critical", "date": "2026-09-22", "tier": "SRC", "used_for": "Departure of JLL's global president of data centers (press report)"},
]

spec = {
 "company_uid": "cmp_e9dbd0ab151d5957",
 "title": title, "subtitle": subtitle, "punchline": punchline, "tier": "standard", "as_of": "2026-12-03",
 "byline": "Faraday Intelligence", "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections,
 "figures": figures, "take": take, "unit_economics": unit_economics, "change_view": change_view, "watch": watch,
 "sources": sources, "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack 6d5240cc-f260-46ba-80ee-9e28c474fddb, SEC EDGAR primary documents and JLL newsroom and research pages fetched the same day.",
}
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived), "figures", len(figures))
