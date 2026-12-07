# Builds docs/bl4/batches/tesla/spec.json (BL4-06, 2026-12-05)
import json, os
D = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(D)
vel = json.load(open(os.path.join(D, 'velocity.json')))
P = lambda text, *c: {"text": text, "cites": list(c)}
derived = []
def DV(value, formula, *inputs):
    derived.append({"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]})
def MIL(raw, src):  # "$2,881 million" from a table printing 2,881 in $ millions
    DV(f"${raw} million", raw.replace(',', ''), (raw, src))

TTM_R = "(3837 + 2408 + 3139 + 2881)"
TTM_C = "(2739 + 1456 + 2499 + 1927)"
ttm_in = [("3,837", "S1"), ("2,408", "S1"), ("3,139", "S1"), ("2,881", "S1"), ("2,739", "S1"), ("1,456", "S1"), ("2,499", "S1"), ("1,927", "S1")]
DA = "305 * 4 / 3"

# ---- derived values
for raw, s in [("2,881", "S2"), ("8,428", "S2"), ("8,934", "S2"), ("954", "S2"), ("1,073", "S2"), ("28,046", "S1"), ("718", "S1"),
               ("1,624", "S1"), ("2,761", "S2"), ("13,014", "S2"), ("6,134", "S2"), ("14,897", "S2"), ("5,494", "S1"), ("3,415", "S1")]:
    MIL(raw, s)
DV("785", "2730 - 1945", ("2,730", "S4"), ("1,945", "S4"))
DV("846", "2789 - 1943", ("2,789", "S3"), ("1,943", "S3"))
DV("1,098", "3837 - 2739", ("3,837", "S1"), ("2,739", "S1"))
DV("952", "2408 - 1456", ("2,408", "S1"), ("1,456", "S1"))
DV("640", "3139 - 2499", ("3,139", "S1"), ("2,499", "S1"))
DV("$12,265 million", TTM_R, *ttm_in[:4])
DV("$3,644 million", "1098 + 952 + 640 + 954", *ttm_in)
DV("29.7%", f"({TTM_R} - {TTM_C}) / {TTM_R}", *ttm_in)
DV("0.87", "10730 / " + TTM_R, ("$ 10.73 billion", "S2"), *ttm_in[:4])
DV("23.6%", "(626 - 478) / 626", ("$ 626 million", "S2"), ("$ 478 million", "S2"))
DV("7.4%", "626 / 8428", ("$ 626 million", "S2"), ("8,428", "S2"))
DV("36.0 GWh", "8.8 + 13.5 + 13.7", ("8.8", "S1"), ("13.5", "S1"), ("13.7", "S1"))
DV("32.5 GWh", "10.4 + 9.6 + 12.5", ("10.4", "S4"), ("9.6", "S4"), ("12.5", "S1"))
DV("10.8%", "(8.8 + 13.5 + 13.7 - (10.4 + 9.6 + 12.5)) / (10.4 + 9.6 + 12.5)", ("8.8", "S1"), ("13.5", "S1"), ("13.7", "S1"), ("10.4", "S4"), ("9.6", "S4"), ("12.5", "S1"))
DV("$210.3 million", "2881 / 13.7", ("2,881", "S1"), ("13.7", "S1"))
DV("$273.2 million", "3415 / 12.5", ("3,415", "S1"), ("12.5", "S1"))
DV("23.0%", "(3415 / 12.5 - 2881 / 13.7) / (3415 / 12.5)", ("3,415", "S1"), ("12.5", "S1"), ("2,881", "S1"), ("13.7", "S1"))
DV("$234.1 million", "8428 / (8.8 + 13.5 + 13.7)", ("8,428", "S2"), ("8.8", "S1"), ("13.5", "S1"), ("13.7", "S1"))
DV("$274.9 million", "8934 / (10.4 + 9.6 + 12.5)", ("8,934", "S2"), ("10.4", "S4"), ("9.6", "S4"), ("12.5", "S1"))
DV("39.5%", "(2408 - 1456) / 2408", ("2,408", "S1"), ("1,456", "S1"))
DV("20.4%", "(3139 - 2499) / 3139", ("3,139", "S1"), ("2,499", "S1"))
DV("10.3%", "2881 / 28046", ("2,881", "S1"), ("28,046", "S1"))
DV("17.4%", "954 / 5494", ("954", "S2"), ("5,494", "S1"))
DV("5.2%", "305 / 5882", ("$ 305 million", "S2"), ("5,882", "S2"))
DV("22.3%", "(1073 - 954) / (3415 - 2881)", ("1,073", "S2"), ("954", "S2"), ("3,415", "S2"), ("2,881", "S2"))
DV("$119 million", "1073 - 954", ("1,073", "S2"), ("954", "S2"))
DV("$8,743 million", "78669 - 69926", ("78,669", "S2"), ("69,926", "S2"))
DV("$889 million", "(399 + 923 + 1624) - (941 + 398 + 718)", ("399", "S4"), ("923", "S3"), ("1,624", "S1"), ("941", "S1"), ("398", "S1"), ("718", "S1"))
DV("-10.2%", "((399 + 923 + 1624) - (941 + 398 + 718)) / (78669 - 69926)", ("399", "S4"), ("923", "S3"), ("1,624", "S1"), ("941", "S1"), ("398", "S1"), ("718", "S1"), ("78,669", "S2"), ("69,926", "S2"))
DV("16.5%", "13014 / 78669", ("13,014", "S2"), ("78,669", "S2"))
DV("8.8%", "6134 / 69926", ("6,134", "S2"), ("69,926", "S2"))
DV("$6,986 million", "20000 - 13014", ("$20 billion", "S2"), ("13,014", "S2"))
DV("$103,570 million", "24901 + 22387 + 28236 + 28046", ("24,901", "S1"), ("22,387", "S1"), ("28,236", "S1"), ("28,046", "S1"))
DV("19.3%", "20000 / (24901 + 22387 + 28236 + 28046)", ("$20 billion", "S2"), ("24,901", "S1"), ("22,387", "S1"), ("28,236", "S1"), ("28,046", "S1"))
DV("15.9%", "152 / 956", ("152", "S1"), ("956", "S1"))
DV("$11,140 million", "(89289 + 1387 + 8136) - (79970 + 1924 + 5778)", ("89,289", "S1"), ("1,387", "S1"), ("8,136", "S1"), ("79,970", "S1"), ("1,924", "S1"), ("5,778", "S1"))
DV("~-27.4%", "(1624 - 718) * 4 * (1 - 152 / 956) / ((89289 + 1387 + 8136) - (79970 + 1924 + 5778))", ("1,624", "S1"), ("718", "S1"), ("152", "S1"), ("956", "S1"), ("89,289", "S1"), ("1,387", "S1"), ("8,136", "S1"), ("79,970", "S1"), ("1,924", "S1"), ("5,778", "S1"))
DV("$1.26 billion", "3.30 - 2.04", ("$ 3.30 billion", "S2"), ("$ 2.04 billion", "S2"))
DV("9.7%", "1260 / 13014", ("$ 3.30 billion", "S2"), ("$ 2.04 billion", "S2"), ("13,014", "S2"))
DV("1.14", "14897 / 13014", ("14,897", "S2"), ("13,014", "S2"))
DV("110 GWh", "40 + 20 + 50", ("40 GWh", "S1"), ("20 GWh", "S1"), ("50 GWh", "S1"))
DV("50.2 GWh", "14.2 + 8.8 + 13.5 + 13.7", ("14.2", "S1"), ("8.8", "S1"), ("13.5", "S1"), ("13.7", "S1"))
DV("45.6%", "(14.2 + 8.8 + 13.5 + 13.7) / (40 + 20 + 50)", ("14.2", "S1"), ("8.8", "S1"), ("13.5", "S1"), ("13.7", "S1"), ("40 GWh", "S1"), ("20 GWh", "S1"), ("50 GWh", "S1"))
DV("1.78", "400 / (105 + 120)", ("400 MW", "S1"), ("105 MW", "S1"), ("120 MW", "S1"))
DV("$65.5 million", "65526 / 1000", ("65,526", "S5"))
DV("3.15", "(2334064 - 2262830) / 2262830 * 100", ("2,334,064", "S5"), ("2,262,830", "S5"))
DV("3.15%", "(2334064 - 2262830) / 2262830", ("2,334,064", "S5"), ("2,262,830", "S5"))
# absorption scenarios (estimates): fixed cost = nine-month energy D&A annualized
DV("406.7", DA, ("$ 305 million", "S2"))
DV("$11,038.5 million", f"{TTM_R} * 0.9", *ttm_in[:4])
DV("$3,238.9 million", f"{TTM_R} * 0.9 - ({TTM_C} - {DA}) * 0.9 - {DA}", *ttm_in, ("$ 305 million", "S2"))
DV("29.3%", f"({TTM_R} * 0.9 - ({TTM_C} - {DA}) * 0.9 - {DA}) / ({TTM_R} * 0.9)", *ttm_in, ("$ 305 million", "S2"))
DV("$9,812 million", f"{TTM_R} * 0.8", *ttm_in[:4])
DV("$2,833.9 million", f"{TTM_R} * 0.8 - ({TTM_C} - {DA}) * 0.8 - {DA}", *ttm_in, ("$ 305 million", "S2"))
DV("28.9%", f"({TTM_R} * 0.8 - ({TTM_C} - {DA}) * 0.8 - {DA}) / ({TTM_R} * 0.8)", *ttm_in, ("$ 305 million", "S2"))
DV("$2,500.7 million", f"{TTM_R} * (3139 - 2499) / 3139", *ttm_in)

title = "Tesla: the battery maker in the AI power queue"
subtitle = ("Megapack demand from data centers is at a record while energy revenue falls, and Tesla's own AI compute build has "
            "nearly doubled its capital intensity.")
punchline = ("Data centers are filling Tesla's Megapack order book, but falling prices mean that volume is not yet becoming revenue, "
             "while Tesla's own AI build has nearly doubled its capital intensity.")
thesis = ("Tesla is becoming an AI infrastructure supplier from two directions. Its storage business reports its highest-ever order "
          "rate and backlog as data centers look for power, and SpaceX alone bought $626 million of Megapacks in nine months. Meanwhile "
          "Tesla expects more than $20 billion of 2026 capex, driven first by its AI initiatives, including compute and data centers. The catch: third-quarter energy revenue fell 16% as "
          "unit prices dropped, so the order book is growing faster than the revenue.")

tiles = [
 {"value": "$10.73 billion", "label": "Energy contract value not yet delivered on contracts longer than one year at the end of September 2026; $4.80 billion is expected within 12 months. A contract value, not a take-or-pay floor", "cites": ["S2"]},
 {"value": "-16%", "label": "Change in third-quarter 2026 energy generation and storage revenue against a year earlier, to $2,881 million, while storage deployed rose to 13.7 GWh from 12.5 GWh", "cites": ["S1", "S2"]},
 {"value": "16.5%", "label": "Capital expenditure as a share of revenue in the first nine months of 2026 (derived), against 8.8% a year earlier; Tesla expects capex in excess of $20 billion for the year", "cites": ["S1", "S2"]},
 {"value": "$626 million", "label": "Megapack revenue from SpaceX, a related party, in the first nine months of 2026: 7.4% of energy segment revenue (derived) at a 23.6% gross margin (derived)", "cites": ["S2"]},
]

sections = [
 {"heading": "The order book: data centers are queuing for Megapacks",
  "kicker": "Storage demand is at a record and increasingly tied to AI power needs, but no buyer's minimum purchase is disclosed.",
  "paragraphs": [
   P("Tesla's own words put data centers at the centre of its storage story. Its third-quarter 2026 update reports the highest-ever order rate and backlog "
     "for the energy storage business, calls storage \"the fastest way to add power to the existing grid\" and \"critical to data center uptime\", and says "
     "it expects rising data center demand to continue driving demand for its products. The same update says storage demand is \"increasingly aligned\" "
     "with what Tesla calls SI (super intelligence) infrastructure demand, as grid constraints and power availability open more sites for Megapack. "
     "It pitches the product for supplying large data center loads, buffering oscillating demand and helping interconnection grid-compliance, both on and "
     "off the grid, with less local fossil fuel generation.", "S1"),
   P("The quarterly report puts a size on the book. At the end of September 2026 the transaction price allocated to unsatisfied energy performance "
     "obligations on contracts longer than one year was $10.73 billion, of which Tesla expects to recognize $4.80 billion in the next 12 months. Customer "
     "prepayments recorded as energy deferred revenue rose to $3.30 billion from $2.04 billion at the end of 2025, mainly because of contractual payment "
     "terms. Both are contract values rather than floors: Tesla warns that changes in incentives or tariffs may affect the transaction price or its ability "
     "to execute these contracts, and it discloses no minimum purchase commitment from any buyer. Set against trailing four-quarter energy revenue of "
     "$12,265 million (derived), the long-dated book covers about 0.87 years of sales (derived): large, but not a multi-year backlog.", "S1", "S2"),
   P("The clearest data center buyer sits inside the Musk group. Tesla recognized $221 million of revenue in the third quarter and $626 million in the "
     "first nine months of 2026 from SpaceX for its purchases of Megapack, against $171 million and $478 million of cost of revenues. At the end of "
     "September accounts receivable from SpaceX were $729 million, including milestone billings and capacity reservations, and Tesla carried $648 million "
     "of deferred revenue on those contracts; $588 million of the receivable related to Megapacks not yet delivered. Gross margin on the SpaceX sales was "
     "23.6% over nine months (derived), well below the 30.2% the whole segment earned. Trade press has tracked the same buyer in the field: Canary Media "
     "counted 720 Megapack containers at the Colossus 2 data center in Memphis, and Data Center Dynamics reported $250m of Megapacks installed at the "
     "Starbase data center site in Texas.", "S2", "S15", "S11"),
   P("Outside the group the evidence is secondary but points the same way. ESS News reported that Nvidia's new battery qualification program for AI "
     "data centers named just three initial suppliers: Tesla, LG and Hitachi. Tesla Energy also agreed to supply Megapacks to Zhero in Italy for "
     "projects totalling 3 GWh. None of these reports gives a price or a minimum volume, so none should be read as committed revenue; together they "
     "say Megapack is on the short list wherever a data center needs power faster than the grid can deliver it.", "S14", "S16"),
  ]},
 {"heading": "The numbers: volume up, dollars down",
  "kicker": "Storage deployments grew, but segment revenue shrank as Megapack prices fell and tariff refunds were paid out.",
  "paragraphs": [
   P("Energy generation and storage revenue fell $534 million, or 16%, to $2,881 million in the third quarter of 2026 against a year earlier, and "
     "$506 million, or 6%, to $8,428 million over nine months. Tesla attributes the decline to tariff refunds for certain Megapack customers, a lower "
     "average selling price per Megapack unit, fewer Powerwall deployments and fewer solar retrofit cash deployments, partly offset by more Megapack "
     "deployments. Storage deployed rose to 13.7 GWh from 12.5 GWh in the quarter, and to 36.0 GWh from 32.5 GWh over nine months (derived), "
     "an increase of 10.8% (derived).", "S1", "S2", "S4"),
   P("Revenue per unit of storage is where the pressure shows. Segment revenue per GWh deployed, a rough proxy because it also includes Powerwall "
     "and solar, fell to about $210.3 million in the third quarter from $273.2 million a year earlier (derived), down 23.0% (derived), and to "
     "$234.1 million from $274.9 million over nine months (derived). Costs fell faster than revenue in the quarter, helped by tariff refunds and a lower "
     "average cost per Megapack, so segment gross margin rose to 33.1% from 31.4%; over nine months it slipped to 30.2% from 30.3%. Quarterly margins "
     "have swung widely, from 39.5% in the first quarter of 2026 to 20.4% in the second (derived), which makes any single quarter a poor guide to "
     "the underlying price trend.", "S1", "S2", "S4"),
   P("The rest of Tesla frames the storage numbers. Total revenue was $28,046 million in the third quarter, roughly flat on a year earlier, while income "
     "from operations fell to $718 million from $1,624 million as research and development rose 69% to $2,761 million, driven by SI and other programs "
     "such as Optimus, silicon development and battery technologies. Energy contributed 10.3% of third-quarter revenue (derived) but 17.4% of gross "
     "profit (derived), so storage remains one of the better-margin businesses Tesla runs even after a year of falling prices.", "S1", "S2"),
  ]},
 {"heading": "Unit economics: cheap to absorb, hard to price",
  "kicker": "Storage needs little fixed capital; the capital Tesla is deploying goes mostly to compute and factories, and it is not yet earning a return.",
  "paragraphs": [
   P("Storage itself carries little fixed cost. Depreciation and amortization in energy cost of revenues was $305 million over nine months, about 5.2% "
     "of energy cost of revenues (derived), so lost volume mostly saves Tesla variable cost. Year on year, the quarter's lost revenue carried a gross "
     "margin of 22.3% (derived: $119 million less gross profit on $534 million less revenue), below the 31.4% base, which is why margin rose as revenue "
     "fell. The exposure in this business is price, not volume: the absorption scenarios below show a volume fall of a fifth trimming margin by less than a "
     "point, while a return to the second-quarter margin would cut gross profit by about a third.", "S2"),
   P("Tesla as a whole shows negative operating leverage. Over nine months revenue rose by $8,743 million (derived) while income from operations fell "
     "by $889 million (derived), an incremental operating margin of -10.2% (derived), because operating expenses for SI, Optimus and silicon grew faster "
     "than gross profit. Capital intensity has nearly doubled: capital expenditures of $13,014 million were 16.5% of revenue over nine months (derived), "
     "against $6,134 million and 8.8% a year earlier (derived). Tesla expects capex in excess of $20 billion in 2026, driven by its SI initiatives "
     "including compute infrastructure and data centers, manufacturing and R&D lines and its fleet of company-operated SI-enabled assets. That implies at "
     "least $6,986 million in the fourth quarter (derived), and equals about 19.3% of trailing four-quarter revenue of $103,570 million (derived).", "S1", "S2", "S3", "S4"),
   P("The return on that new capital is negative so far. Annualizing the year-on-year fall in third-quarter operating income, taxing it at the quarter's "
     "15.9% effective rate (derived) and dividing by the $11,140 million rise in equity plus debt over the year (derived) gives an incremental return of "
     "about -27.4% (estimate). Customers fund only a slice: energy deferred revenue rose $1.26 billion in nine months (derived), 9.7% of capex (derived). "
     "Operating cash flow of $14,897 million still covered nine-month capex 1.14 times (derived), and in September 2026 Tesla entered into three credit "
     "agreements with aggregate commitments of $30 billion, saying heightened capex will necessitate funding beyond operating cash flow.", "S1", "S2"),
  ]},
 {"heading": "Capacity and the value chain",
  "kicker": "Tesla is adding storage factories faster than it fills them, and it is building its own AI training compute.",
  "paragraphs": [
   P("Installed Megapack capacity is now 110 GWh a year (derived): 40 GWh in California, 20 GWh in Shanghai and 50 GWh at the Texas Megafactory, "
     "which began production in the third quarter, plus more than 6 GWh of Powerwall capacity in Nevada. Trailing four-quarter deployments were "
     "50.2 GWh (derived), about 45.6% of that Megapack capacity (derived), though Tesla cautions that installed capacity is not the current production "
     "rate and Texas has only just started. Cell supply is the constraint Tesla flags: it shipped the first Megapacks built solely with "
     "its own LFP cells from a 7 GWh early-ramp line in Nevada, and says import tariffs and the One Big Beautiful Bill Act could significantly increase "
     "battery cell expenses.", "S1", "S2"),
   P("Tesla is also a data center operator in its own right. Its Texas training clusters list installed SI training compute of more than 105 MW for "
     "Cortex 1 and more than 120 MW for Cortex 2, up from more than 90 MW and more than 115 MW a quarter earlier, and Tesla plans to reach 400 MW by the "
     "end of the year, 1.78 times the two clusters' listed total (derived). The compute trains vehicle and humanoid robot autonomy software. Tesla is also "
     "building a semiconductor fab in Austin, where it plans to start commissioning equipment in 2027. In its first-quarter update it sized Cortex 2 at "
     "more than 130k H100-equivalent GPUs, a reminder that the build is measured in Nvidia-equivalent units.", "S1", "S3", "S4"),
   P("At the power train, Tesla is moving from batteries into conversion. Data Center Dynamics reported that Tesla unveiled Powercore at RE+ 2026, a "
     "medium-voltage platform combining a solid-state transformer, switchgear and inverter in one enclosure, rated 800 VDC to 2,000 VDC and delivering up "
     "to 7.4 MW in a single conversion step to data center servers, and named DG Matrix, Heron Power, Eaton and Siemens as competitors. Tesla has filed no "
     "revenue for it: it is a product announcement, and 7.4 MW is a ceiling rating, not a delivered volume.", "S12"),
  ]},
 {"heading": "The wallet: where the profit sits",
  "kicker": "",
  "paragraphs": [
   P("Tesla's filings size the storage wallet only through its own segment: $954 million of third-quarter energy gross profit, against $5,494 million "
     "for the whole company. Fluence, a listed storage integrator, earned gross profit of only $65.5 million (derived) on fiscal 2026 "
     "revenue of $2.3 billion, a 2.8% margin it blames on liquidated damages from project delays at its contract manufacturer and cost overruns on new "
     "products. That contrast shows how much of the storage profit pool Tesla's vertical integration keeps. Power equipment makers serving the same data "
     "centers earn more per quarter: Vertiv reported third-quarter operating profit of $984 million and Eaton's Electrical Americas segment $1.2 billion. "
     "None of these companies splits data center revenue from other storage or power sales, so these are business sizes, not data center wallets.",
     "S1", "S2", "S5", "S7", "S8"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("Grouped by what they sell, Tesla's energy segment lags on growth. In battery storage, Tesla's energy revenue fell 16% in its third quarter and "
     "Fluence's fiscal 2026 revenue grew 3.15% (derived) to $2.3 billion, even as Fluence booked record fourth-quarter orders of $3.5 billion and ended "
     "the year with an $8.9 billion backlog. Among companies selling other ways to power a data center, Bloom Energy's revenue grew 138.1% to "
     "$1,235.8 million, Vertiv's sales 55% organically to $4,313 million, Eaton's Electrical Americas 22% organically to $4.2 billion and GE Vernova's "
     "revenue 18% organically to $12.6B, with a Gas Power equipment backlog and slot reservations of 122 GW. Storage demand is strong across the "
     "industry; what separates the companies is pricing power. The comparison is not like for like: periods, fiscal years and segment definitions "
     "differ, and no source here states market shares.", "S2", "S5", "S6", "S7", "S8", "S9"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of Tesla rose sharply from June, and most of the weighted signal is operating news rather than share-price commentary.",
  "paragraphs": [
   P("Faraday's weighted signal for Tesla climbed from 12.25 in January to 64.90 in June and, after a summer dip, reached 65.90 in November, across "
     "779 distinct headlines from January to November. Operating news dominated: in November operating headlines weighted 30.45 against 8.15 for market "
     "commentary. The pack held only 3 issuer or filing items at full weight, so the line is driven by trade and business publishers, with aggregators "
     "counted at a quarter weight.", "S10"),
   P("The November stories were about power for AI: the Powercore launch and reports of Megapacks at SpaceX's Starbase data center site. "
     "Energy-Storage.news framed the third quarter as revenues falling despite the second-highest quarterly deployments, and in an earlier look at "
     "Megapack 3 noted that Tesla, a pioneer of grid-scale storage, has faced increasing competition in the past few years. That matches the filed "
     "record: demand indicators at records, price per unit down.", "S10", "S11", "S12", "S13", "S17"),
   P("The policy backdrop cuts both ways. Tesla says import tariffs and the One Big Beautiful Bill Act could significantly increase battery cell "
     "expenses and weaken consumer demand, and third-quarter revenue already carried tariff refunds to certain Megapack customers. Against that, it sees "
     "AI-driven load growth creating openings for storage to stabilize the grid, shift energy to when it is needed most and provide additional power "
     "capacity, the same demand its order book reflects.", "S2"),
  ]},
]

figures = [
 {"type": "agreements_timeline", "title": "Megapack buyers, stakes and financing",
  "caption": "Each row starts in the month the purchase, agreement, investment or financing began or was reported. SpaceX values are Tesla's filed figures; the Colossus 2, Starbase and Zhero rows are trade press reports with no disclosed price or minimum volume.",
  "cites": ["S1", "S2", "S11", "S15", "S16"],
  "rows": [
   {"who": "SpaceX (related party), Megapack purchases", "date": "2026-01", "value": "$626 million", "note": "Revenue recognized in the first nine months of 2026; $648 million of deferred revenue at the end of September", "start": "2026-01", "end": None, "kind": "contract"},
   {"who": "SpaceX common stock (formerly xAI preferred shares)", "date": "2026-03", "value": "$2.00 billion", "note": "Ownership interest of less than 1%", "start": None, "end": None, "kind": "investment"},
   {"who": "Colossus 2 data center, Memphis", "date": "2026-07", "value": "720 Megapack containers", "note": "Counted in satellite imagery by Canary Media; battery size unclear", "start": None, "end": None, "kind": "contract"},
   {"who": "Megafactory Texas", "date": "2026-Q3", "value": "50 GWh", "note": "Planned capacity; production began in the third quarter", "start": None, "end": None, "kind": "capex"},
   {"who": "Zhero, Italy", "date": "2026-09", "value": "3 GWh", "note": "Megapack supply agreement reported by ESS News", "start": None, "end": None, "kind": "contract"},
   {"who": "Three credit agreements", "date": "2026-09", "value": "$30 billion", "note": "Aggregate commitments to support planned investments", "start": None, "end": None, "kind": "financing"},
   {"who": "SpaceX Starbase data center site, Texas", "date": "2026-11", "value": "Megapacks reported worth $250m", "note": "Installation reported by Data Center Dynamics", "start": None, "end": None, "kind": "contract"},
  ]},
 {"type": "financials", "title": "Energy generation and storage revenue and gross profit, by quarter",
  "caption": "$ millions, as printed in Tesla's quarterly updates (revenue and cost of revenues); gross profit is revenue less cost of revenues (derived), except the third quarters of 2025 and 2026, which the quarterly report prints.",
  "labels": {"series": {"sales": "Energy generation and storage revenue", "net_income": "Energy generation and storage gross profit"}, "margin": "gross margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"period": "Q1 2025", "sales": 2730, "net_income": 785},
   {"period": "Q2 2025", "sales": 2789, "net_income": 846},
   {"period": "Q3 2025", "sales": 3415, "net_income": 1073},
   {"period": "Q4 2025", "sales": 3837, "net_income": 1098},
   {"period": "Q1 2026", "sales": 2408, "net_income": 952},
   {"period": "Q2 2026", "sales": 3139, "net_income": 640},
   {"period": "Q3 2026", "sales": 2881, "net_income": 954},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the Tesla energy unit economics bridge",
  "caption": "Left: energy segment gross margin in the third quarter of 2025, on the revenue lost year over year, and in the third quarter of 2026. Centre: company capital expenditure in the first nine months of 2026 against operating cash flow and the rise in energy customer prepayments. Right: trailing four-quarter energy gross profit and three scenarios (estimates).",
  "method": "Segment revenue and cost of revenues from Tesla's quarterly updates; capex, operating cash flow and energy deferred revenue from the third-quarter 2026 quarterly report. Volume scenarios hold nine-month energy depreciation and amortization, annualized, as the only fixed cost; the price scenario applies the second-quarter 2026 segment gross margin to trailing revenue.",
  "labels": {"funding": "Operating cash flow and energy customer prepayments", "capital_head": "Capital: company capex vs funding", "absorption_head": "Absorption: energy gross profit if volume or price lags",
             "series": {"sales": "Energy generation and storage revenue", "net_income": "Energy generation and storage gross profit"}, "margin": "gross margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"panel": "margin", "label": "Energy gross margin, third quarter of 2025", "value": "31.4%", "kind": "reported"},
   {"panel": "margin", "label": "Margin on the revenue lost, year over year", "value": "22.3%", "kind": "derived"},
   {"panel": "margin", "label": "Energy gross margin, third quarter of 2026", "value": "33.1%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Capital expenditure, first nine months of 2026", "value": "$13,014 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, first nine months of 2026", "value": "$14,897 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Increase in energy deferred revenue, first nine months of 2026", "value": "$1.26 billion", "kind": "derived"},
   {"panel": "absorption", "label": "Trailing four quarters, actual", "sales": "$12,265 million", "net_income": "$3,644 million", "margin": "29.7%", "kind": "derived"},
  ]},
 {"type": "where_they_play", "title": "Where Tesla plays in an AI data center",
  "caption": "Tesla sells on-site battery storage and has announced medium-voltage power conversion; it also owns and operates its own training clusters. Its filings describe no cooling, networking or server products.",
  "cites": ["S1", "S4", "S12"],
  "rows": [
   {"area": "power_train", "role": "plays", "label": "Megapack and Megablock battery storage", "note": "Megapack capacity of 40 GWh in California, 20 GWh in Shanghai and 50 GWh in Texas"},
   {"area": "main_distribution", "role": "plays", "label": "Powercore medium-voltage solid-state transformer (announced)", "note": "Up to 7.4 MW per unit; no filed revenue"},
   {"area": "compute", "role": "plays", "label": "Own AI training clusters, Cortex 1 and Cortex 2 (as operator)", "note": "More than 105 MW and more than 120 MW installed; 400 MW planned by year-end"},
   {"area": "cooling", "role": "adjacent", "label": "Cooling", "note": "No products in Tesla's filings"},
   {"area": "rack_row", "role": "adjacent", "label": "Servers and accelerators", "note": "Not sold by Tesla; Cortex 2 sized in H100-equivalent GPUs"},
   {"area": "storage", "role": "adjacent", "label": "Data storage", "note": "No products in Tesla's filings"},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what AI load growth changes",
  "caption": "Latest reported quarter or fiscal year. Here the passive layer is battery energy storage, the active/system layer is data center power equipment and the compute layer is Tesla's own training capacity. Every company serves markets beyond data centers, so these are business sizes, not data center wallets.",
  "method": "Tesla energy gross profit from its third-quarter 2026 quarterly report; Fluence fiscal 2026 gross profit from its results release ($ thousands, restated in millions); Vertiv and Eaton operating profit from their third-quarter releases; Tesla compute from its third-quarter update. AI load effects from Tesla's update and Data Center Dynamics.",
  "labels": {"layers": {"passive": "Battery energy storage", "active_system": "Data center power equipment", "compute": "AI training compute"}, "shift": "AI data center load growth", "per_unit_head": "Tesla training compute (MW)"},
  "cites": ["S1", "S2", "S5", "S7", "S8", "S12"],
  "rows": [
   {"layer": "passive", "item": "Tesla energy generation and storage, third-quarter gross profit", "value": "$954 million", "unit": "USD", "kind": "reported", "cpo_effect": "Tesla says storage is critical to data center uptime and expects rising data center demand to keep driving Megapack demand"},
   {"layer": "passive", "item": "Fluence, fiscal 2026 gross profit", "value": "$65.5 million", "unit": "USD", "kind": "derived", "cpo_effect": "Record fourth-quarter orders of $3.5 billion, but liquidated damages from delays cut margins"},
   {"layer": "active_system", "item": "Vertiv, third-quarter operating profit", "value": "$984 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Eaton Electrical Americas, third-quarter operating profit", "value": "$1.2 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Named by Data Center Dynamics as a competitor to Tesla's Powercore in data center power conversion"},
   {"layer": "active_system", "item": "Tesla share of data center power and storage spend", "value": "Tesla does not split Megapack revenue by end market", "unit": "USD", "kind": "unsized", "cpo_effect": ""},
   {"layer": "compute", "item": "Tesla SI training compute, Cortex 1", "value": ">105", "unit": "MW", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "Tesla SI training compute, Cortex 2", "value": ">120", "unit": "MW", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "Tesla planned SI training compute by year-end", "value": "400 (company est.)", "unit": "MW", "kind": "company_estimate", "cpo_effect": "Tesla's own compute build drives capex in excess of $20 billion in 2026"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter or fiscal year, year-over-year revenue growth in reporting currency, organic where the company gives it. Passive here means battery energy storage; active/system means other equipment that powers data centers. Fiscal periods and segment definitions differ, so the comparison is not like for like, and no source states market shares.",
  "method": "Growth and revenue from each company's results release or quarterly report. Fluence growth is derived from its fiscal 2026 total revenue ($ thousands). Tesla and Bloom Energy give reported growth only.",
  "labels": {"layers": {"passive": "Battery energy storage", "active_system": "Data center power equipment"}},
  "cites": ["S2", "S5", "S6", "S7", "S8", "S9"],
  "rows": [
   {"company": "Tesla", "segment": "Energy generation and storage", "layer": "passive", "currency": "USD", "growth": -16, "growth_basis": "reported", "revenue": "$2,881 million", "note": "Third quarter 2026"},
   {"company": "Fluence", "segment": "Total", "layer": "passive", "currency": "USD", "growth": 3.15, "growth_basis": "reported", "revenue": "$2.3 billion", "note": "Fiscal year to September 2026; derived from total revenue"},
   {"company": "Bloom Energy", "segment": "Total", "layer": "active_system", "currency": "USD", "growth": 138.1, "growth_basis": "reported", "revenue": "$1,235.8 million", "note": "Third quarter 2026"},
   {"company": "Vertiv", "segment": "Total", "layer": "active_system", "currency": "USD", "growth": 55, "growth_basis": "organic", "revenue": "$4,313 million", "note": "Third quarter 2026; 61% reported"},
   {"company": "Eaton", "segment": "Electrical Americas", "layer": "active_system", "currency": "USD", "growth": 22, "growth_basis": "organic", "revenue": "$4.2 billion", "note": "Third quarter 2026"},
   {"company": "GE Vernova", "segment": "Total", "layer": "active_system", "currency": "USD", "growth": 18, "growth_basis": "organic", "revenue": "$12.6B", "note": "Third quarter 2026; 27% reported"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (products, capacity, orders, deployments, factories, compute, contracts, results), market commentary (share price, ratings, analysts, stock moves) or other.",
  "cites": ["S10"],
  "rows": [{"month": r["m"], "raw": r["raw"], "weighted": float(r["weighted"]),
            "by_theme": {"operating": float(r["operating"]), "market": float(r["market"]), "other": float(r["other"])}} for r in vel]},
]
for f in figures:
    if f["type"] == "signal_velocity":
        for r in f["rows"]:
            for k in ("weighted",):
                if r[k] == int(r[k]): r[k] = int(r[k])
            for k, v in r["by_theme"].items():
                if v == int(v): r["by_theme"][k] = int(v)

UE_C = ["S1", "S2", "S3", "S4"]
unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Energy segment gross margin on the revenue lost, third quarter of 2026 against a year earlier", "value": "22.3%", "kind": "derived", "formula": "(1,073 - 954) / (3,415 - 2,881); both changes are declines, against a 31.4% base margin", "cites": ["S2"]},
  {"key": "incremental_margin", "label": "Company incremental operating margin, first nine months of 2026 against a year earlier", "value": "-10.2%", "kind": "derived", "formula": "-((399 + 923 + 1,624) - (941 + 398 + 718)) / (78,669 - 69,926): operating income fell while revenue rose", "cites": ["S1", "S2", "S3", "S4"]},
  {"key": "capex_to_sales", "label": "Company capital expenditure to revenue, first nine months of 2026", "value": "16.5%", "kind": "derived", "formula": "13,014 / 78,669; a year earlier 6,134 / 69,926 = 8.8%", "cites": ["S2"]},
  {"key": "capex_to_sales", "label": "Planned 2026 capital expenditure against trailing four-quarter revenue", "value": "19.3%", "kind": "estimate", "formula": "more than 20,000 / (24,901 + 22,387 + 28,236 + 28,046); the guidance is a floor, so the ratio is a minimum", "cites": ["S1", "S2"]},
  {"key": "incremental_roic", "label": "Incremental after-tax operating return on the year's rise in equity plus debt, third quarter of 2026 annualized", "value": "~-27.4%", "kind": "estimate", "formula": "-(1,624 - 718) x 4 x (1 - 152 / 956) / ((89,289 + 1,387 + 8,136) - (79,970 + 1,924 + 5,778)); one quarter annualized, so noisy", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Increase in energy deferred revenue (customer prepayments), first nine months of 2026", "value": "$1.26 billion", "kind": "derived", "formula": "3.30 - 2.04 ($ billions); equal to 9.7% of nine-month capex", "cites": ["S2"]},
  {"key": "other", "label": "Long-dated energy contract value in years of trailing four-quarter energy revenue", "value": "0.87", "kind": "derived", "formula": "10,730 / (3,837 + 2,408 + 3,139 + 2,881)", "cites": ["S1", "S2"]},
  {"key": "other", "label": "Gross margin on Megapack sales to SpaceX, first nine months of 2026", "value": "23.6%", "kind": "derived", "formula": "(626 - 478) / 626", "cites": ["S2"]},
 ],
 "absorption": [
  {"scenario": "Energy volume -10% from the trailing four quarters at the same price; annualized depreciation and amortization stays fixed", "sales": "$11,038.5 million", "net_income": "$3,238.9 million", "margin": "29.3% (est.)", "kind": "estimate"},
  {"scenario": "Energy volume -20% from the trailing four quarters, same assumption", "sales": "$9,812 million", "net_income": "$2,833.9 million", "margin": "28.9% (est.)", "kind": "estimate"},
  {"scenario": "Revenue holds but the segment margin settles at the second-quarter 2026 level", "sales": "$12,265 million", "net_income": "$2,500.7 million", "margin": "20.4% (est.)", "kind": "estimate"},
 ],
 "verdict": ("Tesla's storage business is a good-margin, low-capital franchise whose problem is price, not demand: deployments rose 10.8% over nine "
             "months (derived) while revenue fell 6%, and lost volume would cost little because depreciation is only about 5.2% of segment cost "
             "(derived). The company around it is in a heavy investment phase, with capex at 16.5% of revenue (derived) and a negative incremental "
             "return so far (estimate). With no cost of capital in the sources, the build cannot be called value-accretive; energy revenue per GWh "
             "stabilizing while deployments rise, and operating income turning up as compute reaches 400 MW, would prove it."),
 "cites": UE_C,
}

change_view = [
 {"title": "Megapack prices keep falling", "text": "Segment revenue per GWh deployed already fell 23.0% year on year in the third quarter (derived). If the segment gross margin settled at the second-quarter 2026 level of 20.4% on trailing revenue of $12,265 million, energy gross profit would fall to about $2,500.7 million (estimate) from $3,644 million, while a 20% volume fall would leave about $2,833.9 million (estimate). Price, not demand, is the variable to watch."},
 {"title": "Data center power goes elsewhere, or stays in the family", "text": "Data centers can add power with gas turbines and fuel cells as well as batteries: GE Vernova's Gas Power equipment backlog and slot reservations reached 122 GW and Bloom Energy's quarterly revenue rose 138.1%. SpaceX already accounts for 7.4% of nine-month energy revenue (derived) at a 23.6% margin (derived) against 30.2% for the segment; if related-party buying grows while third-party prices fall, the mix dilutes margins further."},
 {"title": "The compute build does not pay back", "text": "Capex in excess of $20 billion in 2026 and an incremental return of about -27.4% so far (estimate) leave the case resting on SI products that do not yet earn revenue at scale. If operating income does not rise as compute reaches 400 MW, the $30 billion of credit commitments signed in September 2026 fund the build rather than reward it, and the storage franchise becomes the cash engine for a riskier bet."},
]

take = {
 "position": ("We think Tesla is a credible, high-margin battery supplier to AI data centers whose order book is growing faster than its revenue, "
              "inside a company spending heavily on its own AI compute. Buyers should treat Megapack as expanding capacity with falling prices; "
              "investors should judge the energy segment on revenue per GWh and margin, not on backlog."),
 "basis": ("Highest-ever storage order rate and backlog; $10.73 billion of long-dated energy contract value; energy revenue down 16% in the third "
           "quarter on lower Megapack prices and tariff refunds; segment gross margin of 33.1%; company capex at 16.5% of revenue over nine months "
           "(derived) and guided above $20 billion for 2026. This is market intelligence, not investment advice."),
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Megapack capacity is expanding as Tesla adds the 50 GWh Texas Megafactory and its own LFP cells, while unit prices are falling: segment revenue per GWh deployed dropped 23.0% year on year (derived). Negotiate on price and delivery dates, ask for the capacity-reservation terms SpaceX received, and note that Nvidia's qualified list for AI data center batteries names only Tesla, LG and Hitachi.", "cites": ["S1", "S2", "S14"]},
  {"persona": "institutional_investors", "implication": "Backlog is not revenue here. The long-dated energy book of $10.73 billion covers about 0.87 years of trailing sales (derived), price erosion turned higher deployments into lower revenue, and the company's incremental operating margin was -10.2% over nine months (derived) as SI spending rose. Track revenue per GWh and the SpaceX share of energy revenue before paying for the data center story.", "cites": ["S1", "S2", "S3", "S4"]},
  {"persona": "competing_vendors", "implication": "Tesla competes on integration: it makes cells, packs and now medium-voltage conversion with Powercore, and earned a 33.1% energy gross margin in the third quarter while Fluence earned 2.8% for its fiscal year. Integrators without their own cells face Tesla's cost base, and power equipment vendors such as Eaton and Siemens now face it in solid-state transformers, though Powercore has no filed revenue yet.", "cites": ["S2", "S5", "S12"]},
 ],
}

watch = [
 {"when": "Early January 2027, fourth-quarter production, deliveries and storage deployments", "date": "2027-01-02", "estimated": True,
  "trigger": "Whether fourth-quarter storage deployments beat the 14.2 GWh of the fourth quarter of 2025 as the Texas Megafactory ramps.", "cites": ["S1"]},
 {"when": "Late January 2027, fourth-quarter and full-year 2026 update and annual report", "date": "2027-01-28", "estimated": True,
  "trigger": "Actual 2026 capex against guidance of more than $20 billion, plans for 2027, and whether energy revenue per GWh stops falling.", "cites": ["S2"]},
 {"when": "Early February 2027, Fluence first-quarter fiscal 2027 results", "date": "2027-02-05", "estimated": True,
  "trigger": "Whether Fluence converts its $8.9 billion backlog at better margins than the 2.8% of fiscal 2026, a read on storage pricing across the industry.", "cites": ["S5"]},
 {"when": "Late April 2027, first-quarter 2027 update", "date": "2027-04-22", "estimated": True,
  "trigger": "Whether SI training compute reached the planned 400 MW and how much Texas Megapack output and in-house LFP cells add.", "cites": ["S1"]},
 {"when": "During 2027, Austin fab", "date": "2027-12-31", "estimated": True,
  "trigger": "Start of equipment commissioning at the Austin semiconductor fab, which Tesla plans for 2027.", "cites": ["S1"]},
]

sources = [
 {"id": "S1", "title": "Tesla third quarter 2026 update (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1318605/000162828026066738/exhibit9914.htm", "date": "2026-10-21", "tier": "VRF", "used_for": "Highlights, financial and operational summary, energy and SI compute capacity, statement of operations, balance sheet and cash flows"},
 {"id": "S2", "title": "Tesla quarterly report for the period ended 30 September 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/1318605/000162828026066775/tsla-20260930.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Energy segment results and margins, deferred revenue and performance obligations, SpaceX Megapack sales, capex guidance, credit agreements, cash flows"},
 {"id": "S3", "title": "Tesla second quarter 2026 update (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1318605/000162828026049213/exhibit991.htm", "date": "2026-07-22", "tier": "VRF", "used_for": "Second-quarter 2025 and 2026 energy revenue and cost, compute capacity a quarter earlier"},
 {"id": "S4", "title": "Tesla first quarter 2026 update (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1318605/000162828026026551/exhibit991.htm", "date": "2026-04-22", "tier": "VRF", "used_for": "First-quarter 2025 energy revenue and cost, early-2025 storage deployments, Cortex 2 sizing"},
 {"id": "S5", "title": "Fluence Energy fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1868941/000186894126000056/flncq4andfullfy26earningsp.htm", "date": "2026-11-23", "tier": "VRF", "used_for": "Peer: revenue, gross profit, orders, backlog"},
 {"id": "S6", "title": "GE Vernova third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1996810/000199681026000162/gevpressrelease3q26.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: revenue, organic growth, Gas Power backlog"},
 {"id": "S7", "title": "Eaton third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000037/etn09302026exhibit99.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer: Electrical Americas sales, organic growth and operating profit"},
 {"id": "S8", "title": "Vertiv third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: net sales, organic growth and operating profit"},
 {"id": "S9", "title": "Bloom Energy third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1664703/000162828026066890/ex991_q326financialresults.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Peer: revenue and growth"},
 {"id": "S10", "title": "Faraday evidence pack for Tesla, weighted signal computation", "url": "faraday:evidence-pack/f5a47c03-bd1b-4d97-bd6c-aa53f863f7ba", "date": "2026-12-05", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S11", "title": "Data Center Dynamics: SpaceX installs $250m worth of Tesla Megapack batteries at Starbase data center site", "url": "https://www.datacenterdynamics.com/en/news/spacex-installs-250m-worth-of-tesla-megapack-batteries-at-starbase-data-center-site-in-texas-report/", "date": "2026-11-27", "tier": "SRC", "used_for": "Starbase Megapack installation"},
 {"id": "S12", "title": "Data Center Dynamics: Tesla unveils Powercore solid-state transformer platform aimed at data centers", "url": "https://www.datacenterdynamics.com/en/news/tesla-unveils-powercore-solid-state-transformer-platform-aimed-at-data-centers/", "date": "2026-11-19", "tier": "SRC", "used_for": "Powercore ratings and named competitors"},
 {"id": "S13", "title": "Energy-Storage.news: Tesla Q3 2026 energy storage revenues fall despite second-highest quarterly deployments", "url": "https://www.energy-storage.news/tesla-q3-2026-energy-storage-revenues-fall-despite-second-highest-quarterly-deployments/", "date": "2026-10-23", "tier": "SRC", "used_for": "Trade framing of the third quarter"},
 {"id": "S14", "title": "ESS News: Nvidia launches BESS qualification program for AI data centers, names just Tesla, LG, Hitachi", "url": "https://www.ess-news.com/2026/09/22/nvidia-launches-bess-qualification-program-for-ai-data-centers-names-just-tesla-lg-hitachi/", "date": "2026-09-22", "tier": "SRC", "used_for": "Nvidia qualified battery suppliers"},
 {"id": "S15", "title": "Canary Media: xAI has quietly built a massive battery at its Memphis data center hub", "url": "https://www.canarymedia.com/articles/batteries/xai-massive-battery-memphis-data-center", "date": "2026-09-11", "tier": "SRC", "used_for": "Megapack count at Colossus 2"},
 {"id": "S16", "title": "ESS News: Zhero and Tesla Energy sign agreement for 3 GWh of BESS in Italy", "url": "https://www.ess-news.com/2026/09/10/zhero-and-tesla-energy-sign-agreement-for-3-gwh-of-bess-in-italy/", "date": "2026-09-10", "tier": "SRC", "used_for": "Zhero supply agreement"},
 {"id": "S17", "title": "Energy-Storage.news: Under the hood: inside Tesla's Megapack 3 as Texas production begins", "url": "https://www.energy-storage.news/under-the-hood-inside-teslas-megapack-3-as-texas-production-begins/", "date": "2026-09-04", "tier": "SRC", "used_for": "Competition in grid-scale storage"},
]

spec = {
 "company_uid": "cmp_bc250e0d83c37b09", "title": title, "subtitle": subtitle, "punchline": punchline, "tier": "standard",
 "as_of": "2026-12-05", "byline": "Faraday Intelligence", "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections,
 "figures": figures, "take": take, "unit_economics": unit_economics, "change_view": change_view, "watch": watch,
 "sources": sources, "derived": derived,
 "change_log": "v1, 2026-12-05: spec written from BL4 evidence pack f5a47c03-bd1b-4d97-bd6c-aa53f863f7ba and SEC EDGAR primary documents fetched the same day; peer releases for GE Vernova, Eaton, Vertiv and Bloom Energy reused verbatim from the Eaton and Bloom Energy briefing evidence.",
}
json.dump(spec, open(os.path.join(B, 'spec.json'), 'w'), indent=1, ensure_ascii=False)
print('derived', len(derived), 'figures', len(figures))
