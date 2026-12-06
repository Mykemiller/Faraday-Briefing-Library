# Build spec.json for the Nscale BL4 company briefing (Standard tier, as_of 2026-12-05).
import json, os

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '..', 'spec.json')
vel = json.load(open(os.path.join(D, 'velocity.json')))

def P(text, cites):
    return {"text": text, "cites": cites}

def dv(value, formula, inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}

S1 = "S1"

spec = {
    "company_uid": "cmp_1cc31ddab4cfb12a",
    "title": "Nscale: a hyperscale order book on a start-up's balance sheet",
    "subtitle": "The British AI cloud has signed Microsoft and Anthropic; now it has to fund the build",
    "punchline": "Nscale has won the customers but not yet the capital. Until the West Virginia financing closes, treat its $105.8 billion backlog as a funding test, not as delivered capacity.",
    "tier": "standard",
    "as_of": "2026-12-05",
    "byline": "Faraday Intelligence",
    "thesis": ("Nscale has signed far more than it has built: $105.8 billion of contracted value against $6.4 billion active, "
               "with Microsoft and Anthropic behind most of it. The contracts are take-or-pay, but delivering them needs about "
               "$31 billion of capital at one West Virginia campus alone, and none of that financing is yet committed. The "
               "backlog's value now depends on Nscale's access to capital more than on demand."),
    "tiles": [
        {"value": "$105.8 billion", "label": "Active and contracted total contract value under take-or-pay contracts; $6.4 billion of it is active", "cites": [S1]},
        {"value": "$307.5 million", "label": "Revenue for the nine months to September 2026, a preliminary estimate, against $21.3 million a year earlier", "cites": [S1]},
        {"value": "$24.0 billion", "label": "Technology equipment purchase commitments outstanding at 30 June 2026, against $1.5 billion of cash", "cites": [S1]},
        {"value": "-93.4%", "label": "Incremental Adjusted EBITDA margin, nine months of 2026 over 2025 (Faraday arithmetic)", "cites": [S1]},
    ],
    "sections": [
        {
            "heading": "The order book: contracted demand, mostly from two buyers",
            "kicker": "Take-or-pay contracts worth many times what is live today, with ceilings on the largest.",
            "paragraphs": [
                P("Nscale's registration statement, amended on 12 November, puts its long-term take-or-pay contracts at approximately "
                  "$6.4 billion of active and $105.8 billion of active and contracted total contract value, against $0.5 billion and "
                  "$38.0 billion at the end of 2025. Contract value has risen about 2.8 times in less than a year. Only about 6.0% of it "
                  "is live: the rest begins when GPU clusters are delivered, because contract terms commence on successful delivery. "
                  "The weighted average contract life is approximately 5.7 years, and upfront customer prepayments average approximately "
                  "20% of contract value, which would be about $21.2 billion across the whole book.", [S1]),
                P("Two buyers dominate. Between September 2025 and April 2026 Microsoft signed statements of work providing for payments "
                  "of up to approximately $43.8 billion through December 2033, before optional extensions. One statement of work valued at "
                  "$3.22 billion was later terminated after the local power provider at Loughton, in Essex, withdrew the connection date, "
                  "which leaves about $40.6 billion. On 25 August Anthropic signed GPU services agreements for dedicated Vera Rubin capacity "
                  "at the Monarch Compute Campus in West Virginia, providing for aggregate payments of up to approximately $44.6 billion. "
                  "Figure, the humanoid robotics company, added a contract worth approximately $3.5 billion, half of it paid in Figure's "
                  "own equity.", [S1]),
                P("Each headline value is a ceiling. The Microsoft amounts are 'up to' figures subject to delivery and availability of service "
                  "requirements, and the Anthropic total is also 'up to'. If both ran to their ceilings, the two customers would account for "
                  "about $85.2 billion, roughly 80.5% of the stated contract book. Concentration already shows in revenue: the largest "
                  "customer accounted for 52% of revenue in the first half of 2026 and 73% in 2025, and Nscale expects that 2025 customer to "
                  "fall below 20% of revenue in 2026 as larger contracts start.", [S1]),
                P("The Microsoft relationship has edges. Benzinga reported that Microsoft terminated its anchor agreement for a 50-megawatt "
                  "site in Loughton after the expected grid connection slipped into the 2030s, and Data Center Dynamics reported that "
                  "Microsoft declined an option for expanded compute at an Nscale-owned site in Texas. W.Media, citing the Financial Times, "
                  "reported that the option would have more than doubled the existing agreement for capacity in Texas and West Virginia. "
                  "Nscale says the Loughton termination had no impact on any other statement of work.", ["S11", "S9", "S10", S1]),
            ],
        },
        {
            "heading": "The numbers",
            "kicker": "Revenue is rising fast from a small base; losses are rising faster in dollars.",
            "paragraphs": [
                P("Revenue was $140.6 million in the first six months of 2026, up 1,252% from $10.4 million a year earlier, and $33.0 "
                  "million for all of 2025, up 73% from $19.1 million. Preliminary estimates for the nine months to 30 September put revenue "
                  "at $307.5 million against $21.3 million, which implies about $166.9 million in the third quarter alone, more than the "
                  "whole first half. The nine-month figures are management estimates that KPMG has not audited, reviewed or compiled.", [S1]),
                P("The losses are larger and still widening in dollars. The estimated nine-month net loss was $1,691.9 million, after $433.3 "
                  "million a year earlier, and the operating loss was $837.5 million. The third quarter implies a net loss of about $671.8 "
                  "million. Much of the gap below the operating line is financing: a $629.9 million loss on fair value adjustments and $242.2 "
                  "million of net interest expense over nine months. Depreciation and amortization of $339.8 million already exceeded "
                  "nine-month revenue.", [S1]),
                P("On management's adjusted measures the trend is better. Adjusted EBITDA margin was -142% in the first half of 2026 and -94% "
                  "for the estimated nine months, which implies about -54.1% in the third quarter. Adjusted operating loss margin moved from "
                  "-199% in the first half to -147% over nine months. Nscale argues that its cost base is largely fixed, so Adjusted EBITDA "
                  "margin should rise materially as contracted deployments become fully operational.", [S1]),
            ],
        },
        {
            "heading": "Unit economics: a build funded by prepayments, debt and equity",
            "kicker": "Capital spending runs at many times revenue; customers have paid for most of it so far.",
            "paragraphs": [
                P("Nscale spent $3,230.1 million on property and equipment in the first half of 2026, about 23.0x its revenue for the "
                  "period, after $621.4 million in 2025, about 18.8x. Those ratios say little on their own: the spending buys capacity for "
                  "contracts that have not started. The useful question is who pays. In the first half customers made upfront prepayments "
                  "of $2.3 billion, equal to about 71.2% of capital spending, which is why operating cash flow was $1,686.1 million despite "
                  "the losses; equity issuance added $1,676.4 million.", [S1]),
                P("The obligations ahead are of a different order. At 30 June Nscale had outstanding purchase commitments of $24.0 billion "
                  "for technology equipment not yet delivered and $3.5 billion of construction commitments, payable primarily through 2026 "
                  "and 2027, against $1.5 billion of cash. For Building 1 at Monarch alone it expects data center and power capital spending "
                  "of approximately $10 billion to $10.5 billion, plus approximately $21 billion to $22 billion for GPUs and other compute, "
                  "or about $31 billion to $32.5 billion in all. It has not obtained binding commitments for any of the financing the "
                  "Anthropic agreements require, and states that it will be required to obtain additional financing to meet its forecast "
                  "obligations in 2027.", [S1]),
                P("On the increment the business still loses money. Comparing the first nine months of 2026 with 2025, revenue rose by $286.2 "
                  "million while Adjusted EBITDA fell by $267.3 million, an incremental Adjusted EBITDA margin of -93.4%. Over the twelve "
                  "months to June, the change in adjusted operating loss set against property and equipment spending gives an incremental "
                  "return on capital of about -7.0%, an estimate on management's adjusted measure. Nscale discloses no cost of capital, so "
                  "this briefing makes no accretion claim; the test is whether margins turn positive as contracted capacity starts billing.", [S1]),
            ],
        },
        {
            "heading": "Capacity and the value chain",
            "kicker": "Owned campuses come later; today's active capacity sits mostly in rented space.",
            "paragraphs": [
                P("Nscale aims to own the stack from power to software. As of the prospectus it had approximately 50,000 active GPUs and "
                  "461,000 active and contracted, seven active and ten contracted data center sites, and approximately 1.37 GW of active and "
                  "contracted capacity: 1 GW at owned sites, 200 MW at leased sites and 165 MW at colocation sites. Active capacity is "
                  "primarily colocation and leased deployments, while the substantial majority of contracted capacity is at wholly owned "
                  "sites; leased sites alone were approximately 15% of active and contracted megawatts in the first half.", [S1]),
                P("The largest single bet is the Monarch Compute Campus in Mason County, West Virginia, acquired with AIPCorp in March 2026: "
                  "an approximately 2,250-acre site with a power runway scalable to over 8 GWs of gross power, of which an initial 2 GWs of "
                  "gross power, or 1.37 GWs of IT load, is expected online by the first half of 2028. TechCrunch and Data Center Dynamics "
                  "reported at the turn of November that NVIDIA was weighing whether to backstop the project, with billions in credit guarantees.",
                  [S1, "S12", "S13"]),
                P("Execution so far has been quick. WiseVoter reported that Nscale turned a former Bitcoin mining shed in Ward County, Texas, "
                  "into a live AI data center for Microsoft in nine months, and Data Center Dynamics reported that the latest prospectus "
                  "showed two data centers and 25,000 GPUs brought online in 2.5 months. On 18 November Nscale said it had brought its first "
                  "Vera Rubin racks online, on Dell servers with factory-built, liquid-cooled networking racks.", ["S17", "S16", "S14"]),
            ],
        },
        {
            "heading": "Where Nscale plays",
            "kicker": "",
            "paragraphs": [
                P("On a campus Nscale plays in almost every layer. It originates power through its Energy & Power division, owns or leases "
                  "the shell, buys and runs the GPUs and networking, and sells cloud software on top, with the pending Anyscale acquisition adding a "
                  "workload layer used by machine learning engineers. It does not make chips, and at colocation sites it does not control "
                  "the facility. The architecture shift that matters is NVIDIA's Vera Rubin generation: Nscale says contracts signed in the "
                  "second half of 2026 priced significantly higher per MW than contracts for the same GPUs signed in the first half, and both "
                  "Microsoft's Portugal expansion of over 66,000 GPUs and the Anthropic campus are Vera Rubin deployments.", [S1]),
            ],
        },
        {
            "heading": "Against the peer set",
            "kicker": "",
            "paragraphs": [
                P("Nscale is the smallest of the GPU clouds by revenue and among the largest by contracted value. CoreWeave reported $3,661 "
                  "million of third-quarter revenue and Nebius $980.8 million, against Nscale's implied $166.9 million; Applied Digital, "
                  "which develops and leases data centers rather than renting GPUs, reported $341.9 million in its fiscal first quarter. The "
                  "full-stack clouds that are Nscale's customers and rivals at once are far larger: Microsoft's Azure revenue was $33,165 "
                  "million in the September quarter and Oracle's cloud infrastructure revenue $7.4 billion. No cited source gives a market "
                  "share for these segments, so the comparison is on revenue only.", ["S2", "S3", "S4", "S5", "S6", S1]),
            ],
        },
        {
            "heading": "Market dynamics",
            "kicker": "Attention peaked with the listing filing; the commentary has turned to financing.",
            "paragraphs": [
                P("Nscale filed for a New York Stock Exchange listing under the ticker NSCL on 18 September and a week later raised $3.36 "
                  "billion of pre-IPO convertible notes led by Third Point, with a further $1 billion committed by NVIDIA; in March it had "
                  "raised a $2 billion Series C at a $14.6 billion valuation, according to Converge Digest. Capacity framed the offering "
                  "as a $35bn IPO, and TechCrunch called it a test of Wall Street's appetite for concentrated AI bets, since the company "
                  "depends on Microsoft and Anthropic for most of its revenue.", ["S8", "S19", "S18"]),
                P("Faraday's weighted signal tracks that shift. Weighted volume rose from 3.75 in January to a peak of 63.55 in October and "
                  "eased to 39.75 in November. Market commentary outweighed operating news in March, May, June and September, most heavily in "
                  "September, at 29.6 against 10.9, when the filing and the financing dominated. In October and November operating news led "
                  "again, at 37.9 and 25.35, as the Microsoft decisions, the NVIDIA guarantee talks and the first Vera Rubin deployments "
                  "arrived.", ["S7"]),
                P("Nscale's own filing now frames the funding gap. It says it will be required to obtain additional financing for its "
                  "forecast obligations in 2027, and its preliminary balance sheet at 30 September showed total debt of $5,516.3 million "
                  "against cash of $3,575.9 million, up from $78.9 million of debt at the end of 2025. Grid access is the other constraint in "
                  "the UK, where Datacentre Review reported that the planned £2bn Essex data centre had been hit by grid delays.", [S1, "S20"]),
            ],
        },
    ],
    "figures": [],
    "take": {
        "position": ("We think Nscale has shown it can win frontier-lab and hyperscaler demand and deploy GPUs quickly, but its contract book "
                     "is a financing problem before it is a revenue stream. Treat it as a fast, highly leveraged builder whose contracts are "
                     "only as good as its next financing."),
        "basis": ("Active contract value is $6.4 billion of $105.8 billion; purchase commitments of $24.0 billion and Monarch's $31 billion "
                  "to $32.5 billion of planned capital spending compare with $1.5 billion of cash at 30 June; no binding financing yet exists "
                  "for the Anthropic agreements; the estimated nine-month net loss was $1,691.9 million on revenue of $307.5 million. "
                  "This is market intelligence, not investment advice."),
        "confidence": "moderate",
        "personas": [
            {"persona": "hyperscale_procurement",
             "implication": ("Nscale can stand up GPU capacity fast and will price new Vera Rubin capacity higher: it says contracts signed "
                             "in the second half of 2026 priced significantly above first-half contracts for the same GPUs. Before "
                             "committing, ask which site, whose power and whose financing sit behind your delivery date; a $3.22 billion "
                             "Microsoft statement of work has already been terminated after a grid connection was withdrawn."),
             "cites": [S1, "S9"]},
            {"persona": "institutional_investors",
             "implication": ("The equity case rests on turning $105.8 billion of contract value, only $6.4 billion of it active, into "
                             "billing capacity while funding $24.0 billion of equipment commitments. Watch financing closes and the "
                             "prepayment share, which covered about 71.2% of first-half capital spending; a lower share would raise the "
                             "external funding need directly."),
             "cites": [S1]},
            {"persona": "competing_vendors",
             "implication": ("For CoreWeave, Nebius and other GPU clouds, Nscale is a price-setter for frontier-lab capacity in Europe and "
                             "West Virginia rather than a large revenue rival yet: its implied third-quarter revenue of about $166.9 "
                             "million compares with CoreWeave's $3,661 million. Its sovereign European pitch, including the Nordic-Baltic "
                             "gigafactory consortium with Nokia and Telia, competes directly for EU-backed capacity."),
             "cites": [S1, "S2", "S15"]},
        ],
    },
    "unit_economics": {
        "audited_statements": True,
        "metrics": [
            {"key": "incremental_margin", "label": "Incremental Adjusted EBITDA margin, nine months of 2026 over 2025",
             "value": "-93.4%", "kind": "derived",
             "formula": "(-289.5 + 22.2) / (307.5 - 21.3) = -267.3 / 286.2; nine-month 2026 preliminary estimates against 2025 actuals, $ millions",
             "cites": [S1]},
            {"key": "incremental_margin", "label": "Adjusted EBITDA margin, third quarter 2026, implied",
             "value": "-54.1%", "kind": "derived",
             "formula": "(-289.5 + 199.2) / (307.5 - 140.6): nine-month estimate less first half, $ millions",
             "cites": [S1]},
            {"key": "capex_to_sales", "label": "Property and equipment purchases to revenue, first half 2026",
             "value": "23.0x", "kind": "derived", "formula": "3,230.1 / 140.6, $ millions", "cites": [S1]},
            {"key": "capex_to_sales", "label": "Property and equipment purchases to revenue, year 2025",
             "value": "18.8x", "kind": "derived", "formula": "621.4 / 33.0, $ millions", "cites": [S1]},
            {"key": "customer_funding", "label": "Upfront customer prepayments as a share of property and equipment purchases, first half 2026",
             "value": "71.2%", "kind": "derived", "formula": "2,300 / 3,230.1, $ millions", "cites": [S1]},
            {"key": "incremental_roic", "label": "Incremental return on capital, adjusted operating basis",
             "value": "-7.0% (est.)", "kind": "estimate",
             "formula": "(-279.6 + 19.2) / (621.4 - 113.7 + 3,230.1): change in adjusted operating loss, first half 2026 over first half 2025, over property and equipment purchases in the twelve months to June 2026, $ millions",
             "cites": [S1]},
            {"key": "funding_runway", "label": "Equity and debt capital raised since inception, as of the prospectus",
             "value": "more than $13.4 billion", "kind": "reported", "formula": "", "cites": [S1]},
        ],
        "absorption": [
            {"scenario": "Revenue -10% against the first half of 2026, costs held flat", "sales": "$126.5 million",
             "net_income": "-$213.3 million", "margin": "-168.5% (est.)", "kind": "estimate"},
            {"scenario": "Revenue +25% against the first half of 2026, costs held flat", "sales": "$175.8 million",
             "net_income": "-$164.1 million", "margin": "-93.3% (est.)", "kind": "estimate"},
        ],
        "verdict": ("Not yet value-accretive on the evidence, and not yet measurable. The increment is still loss-making at -93.4% on "
                    "Adjusted EBITDA, capital spending ran at about 23.0x first-half revenue, and the incremental return on capital is about "
                    "-7.0% on management's adjusted measure; Nscale publishes no cost of capital to test it against. What would prove the "
                    "build is Adjusted EBITDA margin turning positive as Microsoft and Anthropic capacity starts billing, with prepayments "
                    "continuing to cover most of the capital spending."),
        "cites": [S1],
    },
    "change_view": [
        {"title": "The Monarch financing does not close",
         "text": ("If qualifying financing for the Anthropic agreements is not obtained, the largest contract, up to about $44.6 billion, "
                  "is at risk, and the roughly $31 billion of campus spending it needs would have to be deferred or cut, the same lever "
                  "Nscale names in its going-concern assessment.")},
        {"title": "Deliveries slip",
         "text": ("Contract terms start only when clusters are delivered. On the absorption arithmetic, a revenue shortfall of one tenth "
                  "against the first half of 2026, with costs held flat, would take Adjusted EBITDA margin to about -168.5%, and grid "
                  "withdrawals of the Loughton kind would turn more of the book into terminated statements of work.")},
        {"title": "Concentration bites",
         "text": ("With Microsoft and Anthropic behind roughly 80.5% of stated contract value at their ceilings, a second declined option "
                  "or a renegotiated statement of work would shrink the book faster than mid-sized contracts, such as Figure's "
                  "approximately $3.5 billion, could replace it.")},
    ],
    "watch": [
        {"when": "By early 2027", "date": "2027-02-01", "estimated": True,
         "trigger": "Qualifying financing for the Anthropic agreements at Monarch. Nscale has no binding commitments yet and says it needs additional financing for its 2027 obligations.",
         "cites": [S1]},
        {"when": "4 February 2027, EuroHPC deadline", "date": "2027-02-04", "estimated": False,
         "trigger": "The AI Gigafactory Northern bid. Nokia, Nscale, Skeleton, Telia and Verda face the EuroHPC Lot 1 deadline for the Nordic-Baltic gigafactory tender.",
         "cites": ["S15"]},
        {"when": "Late 2027", "date": "2027-10-01", "estimated": True,
         "trigger": "Microsoft's Vera Rubin expansion at SIN02 in Portugal. Deployment of over 66,000 GPUs is due to start on an owned 200 MW campus.",
         "cites": [S1]},
        {"when": "First half of 2028", "date": "2028-06-30", "estimated": True,
         "trigger": "Monarch's first power. An initial 2 GWs of gross power is expected online at the campus that hosts Anthropic's capacity.",
         "cites": [S1]},
    ],
    "sources": [
        {"id": "S1", "title": "Nscale plc, Amendment No. 1 to Form S-1 registration statement", "url": "https://www.sec.gov/Archives/edgar/data/2110365/000119312526458722/ck0002110365-20261112.htm", "date": "2026-11-12", "tier": "VRF", "used_for": "Contract value, customer agreements, audited and interim financial statements, preliminary nine-month results, cash flows, commitments, capacity, financing"},
        {"id": "S2", "title": "CoreWeave third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1769628/000176962826000461/coreweave3q26earningspress.htm", "date": "2026-11-10", "tier": "VRF", "used_for": "Peer: revenue and growth"},
        {"id": "S3", "title": "Nebius third quarter 2026 results release (Form 6-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-1.htm", "date": "2026-11-12", "tier": "VRF", "used_for": "Peer: revenue and growth"},
        {"id": "S4", "title": "Applied Digital fiscal first quarter 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1144879/000114487926000057/apldq127earningsrelease.htm", "date": "2026-10-07", "tier": "VRF", "used_for": "Peer: revenue and growth"},
        {"id": "S5", "title": "Microsoft first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: Azure revenue and growth"},
        {"id": "S6", "title": "Oracle first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1341439/000119312526387905/orcl-ex99_1.htm", "date": "2026-09-10", "tier": "VRF", "used_for": "Peer: cloud infrastructure revenue and growth"},
        {"id": "S7", "title": "Faraday evidence pack: Nscale, distinct headlines per month, tier-weighted", "url": "faraday:evidence-pack/db235596-bfc6-4ad3-bbdc-fd784c0f9660", "date": "2026-12-05", "tier": "VRF", "used_for": "Signal velocity counts only"},
        {"id": "S8", "title": "Converge Digest: Nscale raises $3.36B ahead of IPO as NVIDIA commits $1B", "url": "https://convergedigest.com/nscale-3-36b-pre-ipo-financing-nvidia-1b/", "date": "2026-09-25", "tier": "SRC", "used_for": "Listing filing, pre-IPO financing, Series C"},
        {"id": "S9", "title": "Data Center Dynamics: Microsoft declined option for expanded compute contract in Texas with Nscale", "url": "https://www.datacenterdynamics.com/en/news/microsoft-declined-option-for-expanded-compute-contract-in-texas-with-nscale/", "date": "2026-11-05", "tier": "SRC", "used_for": "Microsoft Texas option"},
        {"id": "S10", "title": "W.Media: Microsoft reportedly reconsidering AI computing expansion deal with Nscale", "url": "https://w.media/microsoft-reportedly-reconsidering-ai-computing-expansion-deal-with-nscale/", "date": "2026-11-10", "tier": "SRC", "used_for": "Scope of the declined option"},
        {"id": "S11", "title": "Benzinga: Microsoft's AI data center misfire exposes a brutal reality", "url": "https://benzinga.com/markets/tech/26/10/62596402/microsoft-ai-data-center-misfire-exposes-brutal-reality", "date": "2026-10-27", "tier": "SRC", "used_for": "Loughton termination"},
        {"id": "S12", "title": "TechCrunch: Nvidia weighs playing the cosigner for Nscale's AI data center in West Virginia", "url": "https://techcrunch.com/2026/10/30/nvidia-weighs-playing-the-cosigner-for-nscales-ai-data-center-in-west-virginia/", "date": "2026-10-31", "tier": "SRC", "used_for": "NVIDIA guarantee talks"},
        {"id": "S13", "title": "Data Center Dynamics: Nvidia in talks to backstop Nscale's Monarch Compute Campus project for Anthropic", "url": "https://www.datacenterdynamics.com/en/news/nvidia-in-talks-to-backstop-nscales-monarch-compute-campus-project-for-anthropic-report/", "date": "2026-11-02", "tier": "SRC", "used_for": "NVIDIA guarantee talks"},
        {"id": "S14", "title": "Converge Digest: Dell liquid-cooled Spectrum-6 rack goes live at Nscale", "url": "https://convergedigest.com/dell-powerrack-liquid-cooled-networking-nscale/", "date": "2026-11-18", "tier": "SRC", "used_for": "First Vera Rubin racks, liquid-cooled networking"},
        {"id": "S15", "title": "Converge Digest: Nokia, Nscale and partners plan Nordic-Baltic AI gigafactory", "url": "https://convergedigest.com/nokia-nscale-ai-gigafactory-northern-eurohpc-bid/", "date": "2026-11-16", "tier": "SRC", "used_for": "Gigafactory consortium and EuroHPC deadlines"},
        {"id": "S16", "title": "Data Center Dynamics: Nscale brings online two data centers and 25,000 GPUs in 2.5 months", "url": "https://www.datacenterdynamics.com/en/news/nscale-brings-online-two-data-centers-and-25000-gpus-in-25-months/", "date": "2026-11-13", "tier": "SRC", "used_for": "Deployment pace"},
        {"id": "S17", "title": "WiseVoter: Nscale converts Texas steel shed into live AI data center for Microsoft", "url": "https://wisevoter.com/world/us/tx/2026/11/30/nscale-texas-steel-shed-ai-data-center", "date": "2026-11-30", "tier": "SRC", "used_for": "Ward County build"},
        {"id": "S18", "title": "TechCrunch: Nscale's IPO will test Wall Street's appetite for concentrated AI bets once again", "url": "https://techcrunch.com/2026/09/22/nscales-ipo-will-test-wall-streets-appetite-for-concentrated-ai-bets-once-again/", "date": "2026-09-22", "tier": "SRC", "used_for": "Customer concentration framing"},
        {"id": "S19", "title": "Capacity: What Microsoft's Texas decision means for Nscale's $35bn IPO", "url": "https://capacityglobal.com/news/what-microsofts-texas-decision-means-for-nscales-ipo/", "date": "2026-11-05", "tier": "SRC", "used_for": "IPO framing"},
        {"id": "S20", "title": "Datacentre Review: Nscale's £2bn Essex data centre hit by grid delays", "url": "https://datacentrereview.com/2026/07/nscales-2bn-essex-data-centre-hit-by-grid-delays/", "date": "2026-07-14", "tier": "SRC", "used_for": "UK grid delays"},
    ],
    "derived": [
        dv("2.8 times", "105.8 / 38.0", [("$105.8 billion", S1), ("$38.0 billion", S1)]),
        dv("6.0%", "6.4 / 105.8", [("$6.4 billion", S1), ("$105.8 billion", S1)]),
        dv("$21.2 billion", "0.20 * 105.8", [("20%", S1), ("$105.8 billion", S1)]),
        dv("$40.6 billion", "43.8 - 3.22", [("$43.8 billion", S1), ("$3.22 billion", S1)]),
        dv("$85.2 billion", "43.8 - 3.22 + 44.6", [("$43.8 billion", S1), ("$3.22 billion", S1), ("$44.6 billion", S1)]),
        dv("80.5%", "(43.8 - 3.22 + 44.6) / 105.8", [("$43.8 billion", S1), ("$3.22 billion", S1), ("$44.6 billion", S1), ("$105.8 billion", S1)]),
        dv("$166.9 million", "307.5 - 140.6", [("$307.5 million", S1), ("$140.6 million", S1)]),
        dv("-$671.8 million", "-1691.9 + 1020.1", [("-$1,691.9 million", S1), ("-$1,020.1 million", S1)]),
        dv("-671.8", "-1691.9 + 1020.1", [("-1,691.9", S1), ("-1,020.1", S1)]),
        dv("166.9", "307.5 - 140.6", [("307.5", S1), ("140.6", S1)]),
        dv("22.6", "33.0 - 10.4", [("$33.0 million", S1), ("$10.4 million", S1)]),
        dv("-392.9", "-761.8 + 368.9", [("-761.8", S1), ("-368.9", S1)]),
        dv("-54.1%", "(-289.5 + 199.2) / (307.5 - 140.6)", [("-289.5", S1), ("-199.2", S1), ("307.5", S1), ("140.6", S1)]),
        dv("-93.4%", "(-289.5 + 22.2) / (307.5 - 21.3)", [("-289.5", S1), ("-22.2", S1), ("307.5", S1), ("21.3", S1)]),
        dv("$286.2 million", "307.5 - 21.3", [("$307.5 million", S1), ("$21.3 million", S1)]),
        dv("$267.3 million", "289.5 - 22.2", [("$289.5 million", S1), ("$22.2 million", S1)]),
        dv("23.0x", "3230.1 / 140.6", [("3,230.1", S1), ("140.6", S1)]),
        dv("18.8x", "621.4 / 33.0", [("621.4", S1), ("33.0", S1)]),
        dv("71.2%", "2300 / 3230.1", [("$2.3 billion", S1), ("3,230.1", S1)]),
        dv("-7.0%", "(-279.6 + 19.2) / (621.4 - 113.7 + 3230.1)", [("-279.6", S1), ("-19.2", S1), ("621.4", S1), ("113.7", S1), ("3,230.1", S1)]),
        dv("$31 billion", "10 + 21", [("$10 billion", S1), ("$21 billion", S1)]),
        dv("$32.5 billion", "10.5 + 22", [("$10.5 billion", S1), ("$22 billion", S1)]),
        dv("$126.5 million", "140.6 * 0.9", [("$140.6 million", S1)]),
        dv("-$213.3 million", "-199.2 - 140.6 * 0.1", [("-$199.2 million", S1), ("$140.6 million", S1)]),
        dv("-168.5%", "(-199.2 - 140.6 * 0.1) / (140.6 * 0.9)", [("-199.2", S1), ("140.6", S1)]),
        dv("$175.8 million", "140.6 * 1.25", [("$140.6 million", S1)]),
        dv("-$164.1 million", "-199.2 + 140.6 * 0.25", [("-$199.2 million", S1), ("$140.6 million", S1)]),
        dv("-93.3%", "(-199.2 + 140.6 * 0.25) / (140.6 * 1.25)", [("-199.2", S1), ("140.6", S1)]),
        dv("168.2", "(3661 - 1365) / 1365 * 100", [("$3,661 million", "S2"), ("$1,365 million", "S2")]),
    ],
    "logo": None,
    "change_log": "v1, 2026-12-05: BL4-06 batch run (FDY-574); template v2; primary evidence from the 12 November 2026 S-1/A.",
}

layers_labels = {"layers": {"GPU clouds": "GPU clouds", "Full-stack hyperscale clouds": "Full-stack hyperscale clouds",
                            "AI data center developers": "AI data center developers"}}

spec["figures"] = [
    {"type": "agreements_timeline", "title": "Nscale's customer agreements and campus acquisitions",
     "caption": "Each row starts at the signing or acquisition date. Customer values are 'up to' ceilings or total contract values; no agreement here publishes a minimum annual purchase. A solid bar shows a disclosed term.",
     "cites": [S1, "S11"],
     "rows": [
         {"who": "Microsoft (statements of work)", "date": "2025-09", "value": "up to approximately $43.8 billion", "note": "Signed September 2025 to April 2026; runs through December 2033, before optional extensions", "start": "2025-09", "end": "2033-12", "kind": "customer"},
         {"who": "Monarch Compute Campus (AIPCorp)", "date": "2026-03", "value": "$131.1 million, net of cash acquired", "note": "Mason County, West Virginia; power runway to over 8 GWs of gross power", "start": None, "end": None, "kind": "capex"},
         {"who": "SIN02, Portugal", "date": "2026-04", "value": "$96.8 million, net of cash acquired", "note": "200 MW powered land site for Microsoft's Vera Rubin expansion", "start": None, "end": None, "kind": "capex"},
         {"who": "Figure AI", "date": "2026-08", "value": "approximately $3.5 billion", "note": "Half paid in cash and half in Figure equity", "start": None, "end": None, "kind": "customer"},
         {"who": "Anthropic", "date": "2026-08", "value": "up to approximately $44.6 billion", "note": "Dedicated Vera Rubin capacity at Monarch; financing not yet committed", "start": None, "end": None, "kind": "customer"},
         {"who": "Microsoft (Loughton statement of work)", "date": "2026-10", "value": "$3.22 billion, terminated", "note": "Power provider withdrew the connection date at the 50-megawatt Essex site", "start": None, "end": None, "kind": "customer"},
     ]},
    {"type": "financials", "title": "Nscale revenue and net loss by period",
     "caption": "$ millions. Periods differ in length because Nscale reports no quarterly history: 2024 and 2025 are audited years, the half-years are interim statements, and the third quarter is implied by the preliminary nine-month estimate less the first half (unaudited, not reviewed).",
     "cites": [S1],
     "rows": [
         {"period": "Year 2024", "sales": 19.1, "net_income": -78.2},
         {"period": "H1 2025", "sales": 10.4, "net_income": -368.9},
         {"period": "H2 2025 (derived)", "sales": 22.6, "net_income": -392.9},
         {"period": "H1 2026", "sales": 140.6, "net_income": -1020.1},
         {"period": "Q3 2026 (preliminary, derived)", "sales": 166.9, "net_income": -671.8},
     ]},
    {"type": "unit_economics_bridge", "title": "From margin to capital: the unit economics bridge",
     "caption": "Left: Adjusted EBITDA margin by period and on the nine-month increment. Centre: first-half 2026 property and equipment purchases against customer prepayments and equity raised. Right: Adjusted EBITDA if revenue moves against the first half of 2026 and costs stay flat (estimates).",
     "method": "Adjusted EBITDA and margins are Nscale's non-GAAP measures as reported; increments and the third quarter are Faraday arithmetic on reported and preliminary figures. The scenarios hold the first-half cost base flat.",
     "cites": [S1],
     "labels": {"series": {"sales": "Revenue", "net_income": "Adjusted EBITDA"}, "margin": "Adjusted EBITDA margin",
                "funding": "Prepayments and equity", "capital_head": "Capital: capex vs prepayments and equity",
                "absorption_head": "Absorption: margin if revenue moves"},
     "rows": [
         {"panel": "margin", "label": "H1 2025", "value": "-147%", "kind": "reported"},
         {"panel": "margin", "label": "H1 2026", "value": "-142%", "kind": "reported"},
         {"panel": "margin", "label": "Increment, nine months", "value": "-93.4%", "kind": "derived"},
         {"panel": "margin", "label": "Q3 2026, implied", "value": "-54.1%", "kind": "derived"},
         {"panel": "capital", "role": "capex", "label": "Property and equipment purchases, H1 2026", "value": "$3,230.1 million", "kind": "reported"},
         {"panel": "capital", "role": "funding", "label": "Upfront customer prepayments, H1 2026", "value": "$2.3 billion", "kind": "reported"},
         {"panel": "capital", "role": "funding", "label": "Equity issuance proceeds, H1 2026", "value": "$1,676.4 million", "kind": "reported"},
         {"panel": "absorption", "label": "H1 2026, actual", "sales": "$140.6 million", "net_income": "-$199.2 million", "margin": "-142%", "kind": "reported"},
     ]},
    {"type": "where_they_play", "title": "Where Nscale plays on a data center campus",
     "caption": "Nscale aims to own each layer from power to cloud software; it does not make chips, and at colocation sites it does not control the facility.",
     "cites": [S1, "S14", "S15"],
     "rows": [
         {"area": "power_train", "role": "plays", "label": "Power origination", "note": "Energy & Power division; Monarch's runway reaches over 8 GWs of gross power."},
         {"area": "building_shell", "role": "plays", "label": "Owned and leased shells", "note": "Seven wholly-owned sites; 1 GW of active and contracted capacity at owned sites."},
         {"area": "compute", "role": "plays", "label": "GPU clusters", "note": "Approximately 50,000 active GPUs and 461,000 active and contracted."},
         {"area": "rack_row", "role": "plays", "label": "Rack-scale networking", "note": "Factory-built Dell racks with eight Spectrum-6 switches and more than 819 Tb/s per rack."},
         {"area": "cooling", "role": "plays", "label": "Liquid cooling", "note": "Direct liquid-cooled networking racks in its first Vera Rubin units."},
         {"area": "carrier_longhaul", "role": "adjacent", "label": "Wide-area network", "note": "Nokia and Telia would supply the network in the Nordic-Baltic gigafactory bid."},
     ]},
    {"type": "profit_pool", "title": "Contracted demand against the capital needed to deliver it",
     "caption": "USD, as disclosed; not additive and not a market size. Customer values are 'up to' ceilings or total contract values. Capital rows are commitments at 30 June 2026 and Nscale's own estimates for Building 1 at Monarch. Margin per MW is not sized: no source gives revenue or cost per MW.",
     "method": "Reported and company-estimated values from the S-1/A; the Microsoft row is the reported ceiling less the terminated Loughton statement of work.",
     "cites": [S1],
     "labels": {"shift": "Vera Rubin pricing"},
     "rows": [
         {"layer": "Contracted demand", "item": "Anthropic GPU services agreements at Monarch", "value": "up to $44.6 billion", "unit": "USD", "kind": "reported", "shift_effect": "Contracts signed in the second half of 2026 priced significantly higher per MW than the same GPUs in the first half"},
         {"layer": "Contracted demand", "item": "Microsoft statements of work, less the terminated Loughton statement", "value": "$40.6 billion", "unit": "USD", "kind": "derived", "shift_effect": "The Portugal expansion moves to over 66,000 Vera Rubin GPUs"},
         {"layer": "Contracted demand", "item": "Figure AI GPU services agreement", "value": "approximately $3.5 billion", "unit": "USD", "kind": "reported", "shift_effect": ""},
         {"layer": "Contracted demand", "item": "Active total contract value", "value": "$6.4 billion", "unit": "USD", "kind": "reported", "shift_effect": ""},
         {"layer": "Capital to deliver", "item": "Technology equipment purchase commitments", "value": "$24.0 billion", "unit": "USD", "kind": "reported", "shift_effect": ""},
         {"layer": "Capital to deliver", "item": "Construction commitments", "value": "$3.5 billion", "unit": "USD", "kind": "reported", "shift_effect": ""},
         {"layer": "Capital to deliver", "item": "Monarch Building 1 data center and power", "value": "$10 billion to $10.5 billion (company est.)", "unit": "USD", "kind": "company_estimate", "shift_effect": ""},
         {"layer": "Capital to deliver", "item": "Monarch GPUs and other compute", "value": "$21 billion to $22 billion (company est.)", "unit": "USD", "kind": "company_estimate", "shift_effect": "Vera Rubin NVL72 systems for Anthropic"},
         {"layer": "Contracted demand", "item": "Margin per MW of contracted capacity", "value": "not sized: no source gives revenue or cost per MW", "unit": "USD per MW", "kind": "unsized", "shift_effect": ""},
     ]},
    {"type": "peers", "title": "Comparatives by layer",
     "caption": "5 comparatives chosen for fit, grouped by the layer they sell into. Revenue is the latest reported quarter of the segment that sells into the same layer, period stated per row, in reporting currency and not converted. Nscale reports no quarters: its row is the third quarter implied by its preliminary nine-month estimate.",
     "method": "Growth is reported year-over-year growth for the quarter shown; CoreWeave's is Faraday arithmetic on its revenue table. No cited source gives a market share for these segments, so each share reads not disclosed rather than an estimate.",
     "cites": [S1, "S2", "S3", "S4", "S5", "S6"],
     "labels": layers_labels,
     "rows": [
         {"company": "Nscale", "self": True, "segment": "Whole company", "layer": "GPU clouds", "currency": "USD", "revenue": "$166.9 million", "revenue_period": "Q3 2026, implied (nine-month estimate less first half)", "revenue_cites": [S1], "market": "GPU clouds", "market_share": "not disclosed", "note": "Preliminary, unaudited"},
         {"company": "CoreWeave", "segment": "Whole company", "layer": "GPU clouds", "currency": "USD", "revenue": "$3,661 million", "revenue_period": "Q3 2026", "revenue_cites": ["S2"], "market": "GPU clouds", "market_share": "not disclosed", "growth": 168.2, "growth_basis": "reported"},
         {"company": "Nebius", "segment": "Whole company", "layer": "GPU clouds", "currency": "USD", "revenue": "$980.8 million", "revenue_period": "Q3 2026", "revenue_cites": ["S3"], "market": "GPU clouds", "market_share": "not disclosed", "growth": 571, "growth_basis": "reported"},
         {"company": "Applied Digital", "segment": "Whole company", "layer": "AI data center developers", "currency": "USD", "revenue": "$341.9 million", "revenue_period": "Fiscal Q1 2027", "revenue_cites": ["S4"], "market": "AI data center developers", "market_share": "not disclosed", "growth": 322, "growth_basis": "reported"},
         {"company": "Microsoft", "segment": "Azure", "layer": "Full-stack hyperscale clouds", "currency": "USD", "revenue": "$33,165 million", "revenue_period": "Fiscal Q1 2027, September quarter", "revenue_cites": ["S5"], "market": "Full-stack hyperscale clouds", "market_share": "not disclosed", "growth": 48, "growth_basis": "reported", "note": "Also Nscale's largest contracted customer"},
         {"company": "Oracle", "segment": "Cloud infrastructure", "layer": "Full-stack hyperscale clouds", "currency": "USD", "revenue": "$7.4 billion", "revenue_period": "Fiscal Q1 2027", "revenue_cites": ["S6"], "market": "Full-stack hyperscale clouds", "market_share": "not disclosed", "growth": 121, "growth_basis": "reported"},
     ]},
    {"type": "signal_velocity", "title": "Signal velocity, weighted",
     "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the 'other' theme are in the data table. December is excluded as a partial month.",
     "method": vel["method"], "cites": ["S7"], "rows": vel["rows"]},
]

json.dump(spec, open(OUT, 'w'), indent=1, ensure_ascii=False)
print("wrote", OUT)
