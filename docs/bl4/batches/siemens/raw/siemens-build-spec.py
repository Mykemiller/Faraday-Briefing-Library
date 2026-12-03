"""Builds docs/bl4/batches/siemens/spec.json. Identity derived entries for "€N million/billion" written
in prose are added automatically when the cited source prints the bare table figure N (release tables are
in € million or € billion); every other derived value is listed explicitly with its formula."""
import json, re, pathlib

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "spec.json"
EV = json.load(open(HERE.parent / "evidence.json"))
VEL = json.load(open(HERE / "velocity.json"))

P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = (
    "Siemens is turning the AI build-out into the best-quality growth in the group, though data centers are roughly "
    "6% of group revenue on our estimate. Smart Infrastructure "
    "won data center orders at triple-digit rates in fiscal 2026, ended the year with a record €25.1bn backlog "
    "and earns about 20% margins on €6,990 million of capital. The constraint is shifting from demand to "
    "factories: management guides capital spending materially higher for Smart Infrastructure capacity, so "
    "fiscal 2027 tests whether new plants keep incremental margins near the fourth quarter's 30.5%."
)

punchline = (
    "Siemens' data center orders grew at triple digits in fiscal 2026 and Smart Infrastructure's backlog hit "
    "a record €25.1bn: buyers should reserve 2027 switchgear and e-house slots now, while investors test "
    "whether new factories keep margins near 20%."
)

tiles = [
    {"value": "€8,665 million", "label": "Smart Infrastructure orders in the fourth quarter of fiscal 2026, up 40% (39% comparable), an all-time quarterly high", "cites": ["S1"]},
    {"value": "€25.1bn", "label": "Record Smart Infrastructure backlog at the end of fiscal 2026, with a fourth-quarter book-to-bill of 1.20", "cites": ["S5"]},
    {"value": "30.5%", "label": "Incremental profit margin, Smart Infrastructure, fourth quarter of fiscal 2026 against 2025 (derived)", "cites": ["S1"]},
    {"value": "20%", "label": "Share of Smart Infrastructure revenue exposed to data centers, now its second-largest vertical", "cites": ["S5"]},
]

sections = [
    {
        "kicker": "Data center orders grew at triple digits in fiscal 2026, and Smart Infrastructure booked more than it shipped in every quarter.",
        "heading": "The order book",
        "paragraphs": [
            P("Smart Infrastructure, the Siemens business that sells medium- and low-voltage electrical equipment and "
              "building technology, set a new quarterly order record in each quarter of fiscal 2026, which ended in "
              "September. Orders were €7,173 million in the first quarter, €7,533 million in the second, "
              "€8,002 million in the third and €8,665 million in the fourth. Revenue in the same quarters was "
              "€5,534 million, €5,928 million, €6,387 million and €7,239 million. For the full year the business booked "
              "€31,373 million of orders, up 30% (34% comparable), against revenue of €25,088 million, so it took "
              "in about 1.25 times what it shipped.", "S4", "S3", "S2", "S1"),
            P("Data centers are the common thread. In every quarter Siemens attributed the order surge to the "
              "electrification and electrical products businesses winning larger contracts from data center "
              "customers: predominantly in the U.S. in the first quarter; from data center and semiconductor "
              "customers in the second; in the U.S. and Europe in the third; and numerous larger wins, again "
              "predominantly in the U.S. and in Europe, in the fourth. The fourth-quarter investor presentation puts "
              "a rate on it: triple-digit data center order growth for fiscal 2026. In that quarter comparable orders "
              "rose 62% in Electrification, 45% in Electrical Products and 12% in Buildings, and U.S. orders rose "
              "70% while U.S. revenue rose 27%.", "S4", "S3", "S2", "S1", "S5"),
            P("The backlog is lengthening as a result. Siemens reported a record Smart Infrastructure backlog of "
              "€25.1bn and a fourth-quarter book-to-bill of 1.20, which matches our own calculation from the segment "
              "table. At group level the order backlog climbed from €120 billion at the end of December 2025 to "
              "€124 billion, €132 billion and finally €143 billion at the end of September 2026, though Mobility's "
              "large rail contracts, including a €2.4 billion high-speed train order in Germany, did much of the "
              "lifting in the final quarter.", "S5", "S1", "S2", "S3", "S4"),
            P("Two limits apply to the order story. First, Siemens gives the data center growth rate but no euro "
              "value for data center orders, so the size of the data center book cannot be read directly. Second, "
              "data centers are a large but not dominant vertical: they account for about 20% of Smart Infrastructure "
              "revenue exposure, second to industrial customers at 25%, with power utilities and commercial real "
              "estate at 15% each. On that share, data center revenue would be about €5.0 billion, roughly 6% of "
              "group revenue of €83,372 million. Siemens is a diversified way to own this demand, not a "
              "concentrated one.", "S5", "S1"),
        ],
    },
    {
        "kicker": "Smart Infrastructure grew revenue 12% on a comparable basis in fiscal 2026 and finished with its best quarter.",
        "heading": "The numbers",
        "paragraphs": [
            P("Smart Infrastructure's fiscal 2026 revenue rose to €25,088 million from €22,989 million, up 9% "
              "(12% comparable), and profit rose to €4,899 million from €4,506 million. The reported margin slipped "
              "to 19.5% from 19.6%, but the comparison is distorted: the prior year included a €315 million gain from "
              "exiting the wiring accessories business. Without it, fiscal 2025 profit would have been "
              "€4,191 million and the margin about 18.2%, so the underlying margin improved by more than a point. "
              "Free cash flow rose to €4,793 million from €4,070 million, about 97.8% of profit.", "S1", "S3"),
            P("The margin built through the year: 19.0% in the first quarter, 18.6% in the second, 20.0% in the "
              "third and 20.3% in the fourth, an all-time quarterly high for orders, revenue and profit. Part of "
              "the fourth-quarter gain was not operating: Siemens credits tariff refunds in the U.S. with a "
              "+50bps effect, which puts the underlying margin nearer 19.8%. The third quarter also absorbed an "
              "impairment in the electric-vehicle charging business, so the run-rate is close to 20% either way.",
              "S4", "S3", "S2", "S1", "S5"),
            P("Digital Industries, the automation and industrial software business, is the second engine but a "
              "less direct data center exposure. Its fourth-quarter revenue rose to €5,594 million from "
              "€5,030 million and profit to €1,170 million from €779 million, a 20.9% margin against 15.5%, helped "
              "by lower severance charges. For the full year revenue was €19,677 million against €17,788 million "
              "and profit €3,753 million against €2,643 million, a 19.1% margin. Growth came from short-cycle "
              "automation and from design software led by the electronic design automation business.", "S1"),
            P("For the group, fiscal 2026 orders reached a record €108.2 billion against revenue of €83.4 billion, "
              "a book-to-bill of 1.30; Profit Industrial Business rose 13% to €13.3 billion and free cash flow to "
              "€12.1 billion. Net income was €9.5 billion against €10.4 billion, which had included a €2.1 billion "
              "gain from the sale of Innomotics. For fiscal 2027 Smart Infrastructure guides comparable revenue "
              "growth of 11% to 13% at a 19.5% to 20.5% margin, Digital Industries 8% to 12% at 20% to 22%, and the "
              "group 9% to 11%, with EPS pre PPA of €10.20 to €10.80 against a comparable €9.27. Mid-term group "
              "growth targets were raised to 7% to 11% from 6% to 9%.", "S1", "S5"),
        ],
    },
    {
        "kicker": "Each extra euro of fourth-quarter Smart Infrastructure revenue earned about 30.5 cents of profit, on capital spending near 3% of group revenue.",
        "heading": "Unit economics: high incremental margins on light capital, with capacity spending about to rise",
        "paragraphs": [
            P("On reported figures Smart Infrastructure's incremental margin for fiscal 2026 was 18.7%: profit rose "
              "€393 million on €2,099 million of extra revenue. That understates the business, because the prior "
              "year carried the €315 million wiring accessories gain. Excluding it the incremental margin was about "
              "33.7%, and the fourth quarter alone delivered 30.5%, as profit rose to €1,468 million from "
              "€1,166 million on revenue of €7,239 million against €6,248 million. Digital Industries posted a "
              "fourth-quarter incremental margin of 69.3%, flattered by severance falling to €53 million from "
              "€224 million.", "S1", "S3"),
            P("The capital behind this is small. Siemens reports capital spending only for the group: additions to "
              "intangible assets and property, plant and equipment were €2,570 million in fiscal 2026 against "
              "€2,445 million, about 3.08% of revenue. Smart Infrastructure's net capital employed was "
              "€6,990 million against €6,709 million, so its pre-tax profit equals about 70.1% of the capital it "
              "uses, and the extra profit of the year came on about €281 million of extra capital, an incremental "
              "pre-tax return near 140%. Siemens does not report a segment return on capital; these are our "
              "same-period ratios, before tax.", "S1"),
            P("Customers help fund the build at group level. The cash flow statement shows contract liabilities, "
              "largely customer advance payments, adding €1,552 million in fiscal 2026 against €239 million a year "
              "earlier, about 0.60 times group capital spending, and the balance rose to €14,538 million from "
              "€12,761 million. The figure includes Mobility's rail contracts and cannot be assigned to data center "
              "customers; for Smart Infrastructure the presentation says operating working capital decreased "
              "despite significant topline growth.", "S1", "S5"),
            P("The next phase costs more. Siemens' fiscal 2027 assumptions put the capex ratio materially above "
              "fiscal 2026, primarily driven by capacity expansion at Smart Infrastructure. Guidance midpoints, 12% "
              "comparable growth at a 20.0% margin, imply an incremental margin of about 23.9%, below the "
              "fourth-quarter 30.5%, which leaves room for start-up costs. The risk is timing: if new plants arrive "
              "as data center orders cool and revenue falls 10%, profit dropping at the fourth-quarter incremental "
              "margin would leave about €4,134 million at an 18.3% margin.", "S5", "S1"),
        ],
    },
    {
        "kicker": "Siemens sells the electrical chain from the grid to the rack and the controls around it; cooling and compute come from partners.",
        "heading": "Capacity and the value chain",
        "paragraphs": [
            P("Smart Infrastructure has three businesses: electrification (medium-voltage switchgear and grid "
              "connection), electrical products (low-voltage distribution and protection) and buildings (controls "
              "and building management). The first two carry the data center story, growing comparable orders 62% "
              "and 45% in the fourth quarter and leading revenue growth as they worked through their large backlogs. "
              "Buildings grew more slowly, with orders up 12%.", "S5", "S1"),
            P("The clearest view of what Siemens sells into an AI campus is the 100MW reference architecture it "
              "developed with NVIDIA and STULZ for markets using International Electrotechnical Commission "
              "standards. Siemens supplies the medium- and low-voltage power distribution and an energy and power "
              "management system, from the grid to the server racks, built on four independent, factory-tested "
              "modular power units, or e-houses. STULZ supplies air and liquid cooling and NVIDIA the GB300 NVL72 "
              "systems. Siemens says prefabricated power modules could deliver up to 50% faster deployment of "
              "power infrastructure; that is a ceiling claimed by the vendor, not a measured result.", "S14"),
            P("Capacity, not demand, is now the binding constraint, and Siemens is spending on it. Beyond the "
              "planned rise in capital spending, the group balance sheet shows property, plant and equipment up to "
              "€14,379 million from €13,023 million and inventories up to €11,687 million from €10,582 million. "
              "Third-quarter profit gains were credited partly to improved capacity utilization, which is the "
              "lever new plants will dilute before they fill.", "S5", "S1", "S2"),
            P("Factory-built designs cut both ways. NVIDIA's DSX POD moves power distribution and liquid-cooling "
              "installation from the site to the factory; the participants NVIDIA named include Eaton, "
              "Schneider Electric and Vertiv, and Siemens is not among them. Siemens' answer is its own prefabricated e-house blueprint with "
              "NVIDIA. The longer-term question is 800 VDC distribution, which aims to replace the medium-voltage "
              "transformer, low-voltage switchboard and distribution units that sit at the core of Siemens' "
              "electrical products range.", "S15", "S14", "S16"),
        ],
    },
    {
        "kicker": "",
        "heading": "The wallet: where the electrical profit sits",
        "paragraphs": [
            P("Smart Infrastructure earned €1,468 million of profit in its fiscal fourth quarter, in the same range "
              "as Eaton's Electrical Americas segment ($1.2 billion of operating profit) and Vertiv ($1,087 million of "
              "adjusted operating profit) in their third quarters, though Siemens' segment also carries buildings "
              "and non-data center customers. The figures are in each company's own currency and are not "
              "converted, and Siemens' segment profit is its own measure, not defined the same way as the operating "
              "profit definitions its peers use, so the comparison shows scale, not relative profitability.", "S1", "S8", "S7"),
        ],
    },
    {
        "kicker": "",
        "heading": "Against the peer set",
        "paragraphs": [
            P("Measured on revenue, Siemens is the slowest of the electrical power chain peers: Smart "
              "Infrastructure grew 15% comparable in its fourth quarter, against 18.8% organic at Schneider "
              "Electric's Energy Management, 22% at Eaton's Electrical Americas and Hubbell's Electrical Solutions, "
              "and 18% at GE Vernova. The median of the group is 18.8%. Two of the three thermal and integrated "
              "systems peers grew faster still, led by Modine's Data Centers segment at 95% and Vertiv at 55% organic.",
              "S1", "S6", "S8", "S10", "S9", "S11", "S7"),
            P("Orders tell a different story. Smart Infrastructure's fourth-quarter orders rose 39% comparable, "
              "far ahead of its revenue, so the revenue gap to peers is a conversion lag more than a demand gap. "
              "Guidance of 11% to 13% comparable growth for fiscal 2027 suggests that lag narrows only gradually "
              "while new capacity comes on.", "S1"),
        ],
    },
    {
        "kicker": "Weighted coverage rose about sixfold from January to October, and about 71.5% of it is operating news.",
        "heading": "Market dynamics",
        "paragraphs": [
            P("We count distinct headlines naming Siemens each month and weight them by source: 1.0 for issuer or "
              "partner releases, 0.6 for named trade and business publishers and 0.25 for aggregators. Headlines "
              "about Siemens Energy or Siemens Healthineers, separately listed companies, are excluded. Weighted "
              "volume rose from 11.4 in January to 71.95 in October, about 6.3 times, and held at 63.25 in November, "
              "about 5.5 times January. Over January to November, operating news, meaning contracts, capacity, "
              "products and results, made up about 71.5% of weighted volume, and market commentary only about 6.4%.",
              "S13"),
            P("The companies most often named alongside Siemens are its electrical peers and its AI partner: "
              "Schneider Electric in 224 shared artifacts, GE Vernova in 164, NVIDIA in 136 and Eaton in 129. "
              "Coverage is dominated by trade publishers, with only 36 of 652 counted headlines from issuer or "
              "partner releases, so the signal reflects how the industry press reads Siemens rather than how often "
              "Siemens itself speaks.", "S13"),
        ],
    },
]

# ---------------------------------------------------------------- figures
vel_rows = [{"month": r["m"], "raw": r["raw"], "weighted": r["weighted"],
             "by_theme": {"operating": r["operating"], "market": r["market"], "other": r["other"]}}
            for r in VEL["rows"]]

figures = [
    {
        "type": "financials",
        "title": "Smart Infrastructure revenue and profit, by quarter",
        "caption": "€ million, as reported in Siemens' quarterly earnings releases for fiscal 2026 (prior-year quarters from the same tables). Siemens' fiscal year ends in September. The second quarter of fiscal 2025 includes the gain from exiting the wiring accessories business.",
        "labels": {"series": {"sales": "Smart Infrastructure revenue", "net_income": "Smart Infrastructure profit"}, "margin": "profit margin"},
        "cites": ["S4", "S3", "S2", "S1"],
        "rows": [
            {"period": "Q1 FY25", "sales": 5286, "net_income": 891},
            {"period": "Q2 FY25", "sales": 5744, "net_income": 1377},
            {"period": "Q3 FY25", "sales": 5711, "net_income": 1071},
            {"period": "Q4 FY25", "sales": 6248, "net_income": 1166},
            {"period": "Q1 FY26", "sales": 5534, "net_income": 1054},
            {"period": "Q2 FY26", "sales": 5928, "net_income": 1102},
            {"period": "Q3 FY26", "sales": 6387, "net_income": 1274},
            {"period": "Q4 FY26", "sales": 7239, "net_income": 1468},
        ],
    },
    {
        "type": "unit_economics_bridge",
        "title": "From margin to capital: the unit economics bridge",
        "caption": "Left: Smart Infrastructure profit margin on the fiscal 2025 base, on the fiscal 2026 increment (reported and excluding the prior-year one-off gain) and blended. Centre: group capital spending against the group inflow from contract liabilities. Right: Smart Infrastructure profit (in the profit column) if fiscal 2026 revenue falls, or grows at guidance (estimates).",
        "method": "Segment revenue and profit, group capital spending and contract liabilities from the fourth-quarter fiscal 2026 release; the one-off gain from the second-quarter release. Downside cases cut profit at the fourth-quarter incremental margin; the growth case adds profit at the full-year reported incremental margin.",
        "labels": {"funding": "Contract liability inflow (group)", "series": {"sales": "Smart Infrastructure revenue", "net_income": "Smart Infrastructure profit"}, "margin": "profit margin", "capital_head": "Capital: group capex vs customer prepayments"},
        "cites": ["S1", "S3"],
        "rows": [
            {"panel": "margin", "label": "Fiscal 2025, base", "value": "19.6%", "kind": "reported"},
            {"panel": "margin", "label": "Fiscal 2026 increment, reported", "value": "18.7%", "kind": "derived"},
            {"panel": "margin", "label": "Fiscal 2026 increment, excluding the one-off gain", "value": "33.7%", "kind": "derived"},
            {"panel": "margin", "label": "Fiscal 2026, blended", "value": "19.5%", "kind": "reported"},
            {"panel": "capital", "role": "capex", "label": "Group additions to intangibles and property, plant and equipment, fiscal 2026", "value": "€2,570 million", "kind": "reported"},
            {"panel": "capital", "role": "funding", "label": "Group inflow from contract liabilities, fiscal 2026", "value": "€1,552 million", "kind": "reported"},
            {"panel": "absorption", "label": "Fiscal 2026, actual", "sales": "€25,088 million", "net_income": "€4,899 million", "margin": "19.5%", "kind": "reported"},
        ],
    },
    {
        "type": "where_they_play",
        "title": "Where Siemens plays on an AI campus",
        "caption": "Siemens supplies the electrical chain from the grid connection to the racks and the building controls around it; cooling and compute come from partners such as STULZ and NVIDIA.",
        "cites": ["S14", "S1", "S5"],
        "rows": [
            {"area": "power_train", "role": "plays", "label": "Medium-voltage gear and e-houses", "note": "Medium-voltage distribution in factory-tested modular power units (Electrification)."},
            {"area": "main_distribution", "role": "plays", "label": "Low-voltage distribution", "note": "Low-voltage switchboards and protection (Electrical Products)."},
            {"area": "rack_row", "role": "plays", "label": "Power to the racks", "note": "Distribution from the grid to the server racks with an energy and power management system."},
            {"area": "building_shell", "role": "plays", "label": "Building controls", "note": "Building management and controls (Buildings)."},
            {"area": "cooling", "role": "adjacent", "label": "Air and liquid cooling", "note": "Supplied by STULZ in the joint reference architecture."},
            {"area": "compute", "role": "adjacent", "label": "GPU systems", "note": "NVIDIA GB300 NVL72 systems; Siemens does not sell compute."},
        ],
    },
    {
        "type": "profit_pool",
        "title": "Where the electrical and thermal profit sits, and what 800 VDC and factory-built pods change",
        "caption": "Latest reported quarter: Siemens' fiscal fourth quarter in euros, peers' third quarter of 2026 in dollars, not converted. Segments are the most data-center-heavy each company discloses, not a market size; metrics differ (profit, operating profit, revenue). Siemens' content per megawatt is not sized: no source gives it.",
        "method": "Segment profit, operating profit or revenue from each company's own release; Modine's quarter is its fiscal second quarter to 30 September 2026.",
        "labels": {"layers": {"passive": "Electrical power chain", "active_system": "Thermal and integrated systems", "compute": "Compute"}, "shift": "800 VDC and factory-built pods"},
        "cites": ["S1", "S6", "S8", "S10", "S7", "S11", "S15", "S16"],
        "rows": [
            {"layer": "passive", "item": "Siemens Smart Infrastructure, fiscal fourth-quarter profit", "value": "1,468", "unit": "EUR million", "kind": "reported", "cpo_effect": "800 VDC designs aim to fold the medium-voltage transformer, low-voltage switchboard and distribution units into one block, the layers Siemens sells today"},
            {"layer": "passive", "item": "Schneider Energy Management, third-quarter revenue", "value": "9,615", "unit": "EUR million", "kind": "reported", "cpo_effect": ""},
            {"layer": "passive", "item": "Eaton Electrical Americas, quarter operating profit", "value": "$1.2 billion", "unit": "USD", "kind": "reported", "cpo_effect": ""},
            {"layer": "passive", "item": "Hubbell Electrical Solutions, quarter operating income", "value": "$168 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
            {"layer": "active_system", "item": "Vertiv, quarter adjusted operating profit", "value": "$1,087 million", "unit": "USD", "kind": "reported", "cpo_effect": "Factory-built pods move power and cooling integration from the site to the plant, favouring suppliers named in those ecosystems"},
            {"layer": "active_system", "item": "Modine Data Centers, quarter sales", "value": "$439.7 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
            {"layer": "compute", "item": "Siemens content per MW of AI capacity", "value": "Not sized: no source gives Siemens' revenue per megawatt", "unit": "EUR per MW", "kind": "unsized", "cpo_effect": ""},
        ],
    },
    {
        "type": "peers",
        "title": "Peers by layer",
        "caption": "Latest reported quarter. Passive here means the electrical power chain; active/system means thermal and integrated systems. Growth is year over year in each company's reporting currency, comparable or organic where given; revenue is not converted and the layers are not ranked against each other.",
        "method": "Comparable (Siemens) or organic growth where given; Modine's Data Centers growth is reported. Segment scope differs: Siemens Smart Infrastructure, Schneider Energy Management, Eaton, Hubbell and Modine are segments, the rest whole companies. Siemens and Johnson Controls are fiscal fourth quarters.",
        "labels": {"layers": {"passive": "Electrical power chain", "active_system": "Thermal and integrated systems"}},
        "cites": ["S1", "S6", "S7", "S8", "S9", "S10", "S11", "S12"],
        "rows": [
            {"company": "Siemens", "segment": "Smart Infrastructure", "layer": "passive", "currency": "EUR", "growth": 15, "growth_basis": "organic", "revenue": "€7,239 million", "note": "Fiscal fourth quarter; comparable growth, 16% reported"},
            {"company": "Schneider Electric", "segment": "Energy Management", "layer": "passive", "currency": "EUR", "growth": 18.8, "growth_basis": "organic", "revenue": "€9,615 million"},
            {"company": "Eaton", "segment": "Electrical Americas", "layer": "passive", "currency": "USD", "growth": 22, "growth_basis": "organic", "revenue": "$4.2 billion"},
            {"company": "Hubbell", "segment": "Electrical Solutions", "layer": "passive", "currency": "USD", "growth": 22, "growth_basis": "organic", "revenue": "$845 million"},
            {"company": "GE Vernova", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 18, "growth_basis": "organic", "revenue": "$12.6 billion"},
            {"company": "Vertiv", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 55, "growth_basis": "organic", "revenue": "$4,313 million"},
            {"company": "Modine", "segment": "Data Centers", "layer": "active_system", "currency": "USD", "growth": 95, "growth_basis": "reported", "revenue": "$439.7 million"},
            {"company": "Johnson Controls", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 12, "growth_basis": "organic", "revenue": "$7.1 billion", "note": "Fiscal fourth quarter"},
        ],
    },
    {
        "type": "signal_velocity",
        "title": "Signal velocity, weighted",
        "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. Headlines about Siemens Energy and Siemens Healthineers are excluded. December is excluded because the window holds three days of it.",
        "method": "Each distinct headline is weighted by source tier: issuer or partner release or filing 1.0, named trade or business publisher 0.6, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.",
        "cites": ["S13"],
        "rows": vel_rows,
    },
]

unit_economics = {
    "metrics": [
        {"key": "incremental_margin", "label": "Incremental profit margin, Smart Infrastructure, fiscal 2026 against 2025, reported", "value": "18.7%", "kind": "derived", "formula": "(4,899 - 4,506) / (25,088 - 22,989)", "cites": ["S1"]},
        {"key": "incremental_margin", "label": "Incremental profit margin, Smart Infrastructure, fiscal 2026 against 2025, excluding the prior-year wiring accessories gain", "value": "33.7%", "kind": "derived", "formula": "(4,899 - (4,506 - 315)) / (25,088 - 22,989)", "cites": ["S1", "S3"]},
        {"key": "incremental_margin", "label": "Incremental profit margin, Smart Infrastructure, fourth quarter against the prior-year quarter", "value": "30.5%", "kind": "derived", "formula": "(1,468 - 1,166) / (7,239 - 6,248)", "cites": ["S1"]},
        {"key": "incremental_margin", "label": "Incremental profit margin, Digital Industries, fourth quarter against the prior-year quarter", "value": "69.3%", "kind": "derived", "formula": "(1,170 - 779) / (5,594 - 5,030); helped by lower severance", "cites": ["S1"]},
        {"key": "incremental_margin", "label": "Incremental profit margin implied by Smart Infrastructure's fiscal 2027 guidance midpoints", "value": "23.9%", "kind": "estimate", "formula": "(20.0% x 25,088 x 1.12 - 4,899) / (25,088 x 0.12); midpoints of 11% to 13% growth and 19.5% to 20.5% margin, comparable growth applied to reported revenue", "cites": ["S1"]},
        {"key": "capex_to_sales", "label": "Group additions to intangible assets and property, plant and equipment over revenue, fiscal 2026", "value": "3.08%", "kind": "derived", "formula": "2,570 / 83,372; Siemens does not report capital spending by segment", "cites": ["S1"]},
        {"key": "incremental_roic", "label": "Incremental pre-tax return on net capital employed, Smart Infrastructure, fiscal 2026", "value": "~140%", "kind": "estimate", "formula": "(4,899 - 4,506) / (6,990 - 6,709); same-period basis, before tax, year-end capital employed", "cites": ["S1"]},
        {"key": "other", "label": "Pre-tax profit over net capital employed, Smart Infrastructure, fiscal 2026", "value": "70.1%", "kind": "derived", "formula": "4,899 / 6,990", "cites": ["S1"]},
        {"key": "customer_funding", "label": "Group inflow from contract liabilities over group capital spending, fiscal 2026", "value": "0.60 times", "kind": "derived", "formula": "1,552 / 2,570; includes Mobility's rail contracts", "cites": ["S1"]},
        {"key": "other", "label": "Free cash flow over profit, Smart Infrastructure, fiscal 2026", "value": "97.8%", "kind": "derived", "formula": "4,793 / 4,899", "cites": ["S1"]},
        {"key": "other", "label": "Return on capital employed, Siemens group, fiscal 2026 (company basis)", "value": "14.1%", "kind": "reported", "formula": "", "cites": ["S1"]},
    ],
    "absorption": [
        {"scenario": "Revenue -10% against fiscal 2026, profit falls at the fourth-quarter incremental margin", "sales": "€22,579 million", "net_income": "€4,134 million", "margin": "18.3% (est.)", "kind": "estimate"},
        {"scenario": "Revenue -20% against fiscal 2026, profit falls at the fourth-quarter incremental margin", "sales": "€20,070 million", "net_income": "€3,370 million", "margin": "16.8% (est.)", "kind": "estimate"},
        {"scenario": "Revenue +12% (guidance midpoint), profit grows at the full-year reported incremental margin", "sales": "€28,099 million", "net_income": "€5,463 million", "margin": "19.4% (est.)", "kind": "estimate"},
    ],
    "verdict": ("Smart Infrastructure earns high incremental returns on little capital: about 30.5% incremental "
                "margin in the fourth quarter, about 33.7% for the year once the prior-year gain is removed, and "
                "pre-tax profit equal to about 70.1% of its capital employed. Siemens publishes no cost of capital "
                "and no segment capital spending, so we make no claim on value creation beyond these ratios. The "
                "test is fiscal 2027: at the full-year reported incremental margin of 18.7%, guidance growth would "
                "produce a margin of about 19.4%, below the 19.5% to 20.5% range, so the plan needs the higher "
                "incremental margins of the second half to continue while new capacity is added."),
    "cites": ["S1", "S3", "S5"],
}

take = {
    "position": ("We think Siemens Smart Infrastructure is a high-quality but diluted way to own AI-era electrical "
                 "demand: data center orders are growing far faster than revenue and margins hold near 20% on little "
                 "capital, but revenue growth trails the electrical peer median, data centers are roughly 6% of "
                 "group revenue on our estimate, and fiscal 2027 capacity spending will test incremental margins."),
    "basis": ("Fourth-quarter Smart Infrastructure orders up 39% comparable against revenue up 15%; a record backlog "
              "of €25.1bn; an incremental margin of 30.5% in the fourth quarter and about 33.7% for the year excluding "
              "the prior-year gain; group capital spending of about 3.08% of revenue; guidance of 11% to 13% "
              "comparable growth at a 19.5% to 20.5% margin. Confidence is moderate because Siemens gives no euro "
              "value for data center orders and reports capital spending only for the group. This is market "
              "intelligence, not investment advice."),
    "confidence": "moderate",
    "personas": [
        {"persona": "hyperscale_procurement",
         "implication": ("Smart Infrastructure's record €25.1bn backlog and a book-to-bill of 1.20 mean switchgear "
                         "and e-house lead times are unlikely to ease until new capacity lands, so reserve 2027 slots now. "
                         "Treat the claim of up to 50% faster deployment of power infrastructure from prefabricated "
                         "modules as a ceiling to be proven on your own sites."),
         "cites": ["S5", "S14"]},
        {"persona": "institutional_investors",
         "implication": ("Underwrite Smart Infrastructure on its 30.5% fourth-quarter incremental margin and free "
                         "cash flow near 97.8% of profit, but note that guidance midpoints imply only about 23.9% "
                         "incremental margin while capital spending rises. The Siemens Healthineers spin-off during "
                         "fiscal 2027 will make Smart Infrastructure a larger share of the group."),
         "cites": ["S1", "S5"]},
        {"persona": "competing_vendors",
         "implication": ("Siemens grew Smart Infrastructure revenue 15% comparable against 22% at Eaton's "
                         "Electrical Americas, but its orders rose 39%, so expect double-digit revenue growth to persist as "
                         "the backlog converts. Siemens is not among the DSX POD participants NVIDIA named, which is an "
                         "opening for vendors already inside factory-built pod designs."),
         "cites": ["S1", "S8", "S15"]},
    ],
}

change_view = [
    {"title": "Data center orders cool before new capacity fills",
     "text": ("Siemens is adding Smart Infrastructure capacity on the strength of triple-digit data center order "
              "growth. If orders fall back and revenue drops 10%, profit falling at the fourth-quarter incremental "
              "margin would leave about €4,134 million at an 18.3% margin, below the 19.5% to 20.5% guidance range.")},
    {"title": "The fourth-quarter margin proves to be one-off",
     "text": ("Tariff refunds in the U.S. added about +50bps to the fourth-quarter margin. If underlying margins "
              "settle nearer 19.8% and the full-year reported incremental margin of 18.7% persists, guidance growth "
              "would deliver a margin of about 19.4%, and the case for operating leverage weakens.")},
    {"title": "800 VDC and factory-built pods bypass Siemens",
     "text": ("800 VDC designs aim to replace the transformer, switchboard and distribution units Siemens sells, and "
              "the DSX POD participants NVIDIA named include Eaton, Schneider Electric and Vertiv but not Siemens. If hyperscalers "
              "standardise on those designs quickly, Siemens' content per megawatt falls in its fastest-growing "
              "products.")},
]

watch = [
    {"when": "December 18, 2026, comparable fiscal 2026 key figures", "date": "2026-12-18", "estimated": False,
     "trigger": "Siemens publishes fiscal 2026 figures excluding Siemens Healthineers. The restated base sets the starting point for the 9% to 11% group growth guidance and shows Smart Infrastructure's weight in the remaining group.",
     "cites": ["S5", "S1"]},
    {"when": "Mid-February 2027, first-quarter fiscal 2027 results", "date": "2027-02-12", "estimated": True,
     "trigger": "Whether Smart Infrastructure orders stay above the €7,173 million of a year earlier and the margin holds within 19.5% to 20.5% without the U.S. tariff refunds.",
     "cites": ["S4", "S1"]},
    {"when": "Early 2027, NVIDIA DSX POD partner deliveries", "date": "2027-03-31", "estimated": True,
     "trigger": "Whether factory-built pods ship with rival power equipment inside, and whether Siemens' own e-house blueprint wins comparable designs.",
     "cites": ["S15", "S14"]},
    {"when": "During fiscal 2027, Siemens Healthineers spin-off", "date": "2027-09-30", "estimated": True,
     "trigger": "Whether the direct spin-off completes and Siemens deconsolidates Siemens Healthineers, leaving a group more weighted to Smart Infrastructure and Digital Industries.",
     "cites": ["S1"]},
]

sources = [
    {"id": "S1", "title": "Siemens earnings release, fourth quarter fiscal 2026", "url": "https://assets.new.siemens.com/siemens/assets/api/uuid:16651110-e5c9-4b73-91bd-e6fa7217c75f/2026-q4-earnings-release-en.pdf", "date": "2026-11-12", "tier": "VRF", "used_for": "Fourth-quarter and full-year segment figures, outlook, key figures, balance sheet and cash flow"},
    {"id": "S2", "title": "Siemens earnings release, third quarter fiscal 2026", "url": "https://assets.new.siemens.com/siemens/assets/api/uuid:a659b574-caac-4ea1-a94f-a9d624fe0b7f/2026-q3-earnings-release-en.pdf", "date": "2026-08-06", "tier": "VRF", "used_for": "Third-quarter segment figures, data center wins, order backlog"},
    {"id": "S3", "title": "Siemens earnings release, second quarter fiscal 2026", "url": "https://assets.new.siemens.com/siemens/assets/api/uuid:6e946435-a71f-4654-a2bc-52340bc20104/2026-q2-earnings-release-en.pdf", "date": "2026-05-13", "tier": "VRF", "used_for": "Second-quarter segment figures, the prior-year wiring accessories gain, order backlog"},
    {"id": "S4", "title": "Siemens earnings release, first quarter fiscal 2026", "url": "https://assets.ctfassets.net/17si5cpawjzf/1liUz1NDLySSAIx9eMEu9D/26247a6526b6e3e9e2a4cf3e3549363e/2026-q1-earnings-release-en.pdf", "date": "2026-02-12", "tier": "VRF", "used_for": "First-quarter segment figures, data center wins, order backlog"},
    {"id": "S5", "title": "Siemens investor presentation, fourth quarter fiscal 2026", "url": "https://assets.new.siemens.com/siemens/assets/api/uuid:64b5e0a6-c95f-4336-ad18-74aa6a4553ab/2026-q4-presentation-en.pdf", "date": "2026-11-12", "tier": "VRF", "used_for": "Data center order growth, Smart Infrastructure backlog, business and regional growth, verticals, fiscal 2027 assumptions"},
    {"id": "S6", "title": "Schneider Electric third quarter 2026 revenues release", "url": "https://www.se.com/ww/en/assets/pdf/release-Q3-revenues-2026", "date": "2026-10-16", "tier": "VRF", "used_for": "Peer: Energy Management revenue and organic growth"},
    {"id": "S7", "title": "Vertiv third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: sales, organic growth and adjusted operating profit"},
    {"id": "S8", "title": "Eaton third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000037/etn09302026exhibit99.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer: Electrical Americas sales, organic growth and operating profit"},
    {"id": "S9", "title": "GE Vernova third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1996810/000199681026000162/gevpressrelease3q26.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: revenue and organic growth"},
    {"id": "S10", "title": "Hubbell third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/48898/000162828026067421/exhibit991_10272026.htm", "date": "2026-10-27", "tier": "VRF", "used_for": "Peer: Electrical Solutions sales, organic growth and operating income"},
    {"id": "S11", "title": "Modine second quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/67347/000110465926122032/mod-ex99d1.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer: Data Centers segment sales and growth"},
    {"id": "S12", "title": "Johnson Controls fourth quarter fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/833444/000083344426000101/q4exh991xq4fy26earningsrel.htm", "date": "2026-10-27", "tier": "VRF", "used_for": "Peer: sales and organic growth"},
    {"id": "S13", "title": "Faraday evidence pack: Siemens, distinct headlines per month, tier-weighted", "url": "faraday:evidence-pack/f399ea3c-d7a5-4892-9b03-f2d534f9351b", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and co-mention counts (counts only)"},
    {"id": "S14", "title": "DCNN: Siemens, NVIDIA, STULZ develop 100MW AI data centre blueprint", "url": "https://dcnnmagazine.com/build/architecture/siemens-nvidia-stulz-develop-100mw-ai-data-centre-blueprint/", "date": "2026-12-01", "tier": "SRC", "used_for": "Reference architecture, Siemens' scope and the deployment-speed claim"},
    {"id": "S15", "title": "Converge Digest: NVIDIA's factory-built DSX POD targets 14-day deployment", "url": "https://convergedigest.com/nvidia-dsx-pod-vera-rubin-ai-factory-14-day-deployment/", "date": "2026-10-21", "tier": "SRC", "used_for": "Factory-built AI factory reference design and named partners"},
    {"id": "S16", "title": "Converge Digest: Vantage reserves more than 1 GW of Heron 800 VDC power", "url": "https://convergedigest.com/vantage-heron-1gw-800-vdc-power-capacity/", "date": "2026-10-21", "tier": "SRC", "used_for": "800 VDC architecture and the equipment it may replace"},
]

D = lambda value, formula, *inputs: {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
derived = [
    D("18.7%", "(4899 - 4506) / (25088 - 22989)", ("4,899", "S1"), ("4,506", "S1"), ("25,088", "S1"), ("22,989", "S1")),
    D("33.7%", "(4899 - (4506 - 315)) / (25088 - 22989)", ("4,899", "S1"), ("4,506", "S1"), ("€315 million", "S3"), ("25,088", "S1"), ("22,989", "S1")),
    D("30.5%", "(1468 - 1166) / (7239 - 6248)", ("1,468", "S1"), ("1,166", "S1"), ("7,239", "S1"), ("6,248", "S1")),
    D("69.3%", "(1170 - 779) / (5594 - 5030)", ("1,170", "S1"), ("779", "S1"), ("5,594", "S1"), ("5,030", "S1")),
    D("23.9%", "((19.5 + 20.5) / 2 / 100 * 25088 * (1 + (11 + 13) / 2 / 100) - 4899) / (25088 * (11 + 13) / 2 / 100)", ("19.5%", "S1"), ("20.5%", "S1"), ("11%", "S1"), ("13%", "S1"), ("25,088", "S1"), ("4,899", "S1")),
    D("20.0%", "(19.5 + 20.5) / 2", ("19.5%", "S1"), ("20.5%", "S1")),
    D("3.08%", "2570 / 83372", ("2,570", "S1"), ("83,372", "S1")),
    D("~140%", "(4899 - 4506) / (6990 - 6709)", ("4,899", "S1"), ("4,506", "S1"), ("6,990", "S1"), ("6,709", "S1")),
    D("70.1%", "4899 / 6990", ("4,899", "S1"), ("6,990", "S1")),
    D("0.60 times", "1552 / 2570", ("1,552", "S1"), ("2,570", "S1")),
    D("97.8%", "4793 / 4899", ("4,793", "S1"), ("4,899", "S1")),
    D("1.25 times", "31373 / 25088", ("31,373", "S1"), ("25,088", "S1")),
    D("€4,191 million", "4506 - 315", ("4,506", "S1"), ("€315 million", "S3")),
    D("18.2%", "(4506 - 315) / 22989", ("4,506", "S1"), ("€315 million", "S3"), ("22,989", "S1")),
    D("€393 million", "4899 - 4506", ("4,899", "S1"), ("4,506", "S1")),
    D("€2,099 million", "25088 - 22989", ("25,088", "S1"), ("22,989", "S1")),
    D("€281 million", "6990 - 6709", ("6,990", "S1"), ("6,709", "S1")),
    D("19.8%", "20.3 - 0.5", ("20.3%", "S1"), ("+50bps", "S5")),
    D("€5.0 billion", "0.2 * 25088 / 1000", ("20%", "S5"), ("25,088", "S1")),
    D("roughly 6%", "0.2 * 25088 / 83372", ("20%", "S5"), ("25,088", "S1"), ("83,372", "S1")),
    D("12%", "(11 + 13) / 2", ("11%", "S1"), ("13%", "S1")),
    D("€22,579 million", "25088 * 0.9", ("25,088", "S1")),
    D("€4,134 million", "4899 - (1468 - 1166) / (7239 - 6248) * 25088 * 0.1", ("4,899", "S1"), ("1,468", "S1"), ("1,166", "S1"), ("7,239", "S1"), ("6,248", "S1"), ("25,088", "S1")),
    D("18.3%", "(4899 - (1468 - 1166) / (7239 - 6248) * 25088 * 0.1) / (25088 * 0.9)", ("4,899", "S1"), ("1,468", "S1"), ("1,166", "S1"), ("7,239", "S1"), ("6,248", "S1"), ("25,088", "S1")),
    D("€20,070 million", "25088 * 0.8", ("25,088", "S1")),
    D("€3,370 million", "4899 - (1468 - 1166) / (7239 - 6248) * 25088 * 0.2", ("4,899", "S1"), ("1,468", "S1"), ("1,166", "S1"), ("7,239", "S1"), ("6,248", "S1"), ("25,088", "S1")),
    D("16.8%", "(4899 - (1468 - 1166) / (7239 - 6248) * 25088 * 0.2) / (25088 * 0.8)", ("4,899", "S1"), ("1,468", "S1"), ("1,166", "S1"), ("7,239", "S1"), ("6,248", "S1"), ("25,088", "S1")),
    D("€28,099 million", "25088 * 1.12", ("25,088", "S1"), ("11%", "S1"), ("13%", "S1")),
    D("€5,463 million", "4899 + (4899 - 4506) / (25088 - 22989) * 25088 * 0.12", ("4,899", "S1"), ("4,506", "S1"), ("25,088", "S1"), ("22,989", "S1")),
    D("19.4%", "(4899 + (4899 - 4506) / (25088 - 22989) * 25088 * 0.12) / (25088 * 1.12)", ("4,899", "S1"), ("4,506", "S1"), ("25,088", "S1"), ("22,989", "S1")),
    D("6.3 times", "71.95 / 11.4", ("71.95", "S13"), ("11.4", "S13")),
    D("5.5 times", "63.25 / 11.4", ("63.25", "S13"), ("11.4", "S13")),
    D("71.5%", "280.65 / 392.65", ("280.65", "S13"), ("392.65", "S13")),
    D("6.4%", "25.25 / 392.65", ("25.25", "S13"), ("392.65", "S13")),
    D("1.20", "8665 / 7239", ("8,665", "S1"), ("7,239", "S1")),
]

spec = {
    "company_uid": "cmp_1c8491a30d62d3d3",
    "title": "Siemens: data centers turn Smart Infrastructure into the group's growth engine",
    "subtitle": "Company briefing · Smart Infrastructure and Digital Industries · Electrification, buildings and automation",
    "punchline": punchline,
    "tier": "standard",
    "as_of": "2026-12-03",
    "byline": "Faraday Intelligence",
    "thesis": thesis,
    "logo": None,
    "tiles": tiles,
    "sections": sections,
    "figures": figures,
    "take": take,
    "unit_economics": unit_economics,
    "change_view": change_view,
    "watch": watch,
    "sources": sources,
    "derived": derived,
    "change_log": "v1, 2026-12-03: BL4-10 spec written from BL4 evidence pack f399ea3c-d7a5-4892-9b03-f2d534f9351b and Siemens' own quarterly earnings releases and investor presentation (PDF, siemens.com).",
}

# ------------------------------------------------- automatic identity entries for "€N million/billion"
NUM = re.compile(r"(?<![A-Za-z0-9_.,])€\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?(million|billion|bn)(?![A-Za-z0-9_])")
bare_re = lambda s: re.compile(r"(?<![A-Za-z0-9_.,])" + re.escape(s) + r"(?![A-Za-z0-9_]|[.,]\d)")
explicit = {d["value"] for d in derived}
def scan(text, cites):
    for m in NUM.finditer(text):
        full = m.group(0)
        base = m.group(1) + (m.group(2) or "")
        if full in explicit:
            continue
        # skip if the scaled form is printed in a cited source
        scaled_in = False
        for c in cites:
            t = EV.get(c, "")
            for m2 in NUM.finditer(t.replace("€ ", "€")):
                if (m2.group(1) + (m2.group(2) or "")).replace(",", "") == base.replace(",", "") and m2.group(3)[0] == m.group(3)[0]:
                    scaled_in = True
        if scaled_in:
            continue
        for c in cites:
            if bare_re(base).search(EV.get(c, "")):
                derived.append(D(full, base.replace(",", ""), (base, c)))
                explicit.add(full)
                break
        else:
            print("UNCOVERED:", full, cites)

for t in tiles: scan(t["value"] + " " + t["label"], t["cites"])
for s in sections:
    for p in s["paragraphs"]: scan(p["text"], p["cites"])
for f in figures:
    for r in f["rows"]: scan(json.dumps(r, ensure_ascii=False), f["cites"])
for p in take["personas"]: scan(p["implication"], p["cites"])
for w in watch: scan(w["when"] + " " + w["trigger"], w["cites"])
for a in unit_economics["absorption"]: scan(a["sales"] + " " + a["net_income"], unit_economics["cites"])
scan(unit_economics["verdict"], unit_economics["cites"])
for m in unit_economics["metrics"]: scan(m["label"] + " " + m["value"], m["cites"])
scan(take["position"] + " " + take["basis"], [s["id"] for s in sources])

json.dump(spec, open(OUT, "w"), ensure_ascii=False, indent=1)
print("derived entries:", len(derived))
