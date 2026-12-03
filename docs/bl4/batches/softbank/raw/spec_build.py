import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("SoftBank Group is now a leveraged holding company whose value rests on two AI assets, Arm and OpenAI, and it is "
  "borrowing against both to build power plants and data centers underneath them. In the half to September its stand-alone "
  "debt rose by about ¥6.2 trillion, investment gains fell by more than half, and the shares it borrows against fell after "
  "quarter-end. The question for counterparties is financing capacity, not ambition.")

punchline = ("Treat SoftBank as a capable but stretched funder: underwrite its AI projects on financing actually closed, not on "
  "commitments, and watch its loan-to-value against the 25% line its own policy sets.")

tiles = [
 {"value": "54%", "label": "Arm's share of the equity value of SoftBank's holdings at the end of September 2026; OpenAI accounted for 21%", "cites": ["S4"]},
 {"value": "¥6,157.1 billion", "label": "Rise in SoftBank's stand-alone interest-bearing debt in six months, to ¥23,949.1 billion (derived)", "cites": ["S1"]},
 {"value": "-281.2%", "label": "AI Computing segment incremental margin, first half against a year earlier: each extra yen of sales came with ¥2.81 of extra loss (derived)", "cites": ["S3"]},
 {"value": "~20.2%", "label": "Estimated loan-to-value on the 9 November 2026 pro forma net asset value of ¥44.7 trillion, against 15.9% at the end of September and a 25% policy ceiling", "cites": ["S1"]},
]

sections = [
 {"heading": "The bet: two AI assets on one balance sheet",
  "kicker": "SoftBank's value now rests on Arm and OpenAI, and the group is borrowing against both to build the physical layer underneath them.",
  "paragraphs": [
   P("At the end of September 2026 Arm accounted for 54% of the equity value of SoftBank Group's holdings and OpenAI for 21%, according to the company on its earnings call. "
     "The equity value of holdings was ¥71.1 trillion and net asset value ¥59.8 trillion, up from ¥40.1 trillion in March; Arm's shares alone were valued at ¥38.16 trillion, 53.6% of the total (derived). "
     "Three-quarters of SoftBank's portfolio value therefore moves with two assets, one listed and one private, and the group's borrowing capacity moves with them.",
     "S4", "S1", "S3"),
   P("OpenAI is the commitment that defines the period. In February 2026 SoftBank committed to follow-on investments in OpenAI totaling $30.0 billion at a pre-money valuation of $730.0 billion, paid in three tranches of $10.0 billion in April, July and October. "
     "After the third tranche its cumulative investment reached $64.6 billion, for an ownership interest of approximately 13%. "
     "At the end of September, before that tranche, the cumulative investment of $54.6 billion carried a fair value of $99.6 billion, a cumulative investment gain of $45.0 billion, or 1.82 times cost (derived). "
     "That gain was booked earlier: the company recorded no gain or loss on OpenAI in the first two quarters of fiscal 2026 because the valuation was unchanged from March 2026, so the $30.0 billion follow-on has so far earned nothing on paper.",
     "S1", "S2"),
   P("The second move is physical. Energy Global, a SoftBank subsidiary that builds and operates solar plants and develops data centers in the U.S., granted OpenAI warrants in January 2026 as lease incentives under a Milam County data center lease, and some were forfeited in August when it signed the PORTS-Pike data center lease agreement with OpenAI. "
     "SoftBank's Vision Fund deck describes the PORTS-Pike campus in Ohio as announced in August 2026, with 8GW of IT capacity secured. "
     "Silver Bands 7, a subsidiary in which SoftBank and its second Vision Fund have invested, paid $9.5 billion for power generation equipment, and on 30 September SoftBank acquired DigitalBridge, a digital infrastructure asset manager, for $3.1 billion. "
     "SoftBank's half-year materials do not use the Stargate name; its disclosed data center exposure runs through these named projects and entities.",
     "S1", "S2", "S5"),
  ]},
 {"heading": "The numbers: a loss half funded by debt",
  "kicker": "Investment gains fell by more than half while finance costs more than doubled, and the half ended in a net loss.",
  "paragraphs": [
   P("In the six months to 30 September 2026 net sales rose 13.3% to ¥4,235.0 billion from ¥3,736.8 billion, but net sales are not what drives SoftBank's results. "
     "Total gain on investments fell 56.0% to ¥1,725.8 billion from ¥3,926.7 billion, income before income tax swung to a loss of ¥438.7 billion from a profit of ¥3,686.4 billion, and net income attributable to owners of the parent moved from a profit of ¥2,924.1 billion to a loss of ¥768.0 billion.",
     "S1", "S2"),
   P("The gains that remained came largely from one position. The Investment Business of Holding Companies earned ¥1,078.3 billion on investments, of which ¥1,062.8 billion came from Intel. "
     "The Vision Funds contributed ¥381.1 billion at the first fund, including ¥569.4 billion from ByteDance, and ¥372.9 billion at the second. "
     "By quarter, the Vision Fund segment's gain on investments fell to ¥85,447 million in the second quarter from ¥255,783 million in the first and ¥2,809,331 million a year earlier.",
     "S1", "S2", "S3"),
   P("Costs rose on every line tied to the build-out. Finance cost increased ¥450.6 billion to ¥790.7 billion; SoftBank's own interest expenses reached ¥676.4 billion, a ¥407.2 billion increase, and the company said about ¥100 billion of costs from repaying loans early was recognized in interest expense in a lump sum. "
     "Other loss of ¥663.8 billion included the ¥597.2 billion loss on power generation equipment, and the warrants Energy Global granted to OpenAI produced a derivative loss of ¥203.8 billion as Energy Global's fair value rose. "
     "Selling, general and administrative expenses rose ¥751.9 billion to ¥2,368.8 billion.",
     "S1", "S2", "S4"),
   P("The second quarter was the weak one: net income attributable to owners of the parent was a loss of ¥1,115,337 million, after a profit of ¥347,330 million in the first quarter and ¥2,502,247 million a year earlier. "
     "The equity ratio fell to 23.6% from 29.0% in March.",
     "S3", "S1"),
  ]},
 {"heading": "Unit economics: Arm's growth costs more than it earns, and the capital goes into power",
  "kicker": "Each extra yen of AI Computing revenue in the half came with almost three yen of extra segment loss, and capital spending rose to half of net sales.",
  "paragraphs": [
   P("The AI Computing segment, which combines Arm, Graphcore and Ampere, grew its U.S. dollar net sales 23.7% to $2,330 million from $1,884 million in the half. "
     "In yen its net sales were ¥175,253 million and ¥198,342 million in the first two quarters, against ¥134,623 million and ¥141,157 million a year earlier, while its segment loss widened to ¥322,050 million from ¥46,955 million (derived). "
     "That is an incremental margin of -281.2% (derived): ¥275.1 billion more loss on ¥97.8 billion more sales. "
     "The company attributes the segment's ¥335.2 billion rise in selling, general and administrative expenses mainly to share-based compensation from Arm's larger headcount and to the acquisition of Ampere. "
     "The trend turned in the second quarter, when the loss narrowed by ¥79.6 billion on ¥23.1 billion more sales than in the first (derived).",
     "S2", "S3", "S1"),
   P("Arm itself is profitable and accelerating. Its second-quarter revenue rose 27% to $1,443 million from $1,135 million at a 44% non-GAAP operating margin, and SoftBank expects Arm-based servers' share at the top hyperscalers to rise from 15% in 2024 to over 60% in 2026. "
     "The losses sit in the move into silicon: in March 2026 Arm announced the Arm AGI CPU, its first Arm-designed chip, and the earnings announcement put cumulative revenue from it at up to $2 billion across fiscal 2026 and fiscal 2027, a ceiling rather than booked revenue; the $15 billion revenue outlook for fiscal 2030 has not been revisited.",
     "S1", "S2", "S4"),
   P("Capital intensity jumped. Purchases of property, plant and equipment and intangible assets were ¥2,117,609 million in the half against ¥475,649 million a year earlier, 4.45 times as much (derived), and 50.0% of net sales against 12.7% (derived). "
     "Property, plant and equipment rose ¥956.6 billion on power generation and data center assets in the U.S., and advance payments for those assets rose to ¥1,065,097 million. "
     "Operating activities used ¥527.3 billion of cash and investing activities ¥5,372.8 billion, while financing activities provided ¥8,049.1 billion, 1.50 times the investing outflow (derived).",
     "S2", "S1"),
   P("On Faraday's estimate the half's total gain on investments, less finance cost, returned about 15.2% on the ¥6,157.1 billion rise in stand-alone debt (half-year, pre-tax, largely unrealized). Excluding the ¥1,062.8 billion Intel gain, the return is about -2.07% (estimate): the rest of the portfolio did not cover the cost of the new borrowing. "
     "Partners fund little of the build: Energy Global carries a ¥262.3 billion liability following an advance by NVIDIA under a share issuance agreement, and Silver Bands 7 holds rights to rebates of up to $2.1 billion on future equipment purchases. "
     "No cost of capital appears in the sources, so this briefing makes no accretion claim.",
     "S1"),
  ]},
 {"heading": "The financing stack",
  "kicker": "SoftBank raised about $57 billion in the quarter, mostly against listed shares, and its loan-to-value has risen since September as Arm's shares fell.",
  "paragraphs": [
   P("SoftBank's stand-alone interest-bearing debt was ¥23,949.1 billion at the end of September, against ¥18,769.8 billion in June and ¥17,792.0 billion in March, a rise of ¥6,157.1 billion in six months (derived). "
     "Second-quarter financings totaled $57B, approximately ¥9 trillion, the highest ever for a quarter: an $11.87B senior term loan, $11.1B of foreign currency bonds at weighted average rates of 9.4% in dollars and 7.6% in euros, and a ¥1 trillion retail bond with a 4.75% coupon. "
     "The proceeds repaid the $40B bridge loan six months ahead of maturity.",
     "S1"),
   P("Much of the new money is secured on the very assets that make up the portfolio. The margin loan backed by Arm shares was upsized by $5B to $25B with 41 institutions, and stood at ¥3,896.9 billion; prepaid forward contracts backed by all of SoftBank's Intel shares raised $7.4B; a loan using OpenAI shares held by the second Vision Fund added $10.0B, or ¥1,543.7 billion, guaranteed by SoftBank; and the second Vision Fund's asset-backed finance stands at $9.0B. "
     "S&P rates SoftBank BB+ and JCR rates it A.",
     "S1", "S2"),
   P("Loan-to-value rose to 15.9% at the end of September from 13.0% in June, inside a policy of below 25% in normal circumstances and an upper threshold of 35%, with a cash position of ¥5.0 trillion against at least two years of bond redemptions. "
     "Net asset value then fell: SoftBank's pro forma for 9 November puts it at ¥44.7 trillion, down 25.3% from ¥59.8 trillion at the end of September (derived). "
     "With net debt unchanged at ¥11.3 trillion that implies a loan-to-value of about 20.2% (estimate), and the company said its current figure is higher than 15.9%. "
     "On that basis the equity value of holdings could fall a further 19.3% before loan-to-value reached 25% (estimate).",
     "S1", "S4"),
  ]},
 {"heading": "Capacity and the value chain",
  "kicker": "SoftBank now spans the stack from CPU design to power equipment and data center leases, but each layer sits in a different legal entity with different recourse.",
  "paragraphs": [
   P("In compute, SoftBank owns Arm, whose architecture it expects to reach over 60% of server share at the top hyperscalers in 2026, plus Ampere and Graphcore, and an ownership interest of approximately 13% in OpenAI. "
     "Arm's own deck shows its AGI CPU in a 36kW air-cooled rack and cites third-party tests of about twice the performance per rack of an AMD EPYC system.",
     "S1"),
   P("In power, Silver Bands 7 paid $9.5 billion to reserve manufacturing capacity and buy generation equipment ahead of expected shortages. SoftBank then realigned the plan: $6.6 billion is allocated to the PORTS-Pike power generation project and others, and a $2.9 billion loss on non-refundable advance payments plus $0.9 billion on contract modifications and settlements produced a total loss of $3.7 billion, or ¥597.2 billion. "
     "SoftBank expects to recoup $5.6 billion from the PORTS-Pike power generation project, $3.4 billion in the near term and $2.2 billion by the end of 2027, and $1.0 billion over time, and says the loss is completely unrelated to PORTS-Pike.",
     "S1", "S5", "S2"),
   P("In buildings and leases, Energy Global develops data centers and has signed the Milam County and PORTS-Pike leases with OpenAI. On the call an analyst put SB Energy's data center backlog at approximately $430 billion and asked whether SoftBank would be liable if SB Energy could not deliver contracted capacity to OpenAI; the company said it would have no such liability. "
     "SoftBank also plans an initial $1.85 billion investment, including its own $1 billion contribution, in a project in Malaysia. "
     "The structure means SoftBank is OpenAI's shareholder, its landlord through Energy Global and the grantor of its warrants: the same counterparty sits on both sides of several of these contracts.",
     "S4", "S1"),
  ]},
 {"heading": "The wallet: where the half's profit and loss came from",
  "kicker": "",
  "paragraphs": [
   P("Measured by segment income before tax, the half's profit came from Intel and telecom and the losses from building. The Investment Business of Holding Companies made ¥375.1 billion and the SoftBank telecom segment ¥668.0 billion; the Vision Fund segment lost ¥76.2 billion despite a ¥569.4 billion gain on ByteDance, after finance cost of ¥225.5 billion and a ¥179.2 billion increase in third-party interests; the AI Computing segment lost ¥322.1 billion; and other items, including the power equipment loss, lost ¥1,083.6 billion. "
     "The financial layer still dominates the value: SoftBank's share of the second Vision Fund's net asset value, which holds the OpenAI stake, is ¥20.07 trillion, its second-largest holding after Arm.",
     "S1"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("Grouped by layer, SoftBank is a capital allocator that grows through marks while its operating franchise grows more slowly than the compute names it supplies. "
     "In the capital and property layer, SoftBank's equity value of holdings rose 78.4% in a year to ¥71.1 trillion (derived), against 6% growth in Blackstone's fee related earnings, 11% for Equinix's revenue and 21% for Digital Realty's. "
     "In the compute layer, SoftBank's AI Computing net sales grew 23.7% in dollars and Arm's revenue 27%, against 121% for Oracle's cloud infrastructure revenue, 168.2% for CoreWeave's revenue (derived) and 221% for Broadcom's AI semiconductor revenue. "
     "Periods and definitions differ, so the comparison is directional.",
     "S3", "S1", "S2", "S6", "S7", "S8", "S9", "S10", "S11"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of SoftBank rose about eighteenfold from January to November, and most of the weight came from operating news rather than share-price commentary.",
  "paragraphs": [
   P("Faraday's weighted signal measures tier-weighted coverage of SoftBank each month. It rose from 5.8 in January to 107.1 in November, 18.5 times (derived), and September to November carried 72.4% of the year's weight (derived), the period of the October OpenAI tranche, the DigitalBridge acquisition and the half-year results. "
     "Of the 533 distinct headlines from January to November, 434 came from named trade or business publishers, 85 from aggregator or stock-commentary sites and 14 from issuer releases or filings. "
     "Operating news supplied 75.7% of the weight (derived) and market commentary 8.6% (derived); market commentary peaked in November at 15.35.",
     "S12"),
  ]},
]

take = {
 "position": "We read SoftBank as a leveraged, concentrated position on Arm and OpenAI that is now taking on power and data center construction risk. For counterparties it is a capable but stretched funder: price its projects on financing actually closed, and track loan-to-value, estimated near 20.2% on the November pro forma, against the 25% policy line.",
 "basis": "Arm 54% and OpenAI 21% of the equity value of holdings; stand-alone debt up ¥6,157.1 billion in six months to ¥23,949.1 billion; net loss of ¥768.0 billion in the half; pro forma net asset value of ¥44.7 trillion on 9 November against ¥59.8 trillion at the end of September. Confidence is moderate because the OpenAI valuation is private and unchanged since March, and the loan-to-value estimate assumes net debt did not move. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Capacity from SoftBank entities is real but sits in separate boxes: Energy Global leases data centers to OpenAI, Silver Bands 7 holds the power equipment, and SoftBank says it would have no liability if SB Energy missed capacity contracted to OpenAI. Ask which entity signs, and what project financing is closed, before relying on a SoftBank-backed delivery date.", "cites": ["S1", "S4", "S5"]},
  {"persona": "institutional_investors", "implication": "Net asset value fell from ¥59.8 trillion at the end of September to ¥44.7 trillion on the 9 November pro forma, and SoftBank's interest expenses reached ¥676.4 billion in the half. Excluding the Intel gain, investment gains did not cover finance cost; the equity case now depends on Arm's share price and OpenAI's next valuation.", "cites": ["S1", "S4"]},
  {"persona": "competing_vendors", "implication": "Arm is moving from licensing into silicon: the Arm AGI CPU could bring up to $2 billion of cumulative revenue across fiscal 2026 and fiscal 2027, and SoftBank expects Arm-based servers to exceed 60% of top-hyperscaler share in 2026. Expect Arm to compete with the custom-silicon customers it licenses, a tension rivals such as Broadcom can use when selling custom chips.", "cites": ["S1", "S4", "S11"]},
 ]}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "AI Computing segment incremental margin, first half of fiscal 2026 against a year earlier", "value": "-281.2%", "kind": "derived", "formula": "(200,841 + 121,209 - 32,411 - 14,544) / (175,253 + 198,342 - 134,623 - 141,157), sign negative: extra loss over extra sales", "cites": ["S3"]},
  {"key": "incremental_margin", "label": "AI Computing segment, second quarter against first quarter: loss narrowed by ¥79.6 billion on ¥23.1 billion more sales", "value": "¥79.6 billion", "kind": "derived", "formula": "(200,841 - 121,209) / 1000; sales (198,342 - 175,253) / 1000", "cites": ["S3"]},
  {"key": "capex_to_sales", "label": "Purchase of property, plant and equipment and intangible assets to net sales, first half of fiscal 2026 (12.7% a year earlier)", "value": "50.0%", "kind": "derived", "formula": "2,117,609 / 4,235,037; 475,649 / 3,736,843", "cites": ["S2"]},
  {"key": "incremental_roic", "label": "Total gain on investments less finance cost, over the rise in stand-alone interest-bearing debt, first half (pre-tax, largely unrealized)", "value": "~15.2%", "kind": "estimate", "formula": "(1,725.8 - 790.7) / (23,949.1 - 17,792.0)", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "The same return excluding the ¥1,062.8 billion Intel gain", "value": "~-2.07%", "kind": "estimate", "formula": "(1,725.8 - 1,062.8 - 790.7) / (23,949.1 - 17,792.0)", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Energy Global liability following an advance by NVIDIA under a share issuance agreement", "value": "¥262.3 billion", "kind": "reported", "formula": "", "cites": ["S1"]},
  {"key": "other", "label": "Loan-to-value at the end of September 2026 (policy: below 25%, upper threshold 35%)", "value": "15.9%", "kind": "reported", "formula": "", "cites": ["S1"]},
  {"key": "other", "label": "Loan-to-value on the 9 November 2026 pro forma net asset value, net debt assumed unchanged", "value": "~20.2%", "kind": "estimate", "formula": "11.3 / (44.7 + 11.3)", "cites": ["S1"]},
 ],
 "absorption": [
  {"scenario": "Arm shares -20% from the September value, everything else unchanged", "sales": "Equity value ¥63.5 trillion (est.)", "net_income": "Net asset value ¥52.2 trillion (est.)", "margin": "Loan-to-value 17.8% (est.)", "kind": "estimate"},
  {"scenario": "Arm shares -40% and OpenAI -30% from the September values", "sales": "Equity value ¥51.4 trillion (est.)", "net_income": "Net asset value ¥40.1 trillion (est.)", "margin": "Loan-to-value 22.0% (est.)", "kind": "estimate"},
  {"scenario": "9 November pro forma, net debt unchanged", "sales": "Equity value ¥56.0 trillion (est.)", "net_income": "Net asset value ¥44.7 trillion", "margin": "Loan-to-value 20.2% (est.)", "kind": "estimate"},
 ],
 "verdict": "SoftBank's AI build-out does not yet pay for itself at the operating level: the AI Computing segment's incremental margin was -281.2% in the half, capital spending reached 50.0% of net sales, and financing activities supplied ¥8,049.1 billion of cash. The return case rests on investment gains, and excluding Intel those did not cover the cost of the new debt. The balance sheet still has room, with loan-to-value of 15.9% at the end of September and an estimated 20.2% on the November pro forma, against a 25% policy line. The proof would be Arm silicon revenue and PORTS-Pike project financing arriving before the next fall in Arm's share price.",
 "cites": ["S1", "S2", "S3"],
}

change_view = [
 {"title": "Arm's share price falls further", "text": "Arm is about 54% of the equity value of holdings and backs a $25B margin loan. A further 20% fall from the September value would lift loan-to-value to about 17.8% on September net debt, and a 40% fall combined with a 30% cut in OpenAI's value would take it to about 22.0%, close to the 25% policy line. That would likely force asset sales or slow new commitments."},
 {"title": "OpenAI's next valuation", "text": "The $30.0 billion follow-on carries the March valuation and has recorded no gain. A new funding round above $730.0 billion pre-money would lift net asset value and loan-to-value headroom; a flat or lower round would leave SoftBank's largest new investment earning nothing while it pays 9.4% on new dollar bonds."},
 {"title": "Power equipment recovery", "text": "SoftBank expects to recoup $5.6 billion of Silver Bands 7's advance payments from the PORTS-Pike power generation project through project financing, $3.4 billion in the near term and $2.2 billion by the end of 2027. If that financing slips, more of the $6.6 billion balance could follow the $3.7 billion already written off."},
]

watch = [
 {"when": "February 2027, third-quarter fiscal 2026 results", "date": "2027-02-12", "estimated": True, "trigger": "Loan-to-value against 15.9% at the end of September, the next update on Arm AGI CPU orders, and whether the AI Computing segment loss keeps narrowing from ¥121,209 million in the second quarter.", "cites": ["S1", "S3", "S4"]},
 {"when": "Spring 2027, Arm analyst event", "date": "2027-04-15", "estimated": True, "trigger": "Whether Arm revises the up to $2 billion fiscal 2026 and fiscal 2027 AGI CPU revenue outlook and the $15 billion revenue outlook for fiscal 2030.", "cites": ["S4"]},
 {"when": "July 2027, first call date of the dollar hybrid notes", "date": "2027-07-15", "estimated": True, "trigger": "Whether SoftBank calls or refinances its perpetual subordinated notes carrying a 6.875% coupon, a test of funding cost after $11.1B of bonds at a 9.4% weighted dollar rate.", "cites": ["S4", "S1"]},
 {"when": "End of 2027, PORTS-Pike equipment recovery", "date": "2027-12-31", "estimated": False, "trigger": "Recovery of $3.4 billion in the near term and $2.2 billion by the end of 2027 from the PORTS-Pike power generation project, against the $6.6 billion advance payment balance.", "cites": ["S5", "S1"]},
]

sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-10": r["event"] = "Third OpenAI tranche; DigitalBridge acquisition closed 30 September"
    if x["month"] == "2026-11": r["event"] = "Half-year results and investor briefing"
    sv_rows.append(r)

figures = [
 {"type": "agreements_timeline", "title": "Commitments and completed moves, fiscal 2026",
  "caption": "Announced commitments and completed transactions as SoftBank disclosed them. A commitment is not a result: the OpenAI follow-on is completed but carried at the March 2026 valuation, and the equipment advances are partly written off.",
  "cites": ["S1", "S2", "S4", "S5"],
  "rows": [
   {"who": "OpenAI follow-on investments committed", "date": "2026-02", "value": "$30.0 billion at a $730.0 billion pre-money valuation", "note": "Three $10.0 billion tranches, April, July and October; cumulative $64.6 billion, approximately 13%", "start": "2026-04", "end": "2026-10", "kind": "investment"},
   {"who": "Milam County data center lease with OpenAI (Energy Global)", "date": "2026-01", "value": "Warrants granted as lease incentives", "note": "Derivative loss of ¥203.8 billion in the half as Energy Global's value rose", "start": None, "end": None, "kind": "lease"},
   {"who": "PORTS-Pike data center lease with OpenAI (Energy Global)", "date": "2026-08", "value": "Lease signed; some Milam County warrants forfeited", "note": "Campus with 8GW of IT capacity secured in Ohio", "start": None, "end": None, "kind": "lease"},
   {"who": "Power generation equipment (Silver Bands 7)", "date": "2026-09", "value": "$9.5 billion paid; $3.7 billion loss", "note": "$6.6 billion allocated to PORTS-Pike and others; $5.6 billion to be recouped from that project", "start": None, "end": "2027-12", "kind": "supply"},
   {"who": "DigitalBridge acquisition", "date": "2026-09", "value": "$3.1 billion", "note": "Digital infrastructure asset manager; goodwill provisionally ¥276.3 billion", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Malaysia project", "date": "2026-11", "value": "$1.85 billion initial investment", "note": "Including SoftBank's $1 billion contribution", "start": None, "end": None, "kind": "investment"},
  ]},
 {"type": "financials", "title": "AI Computing segment net sales and segment income, by quarter",
  "caption": "Millions of yen, as reported in SoftBank's earnings data sheet. The segment combines Arm, Graphcore and Ampere; fiscal years end on 31 March.",
  "labels": {"series": {"sales": "AI Computing net sales", "net_income": "AI Computing segment income"}, "margin": "segment margin"},
  "cites": ["S3"],
  "rows": [
   {"period": "Q1 FY25", "sales": 134623, "net_income": -32411},
   {"period": "Q2 FY25", "sales": 141157, "net_income": -14544},
   {"period": "Q3 FY25", "sales": 160423, "net_income": -44875},
   {"period": "Q4 FY25", "sales": 204106, "net_income": -45436},
   {"period": "Q1 FY26", "sales": 175253, "net_income": -200841},
   {"period": "Q2 FY26", "sales": 198342, "net_income": -121209},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the AI Computing and build-out bridge",
  "caption": "Left: AI Computing segment margin, first half of fiscal 2025, on the increment, and first half of fiscal 2026. Centre: purchases of property, plant and equipment and intangible assets against cash from financing activities. Right: equity value, net asset value and loan-to-value under share-price scenarios (estimates).",
  "method": "Segment figures from the earnings data sheet; cash flows from the consolidated financial report. Scenarios apply share-price moves to the September equity value of holdings (Arm ¥38.16 trillion of ¥71.14 trillion; OpenAI 21%) with net debt held at ¥11.30 trillion.",
  "labels": {"funding": "Cash from financing activities, first half", "series": {"sales": "Equity value of holdings", "net_income": "Net asset value"}, "margin": "loan-to-value"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"panel": "margin", "label": "First half fiscal 2025, base", "value": "-17.0%", "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "-281.2%", "kind": "derived"},
   {"panel": "margin", "label": "First half fiscal 2026, blended", "value": "-86.2%", "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Purchase of property, plant and equipment and intangible assets", "value": "¥2,117.6 billion", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash from financing activities", "value": "¥8,049.1 billion", "kind": "reported"},
   {"panel": "absorption", "label": "End of September 2026, actual", "sales": "¥71.1 trillion", "net_income": "¥59.8 trillion", "margin": "15.9%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where SoftBank plays on a data center campus",
  "caption": "SoftBank's stake runs from CPU design to power equipment and leased buildings, each in a separate entity. Networking, cooling and storage are supplied by others.",
  "cites": ["S1", "S2", "S4", "S5"],
  "rows": [
   {"area": "compute", "role": "plays", "label": "Arm CPU architecture, Arm AGI CPU, Ampere", "note": "Arm revenue $1,443 million in the second quarter, up 27%."},
   {"area": "rack_row", "role": "plays", "label": "Arm AGI CPU rack", "note": "36kW air-cooled rack in Arm's own deck."},
   {"area": "power_train", "role": "plays", "label": "Power generation equipment (Silver Bands 7)", "note": "$9.5 billion paid; $3.7 billion written off; $6.6 billion allocated to PORTS-Pike and others."},
   {"area": "building_shell", "role": "plays", "label": "Data centers leased to OpenAI (Energy Global)", "note": "Milam County and PORTS-Pike leases."},
   {"area": "campus_backbone", "role": "plays", "label": "Digital infrastructure investing (DigitalBridge)", "note": "Acquired for $3.1 billion on 30 September 2026; invests in data centers, towers and fiber."},
   {"area": "cooling", "role": "adjacent", "label": "Cooling plant", "note": "Supplied by others."},
   {"area": "main_distribution", "role": "adjacent", "label": "Data center networking", "note": "Supplied by others."},
   {"area": "storage", "role": "adjacent", "label": "Storage systems", "note": "Supplied by others."},
  ]},
 {"type": "profit_pool", "title": "Where the half's profit and loss sat, and what the AI build-out changes",
  "caption": "First half of fiscal 2026, ¥ billions, as SoftBank reported them. In this briefing the passive layer is financial stakes, active/system is the AI Computing segment, and compute is the physical power and data center build.",
  "method": "Segment income and gain or loss items from SoftBank's investor briefing for the six months ended 30 September 2026.",
  "labels": {"layers": {"passive": "Financial stakes", "active_system": "AI Computing (Arm, Ampere, Graphcore)", "compute": "Power and data center build"}, "shift": "the AI infrastructure build-out"},
  "cites": ["S1", "S2"],
  "rows": [
   {"layer": "passive", "item": "Investment Business of Holding Companies, segment income", "value": "¥375.1 billion", "unit": "JPY", "kind": "reported", "cpo_effect": "Gain on investments of ¥1,078.3 billion, mostly ¥1,062.8 billion from Intel, offset by finance cost"},
   {"layer": "passive", "item": "SoftBank Vision Fund segment income", "value": "¥(76.2) billion", "unit": "JPY", "kind": "reported", "cpo_effect": "¥569.4 billion gain on ByteDance absorbed by ¥225.5 billion of finance cost and third-party interests"},
   {"layer": "passive", "item": "Total gain on investments, group", "value": "¥1,725.8 billion", "unit": "JPY", "kind": "reported", "cpo_effect": "Down 56.0%; OpenAI recorded no gain as its valuation was unchanged"},
   {"layer": "active_system", "item": "AI Computing segment income", "value": "¥(322.1) billion", "unit": "JPY", "kind": "reported", "cpo_effect": "Record Arm revenue, but higher research and development and share-based compensation as Arm moves into silicon"},
   {"layer": "compute", "item": "Loss on power generation equipment for U.S. AI data centers", "value": "¥(597.2) billion", "unit": "JPY", "kind": "reported", "cpo_effect": "Procurement realigned to PORTS-Pike and other projects"},
   {"layer": "compute", "item": "Derivative loss on warrants Energy Global granted to OpenAI", "value": "¥(203.8) billion", "unit": "JPY", "kind": "reported", "cpo_effect": "Lease incentive cost rises as Energy Global's data center business gains value"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported period, year-over-year growth. Layers: passive here means capital and property, active/system means compute (chips, IP and cloud capacity). Periods and definitions differ, so the comparison is not like for like.",
  "method": "Reported growth from each company's release; SoftBank's equity value growth is derived from its data sheet (Sep 2025 ¥39.87 trillion to Sep 2026 ¥71.14 trillion) and CoreWeave's from revenue of $3,661 million against $1,365 million.",
  "labels": {"layers": {"passive": "Capital and property", "active_system": "Compute: chips, IP and cloud capacity"}},
  "cites": ["S1", "S2", "S3", "S6", "S7", "S8", "S9", "S10", "S11"],
  "rows": [
   {"company": "SoftBank Group", "segment": "Equity value of holdings", "layer": "passive", "currency": "JPY", "growth": 78.4, "growth_basis": "reported", "revenue": "¥71.1 trillion", "note": "September 2026 against September 2025; derived"},
   {"company": "Blackstone", "segment": "Fee related earnings", "layer": "passive", "currency": "USD", "growth": 6, "growth_basis": "reported", "revenue": "$1.6 billion", "note": "Third quarter of 2026"},
   {"company": "Equinix", "segment": "Revenue", "layer": "passive", "currency": "USD", "growth": 11, "growth_basis": "reported", "revenue": "$2.571 billion", "note": "Third quarter of 2026"},
   {"company": "Digital Realty", "segment": "Revenue", "layer": "passive", "currency": "USD", "growth": 21, "growth_basis": "reported", "revenue": "$1.9 billion", "note": "Third quarter of 2026"},
   {"company": "SoftBank Group", "segment": "AI Computing (dollar net sales)", "layer": "active_system", "currency": "USD", "growth": 23.7, "growth_basis": "reported", "revenue": "$2,330 million", "note": "Six months to September 2026"},
   {"company": "Arm", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 27, "growth_basis": "reported", "revenue": "$1,443 million", "note": "Quarter to September 2026"},
   {"company": "Oracle", "segment": "Cloud infrastructure", "layer": "active_system", "currency": "USD", "growth": 121, "growth_basis": "reported", "revenue": "$7.4 billion", "note": "Quarter to 31 August 2026"},
   {"company": "CoreWeave", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 168.2, "growth_basis": "reported", "revenue": "$3,661 million", "note": "Third quarter of 2026; derived"},
   {"company": "Broadcom", "segment": "AI semiconductors", "layer": "active_system", "currency": "USD", "growth": 221, "growth_basis": "reported", "revenue": "$16.7 billion", "note": "Third fiscal quarter of 2026"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release or filing 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (investments, data centers, chips, power, results), market commentary (share price, ratings, analysts, bond offerings) or other.",
  "cites": ["S12"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "SoftBank Group earnings results for the six months ended 30 September 2026: investor briefing presentation (finance, Vision Funds and Arm sections)", "url": "https://group.softbank/media/Project/sbg/sbg/pdf/ir/presentations/2026/investor-presentation_q2fy2026_01_en.pdf", "date": "2026-11-12", "tier": "VRF", "used_for": "Consolidated results, segment items, OpenAI investment, power equipment loss, financing, loan-to-value, net asset value, Arm results"},
 {"id": "S2", "title": "SoftBank Group consolidated financial report for the six months ended 30 September 2026", "url": "https://group.softbank/media/Project/sbg/sbg/pdf/ir/financials/financial_reports/financial-report_q2fy2026_01_en.pdf", "date": "2026-11-10", "tier": "VRF", "used_for": "Income statement, cash flows, AI Computing segment, OpenAI follow-on terms, DigitalBridge, Silver Bands 7 notes"},
 {"id": "S3", "title": "SoftBank Group Q2 FY2026 earnings data sheet", "url": "https://group.softbank/media/Project/sbg/sbg/pdf/ir/presentations/2026/earnings-datasheet_q2fy2026_02.pdf", "date": "2026-11-12", "tier": "VRF", "used_for": "Quarterly segment figures, net income, equity value, net debt and loan-to-value series"},
 {"id": "S4", "title": "SoftBank Group Q2 FY2026 earnings conference call Q&A", "url": "https://group.softbank/media/Project/sbg/sbg/pdf/ir/presentations/2026/earnings-conference-call_q2fy2026_01_en.pdf", "date": "2026-11-20", "tier": "VRF", "used_for": "Arm and OpenAI shares of equity value, current loan-to-value, interest costs, Arm AGI CPU outlook, Energy Global liability, Malaysia project, hybrid notes"},
 {"id": "S5", "title": "SoftBank Group: equipment for U.S. AI data center (updated slide)", "url": "https://group.softbank/media/Project/sbg/sbg/pdf/ir/presentations/2026/us-ai-data-center_q2fy2026_01_en.pdf", "date": "2026-11-12", "tier": "VRF", "used_for": "Advance payment balance and recovery schedule from the PORTS-Pike power generation project"},
 {"id": "S6", "title": "Blackstone third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1393818/000119312526428297/d160590dex991.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Fee related earnings growth"},
 {"id": "S7", "title": "Equinix third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1101239/000110123926000178/a991eqix-q326xpr.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Revenue growth"},
 {"id": "S8", "title": "Digital Realty third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1297996/000110465926120212/dlr-ex99d1.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Revenue growth"},
 {"id": "S9", "title": "Oracle first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1341439/000119312526387905/orcl-ex99_1.htm", "date": "2026-09-10", "tier": "VRF", "used_for": "Cloud infrastructure revenue growth"},
 {"id": "S10", "title": "CoreWeave third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1769628/000176962826000461/coreweave3q26earningspress.htm", "date": "2026-11-10", "tier": "VRF", "used_for": "Revenue growth"},
 {"id": "S11", "title": "Broadcom third quarter fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1730168/000173016826000076/avgo-08022026x8kxex99.htm", "date": "2026-09-02", "tier": "VRF", "used_for": "AI semiconductor revenue growth"},
 {"id": "S12", "title": "Faraday evidence pack for SoftBank Group, weighted signal computation", "url": "faraday:evidence-pack/cd08eb7b-4089-447b-a294-03fcb2baeb20", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]
aic = I("S3", "200,841", "121,209", "32,411", "14,544", "175,253", "198,342", "134,623", "141,157")
w = [x["weighted"] for x in vel]; o = [x["operating"] for x in vel]; m = [x["market"] for x in vel]
fs = lambda xs: " + ".join("%g" % x for x in xs)
def nums(expr, src):
    return [(t, src) for t in sorted(set(re.findall(r"\d+(?:\.\d+)?", expr))) if t not in ("0",)]
derived = [
 D("¥6,157.1 billion", "23949.1 - 17792.0", *I("S1", "23,949.1", "17,792.0")),
 D("¥6.2 trillion", "(23949.1 - 17792.0) / 1000", *I("S1", "23,949.1", "17,792.0")),
 D("¥2.81", "(200841 + 121209 - 32411 - 14544) / (175253 + 198342 - 134623 - 141157)", *aic),
 D("$5.6 billion", "5.6", ("5.6", "S5")),
 D("$3.4 billion", "3.4", ("3.4", "S5")),
 D("$2.2 billion", "2.2", ("2.2", "S5")),
 D("53.6%", "38.16 / 71.14", *I("S3", "38.16", "71.14")),
 D("1.82 times", "99.6 / 54.6", ("$99.6 billion", "S2"), ("$54.6 billion", "S2")),
 D("¥322,050 million", "200841 + 121209", *I("S3", "200,841", "121,209")),
 D("¥46,955 million", "32411 + 14544", *I("S3", "32,411", "14,544")),
 D("-281.2%", "(200841 + 121209 - 32411 - 14544) / (175253 + 198342 - 134623 - 141157)", *aic),
 D("¥97.8 billion", "(175253 + 198342 - 134623 - 141157) / 1000", *I("S3", "175,253", "198,342", "134,623", "141,157")),
 D("¥79.6 billion", "(200841 - 121209) / 1000", *I("S3", "200,841", "121,209")),
 D("¥23.1 billion", "(198342 - 175253) / 1000", *I("S3", "198,342", "175,253")),
 D("4.45 times", "2117609 / 475649", *I("S2", "2,117,609", "475,649")),
 D("50.0%", "2117609 / 4235037", *I("S2", "2,117,609", "4,235,037")),
 D("12.7%", "475649 / 3736843", *I("S2", "475,649", "3,736,843")),
 D("1.50 times", "8049.1 / 5372.8", *I("S1", "8,049.1", "5,372.8")),
 D("~15.2%", "(1725.8 - 790.7) / (23949.1 - 17792.0)", *I("S1", "1,725.8", "790.7", "23,949.1", "17,792.0")),
 D("~-2.07%", "(1062.8 + 790.7 - 1725.8) / (23949.1 - 17792.0)", ("¥1,062.8B", "S1"), *I("S1", "790.7", "1,725.8", "23,949.1", "17,792.0")),
 D("25.3%", "(59.8 - 44.7) / 59.8", ("¥59.8T", "S1"), ("¥44.7T", "S1")),
 D("~20.2%", "11.3 / (44.7 + 11.3)", ("¥11.3T", "S1"), ("¥44.7T", "S1")),
 D("20.2% (est.)", "11.3 / (44.7 + 11.3)", ("¥11.3T", "S1"), ("¥44.7T", "S1")),
 D("¥56.0 trillion (est.)", "44.7 + 11.3", ("¥11.3T", "S1"), ("¥44.7T", "S1")),
 D("19.3%", "(44.7 + 11.3 - 11.3 / 0.25) / (44.7 + 11.3)", ("¥11.3T", "S1"), ("¥44.7T", "S1"), ("25%", "S1")),
 D("¥63.5 trillion (est.)", "71.14 - 0.2 * 38.16", *I("S3", "71.14", "38.16")),
 D("¥52.2 trillion (est.)", "71.14 - 0.2 * 38.16 - 11.30", *I("S3", "71.14", "38.16", "11.30")),
 D("17.8% (est.)", "11.30 / (71.14 - 0.2 * 38.16)", *I("S3", "71.14", "38.16", "11.30")),
 D("¥51.4 trillion (est.)", "71.14 - 0.4 * 38.16 - 0.3 * 0.21 * 71.14", *I("S3", "71.14", "38.16"), ("21%", "S4")),
 D("¥40.1 trillion (est.)", "71.14 - 0.4 * 38.16 - 0.3 * 0.21 * 71.14 - 11.30", *I("S3", "71.14", "38.16", "11.30"), ("21%", "S4")),
 D("22.0% (est.)", "11.30 / (71.14 - 0.4 * 38.16 - 0.3 * 0.21 * 71.14)", *I("S3", "71.14", "38.16", "11.30"), ("21%", "S4")),
 D("-17.0%", "(32411 + 14544) / (134623 + 141157)", *I("S3", "32,411", "14,544", "134,623", "141,157")),
 D("-86.2%", "(200841 + 121209) / (175253 + 198342)", *I("S3", "200,841", "121,209", "175,253", "198,342")),
 D("78.4%", "(71.14 - 39.87) / 39.87", *I("S3", "71.14", "39.87")),
 D("168.2%", "(3661 - 1365) / 1365", *I("S10", "3,661", "1,365")),
 D("18.5 times", "107.1 / 5.8", *I("S12", "107.1", "5.8")),
 D("72.4%", "(36.45 + 70.4 + 107.1) / 295.65", *I("S12", "36.45", "70.4", "107.1", "295.65")),
 D("75.7%", "223.95 / 295.65", *I("S12", "223.95", "295.65")),
 D("8.6%", "25.55 / 295.65", *I("S12", "25.55", "295.65")),
]

spec = {
 "company_uid": "cmp_5e6b3e7c4ac796fe",
 "title": "SoftBank Group: borrowing against Arm and OpenAI to build the AI plant",
 "subtitle": "Arm and OpenAI make up three-quarters of SoftBank's portfolio value; the group is now adding power equipment and data center leases, financed largely against those same shares.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack cd08eb7b-4089-447b-a294-03fcb2baeb20 and SoftBank Group investor-relations documents fetched the same day.",
}

# Identity entries: SoftBank's tables print bare ¥ billions / millions / trillions, so every scaled amount written in the
# text that no source prints in scaled form is restated once against the first source that prints the bare number.
import subprocess
SCALED = re.compile(r"[¥$]\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?(trillion|billion|million)")
SCALE = {"trillion": 1e12, "billion": 1e9, "million": 1e6}
def canon(v): return float("%.6g" % v)
def keys(t):
    out = set()
    for mm in re.finditer(r"(?<![A-Za-z0-9_.,])([$€£]\s?)?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?(%|percent|[Tt]rillion|[Bb]illion|[Mm]illion|[Tt]housand|bn|mn|tn|B|M|K|T|k|x|×)?(?![A-Za-z0-9_])", t):
        base = float(mm.group(2).replace(",", "") + (mm.group(3) or ""))
        suf = mm.group(4)
        sc = {"trillion":1e12,"Trillion":1e12,"tn":1e12,"T":1e12,"billion":1e9,"Billion":1e9,"bn":1e9,"B":1e9,"million":1e6,"Million":1e6,"mn":1e6,"M":1e6,"thousand":1e3,"Thousand":1e3,"k":1e3,"K":1e3}.get(suf or "", 1)
        out.add(canon(base * sc))
        if not suf: out.add(("bare", canon(base)))
    return out
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
all_keys = set().union(*src_keys.values())
have = {canon(float(re.sub(r"[^\d.]", "", x["value"].split()[0]) or 0) ) for x in derived if False}
dvals = set()
for x in derived:
    for mm in SCALED.finditer(x["value"]):
        dvals.add(canon(float(mm.group(1).replace(",", "") + (mm.group(2) or "")) * SCALE[mm.group(3)]))
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
unresolved = []
for mm in SCALED.finditer(texts):
    n = float(mm.group(1).replace(",", "") + (mm.group(2) or ""))
    val = canon(n * SCALE[mm.group(3)])
    if val in all_keys or val in dvals: continue
    raw = mm.group(1) + (mm.group(2) or "")
    order = ["S3", "S2", "S1"] if mm.group(3) == "million" else ["S1", "S3", "S2"]
    order += [f"S{i}" for i in range(4, 13)]
    for sid in order:
        if ("bare", canon(n)) in src_keys[sid]:
            derived.append(D(mm.group(0), raw.replace(",", ""), (raw, sid)))
            dvals.add(val); break
    else:
        unresolved.append(mm.group(0))
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived), "unresolved", unresolved)
