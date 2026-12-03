# Builds spec.json for the Chips & Density Sector (BL4-10, FDY-581). Run from the topic folder.
import json, os, re
ROOT = '../..'
MAP = {}
for line in open('build/build-evidence.py'):
    m = re.match(r"\s*'(S\d+)': \('([^']+)','(S\d+)','([^']+)'\)", line)
    if m: MAP[m.group(1)] = (m.group(2), m.group(3))
def kind_of(title, tier):
    t = title.lower()
    if tier == 'SRC': return 'news'
    if 'exhibit 99' in t or 'release' in t: return 'company_release'
    if '10-q' in t or 'prospectus' in t or '8-k' in t: return 'filing'
    return 'company_release'
USED = {'S2':'NVIDIA quarter: Data Center revenue, margin, outlook, platforms, customers','S3':'NVIDIA supply, cloud and lease commitments',
 'S4':'AMD quarter: Data Center revenue, outlook, Helios customers','S5':'AMD acquisitions and customer warrants','S6':'AMD warrant terms for Meta',
 'S7':'AMD and Meta 6 gigawatt agreement','S8':'AMD and OpenAI 6 gigawatt agreement','S9':'Broadcom quarter: AI semiconductor revenue and outlook',
 'S10':'Broadcom remaining performance obligations and purchase commitments','S11':'Broadcom agreements with Google and Anthropic','S12':'Broadcom agreements with Apple',
 'S13':'Broadcom residual value support for AI rack leases','S14':'Micron fiscal fourth quarter: revenue, margin, capital expenditure','S15':'TSMC quarter: revenue, node mix, outlook',
 'S16':'Samsung quarter: memory, HBM4, capital expenditure','S17':'Intel quarter: Data Center and AI, Foundry, outlook','S18':'Intel common stock offering',
 'S19':'Marvell quarter and Lumentum acquisition','S20':'HBM4 capacity and sold-out supply','S21':'Chip shipments to China halted under export controls',
 'S22':'Anthropic and Amazon capacity and Trainium commitment','S23':'Anthropic committed compute spend','S24':'CoreWeave backlog and its timing','S25':'CoreWeave convertible notes'}
sources = [{"id":"S1","title":"Faraday signals and Threads, Chips & Density, queried 3 December 2026","url":"faraday:evidence-pack/fabbed91-2811-4664-b2e7-1e3ac8015377","date":"2026-12-03","tier":"SRC","used_for":"Thread counts and monthly signal velocity","kind":"database"}]
for sid in sorted(MAP, key=lambda x:int(x[1:])):
    folder, key = MAP[sid]
    o = [x for x in json.load(open(os.path.join(ROOT, folder, 'spec.json')))['sources'] if x['id']==key][0]
    sources.append({"id":sid,"title":o['title'],"url":o['url'],"date":o['date'],"tier":o['tier'],"used_for":USED[sid],"kind":o.get('kind') or kind_of(o['title'],o['tier'])})
P = lambda text, *cites: {"text": text, "cites": list(cites)}
sections = [
 {"key":"market","heading":"The market","kicker":"Data center chip spending runs through a handful of suppliers","paragraphs":[
  P("Chips & Density is the Sector where the AI build starts. Every data center decision downstream, from power per rack to cooling to the size of a campus, follows from which accelerators are installed and how many. The spending is already very large. In their latest quarters NVIDIA reported Data Center revenue of $107.6 billion, Broadcom AI semiconductor revenue of $16.7 billion, AMD Data Center revenue of $8.5 billion and Intel Data Center and AI revenue of $7.3 billion. Together that is $140.1 billion of quarterly data center chip revenue at four companies, and NVIDIA alone accounts for about 76.8% of it. The quarters do not line up exactly, because the four companies keep different fiscal calendars, but the ranking is clear.", "S2","S9","S4","S17"),
  P("Growth is fastest where the challenger and custom silicon sits. NVIDIA's Data Center revenue grew 110% year over year, AMD's 97%, Intel's Data Center and AI revenue 78% and Marvell's data center revenue 75%. Broadcom's AI semiconductor revenue grew 221%, and it guided to $21.7 billion for the next quarter, up 236%. NVIDIA guided to $130.0 billion of total revenue and AMD to approximately $17 billion. The leader is still compounding from a very large base, while the challengers grow faster from smaller ones.", "S2","S4","S9","S17","S19"),
  P("Behind the accelerator makers sit the foundry and memory suppliers, whose revenue now moves with the same cycle. TSMC reported third-quarter revenue of $46.72 billion, up 41.2% in US dollars, with 7-nanometer and more advanced technologies at 79% of wafer revenue. Micron's fiscal fourth-quarter revenue was $54.23 billion against $11.32 billion a year earlier, and Samsung's Memory Business set all-time highs for quarterly revenue and operating profit. The upstream suppliers are no longer a cost line in this Sector; they are a second profit pool.", "S15","S14","S16"),
  P("Faraday recorded 1,161 signals in this Sector in the 90 days to 3 December 2026. GPU Architecture & Roadmap dominates with 728, followed by Competing Silicon & Merchant Accelerators with 88 and Hyperscaler-Class Silicon & Custom Accelerators with 45. Memory (HBM & Next-Gen) has 36 and Advanced Packaging & Substrate Capacity 16, which understates how much those Threads now matter to cost and timing.", "S1"),
 ]},
 {"key":"shift","heading":"The shift","kicker":"From chips to racks, gigawatts and memory","paragraphs":[
  P("The unit of purchase has changed. Buyers no longer order accelerators by the thousand; they sign for capacity by the gigawatt. Meta agreed to deploy up to 6 gigawatts of AMD Instinct GPUs, OpenAI signed its own 6 gigawatt agreement with AMD, Anthropic will access approximately 3.5 gigawatts of TPU-based capacity through Broadcom beginning in 2027, and Anthropic's agreement with Amazon covers up to 5 gigawatts built partly on Amazon's own Trainium chips. NVIDIA has shipped Vera Rubin NVL72, and AMD is scaling production of its Helios rack-scale system. A rack, not a chip, is now the product, which pulls power density and cooling decisions into the chip supplier's roadmap.", "S2","S4","S7","S8","S11","S22"),
  P("Memory has become the binding constraint. NVIDIA's supply commitments rose from $279 billion to $390 billion in one quarter, primarily for the multi-year procurement of memory. Micron's gross margin reached 86.8% of revenue, up from 44.7% a year earlier. Samsung says it significantly scaled up sales of HBM4, and a trade report says its 2027 HBM supply is already sold out, with demand expected to far exceed industry supply. When the scarce part is memory rather than logic, pricing power moves to the memory makers, and the accelerator makers protect their roadmaps by committing years ahead.", "S3","S14","S16","S20"),
  P("Custom silicon is the second shift. Broadcom has a long-term agreement to develop and supply custom TPUs for Google's future generations, new multi-year agreements to supply custom ASICs to Apple through 2031, and remaining performance obligations of approximately $179.2 billion, including a long-term contract for custom AI accelerators. Anthropic has committed more than $100 billion over the next ten years to AWS technologies, including Trainium. Hyperscalers want a second source and a lower cost per unit of compute; custom accelerators give them both, at the price of a long design commitment with one partner.", "S10","S11","S12","S22"),
  P("Process technology is the third. TSMC's 2-nanometer node already accounts for 8% of wafer revenue and 3-nanometer for 33%, and Intel has released its 14A process design kit while its Foundry revenue grew 58% to $6.7 billion. Leading-edge wafers set how many accelerators can be built in a year, whatever the order book says, and TSMC expects a steep ramp-up of 2-nanometer in the fourth quarter.", "S15","S17"),
 ]},
 {"key":"companies","heading":"The companies that matter","kicker":"One leader, two challengers and the suppliers they all depend on","paragraphs":[
  P("NVIDIA remains the reference point. Its Data Center revenue of $107.6 billion rose 110%, its gross margin was 74.8%, and its customers range from the largest clouds to Meta, OpenAI, CoreWeave, Nebius and Anthropic. It has used its cash to lock in supply, with $390 billion of supply commitments and $102 billion of cloud service agreements and data center lease commitments. That scale is its advantage: no rival can secure memory and leading-edge capacity on the same terms or at the same volume.", "S2","S3"),
  P("AMD is the merchant challenger with the most momentum. Data Center revenue reached a record $8.5 billion, up 97%, and the company expects fourth-quarter revenue of approximately $17 billion. Its two 6 gigawatt agreements, with OpenAI and Meta, each come with a warrant for up to 160 million AMD shares that vests as purchases reach milestones, so AMD has in effect paid in equity for anchor demand. Anthropic, Meta, Microsoft, OpenAI and Oracle Cloud Infrastructure are already running workloads on its first Helios systems.", "S4","S5","S6","S7","S8"),
  P("Broadcom is the custom-silicon winner. AI semiconductor revenue was $16.7 billion, up 221%, inside total revenue of $29.6 billion, and it expects $21.7 billion of AI revenue next quarter. Its customers include Google and Apple, and Anthropic through Google's TPUs. It is also lending its balance sheet: Broadcom has agreed to provide residual value support for AI racks leased to a customer, with a maximum potential liability of approximately $43 billion.", "S9","S11","S12","S13"),
  P("TSMC is the enabler every accelerator maker shares. Its third-quarter revenue rose 41.2% in US dollars to $46.72 billion, its gross margin was 66.4%, and it guided to $52.3 billion to $54.3 billion for the fourth quarter. Intel is the turnaround to watch: its Data Center and AI revenue rose 78% to $7.3 billion and Foundry revenue rose 58%, but it guided fourth-quarter revenue to $15.0 billion to $16.0 billion, below the third quarter's $16.5 billion, and raised $20 billion of equity in August to fund its plan.", "S15","S17","S18"),
  P("Micron and Samsung are the memory side of the trade. Micron's fiscal fourth-quarter revenue rose to $54.23 billion from $11.32 billion, a 379.3% increase, with net income of $37.70 billion. Samsung's Device Solutions Division posted KRW 147.1 trillion of revenue and KRW 106.5 trillion of operating profit in the third quarter. SK Hynix expects HBM4 to surpass HBM3E in shipments and revenue in the fourth quarter. All three are adding capacity, but the same trade report expects demand to far exceed industry supply.", "S14","S16","S20"),
  P("Marvell is the networking and custom-silicon specialist on the edge of the group. Revenue was a record $3.155 billion, up 52%, with data center revenue growth accelerating to 75%, and it has agreed to acquire Lumentum in an all-stock transaction to add lasers, optical transceivers and optical circuit switching. As clusters grow to gigawatt scale, the links between chips matter almost as much as the chips themselves.", "S19"),
 ]},
 {"key":"money","heading":"Where the money is going","kicker":"Suppliers are financing their own demand","paragraphs":[
  P("The money now flows backwards as well as forwards. NVIDIA's supply commitments of $390 billion are more than three times its latest quarterly revenue of $115.8 billion. Broadcom has purchase commitments of $126.8 billion, of which $73.0 billion falls in fiscal 2028. Micron invested $27.37 billion in capital expenditures in fiscal 2026, and Samsung expects full-year 2026 capital expenditure of approximately KRW 84.4 trillion, KRW 76.8 trillion of it in the Device Solutions Division.", "S2","S3","S10","S14","S16"),
  P("Suppliers are also paying for demand. AMD issued warrants for up to 160 million shares each to two customers, and the Meta warrant's final tranche needs both a $600 share price and Meta purchasing six gigawatt equivalents of GPUs. Broadcom's residual value support covers the gap between 72.5% of the amount owed on a customer's rack leases and the value of the racks, up to approximately $43 billion. These arrangements win orders, but they put part of the buyer's risk on the supplier's balance sheet.", "S5","S6","S13"),
  P("Acquisitions and equity raises round out the flows. AMD agreed to buy Taalas, a developer of specialized inference silicon, for approximately $2.9 billion and World Labs for approximately $8.2 billion, both expected to close by the end of 2026. Marvell is buying Lumentum for stock. Intel sold $20 billion of common stock, with net proceeds of approximately $19.7 billion before the underwriters exercised their option in full.", "S5","S19","S18"),
  P("On the buying side, the commitments are just as large. Anthropic lists aggregate committed spend of approximately $900.9 billion, substantially all of it related to compute and infrastructure, and CoreWeave, one of the largest GPU buyers, carries $132.3 billion of unsatisfied performance obligations. Those commitments are what the chip makers' supply contracts are built on.", "S23","S24"),
 ]},
 {"key":"risks","heading":"The risks","kicker":"Memory, financing and export controls","paragraphs":[
  P("Three risks matter most. The first is memory: if HBM supply stays sold out into 2027, accelerator shipments will be set by memory allocation rather than demand, and the suppliers with the deepest commitments will take share. The second is financing: warrants, residual value support and multi-year supply commitments leave the chip makers partly exposed to their customers' credit, and Broadcom's backstop alone runs to approximately $43 billion. The third is policy: TSMC and Samsung reportedly halted some chip shipments to Chinese companies in response to new US export controls, a reminder that allocation can change by rule as well as by price.", "S20","S13","S21"),
  P("A quieter risk is substitution. Every custom accelerator a hyperscaler designs with Broadcom, and every rack bought from AMD, is capacity that does not go to the leader. Anthropic's capacity through Broadcom is, in Broadcom's own words, dependent on Anthropic's continued commercial success, so even the custom-silicon pipeline carries customer risk.", "S11"),
 ]},
]
UID = {'NVIDIA':'cmp_540df7f83845146f','AMD':'cmp_5dc984e2aef527ea','Broadcom':'cmp_e7fe7b2de018e182','TSMC':'cmp_dbcb5386990857bf','Samsung':'cmp_fe546279a62683de','Intel':'cmp_4e5bbaeafc82ab7a'}
C = lambda name, role, stance, mech, *cites: {"name":name,"company_uid":UID.get(name),"role":role,"stance":stance,"mechanism":mech,"cites":list(cites)}
companies = [
 C("NVIDIA","Merchant accelerator leader","winner","Data Center revenue of $107.6 billion, up 110%; supply commitments of $390 billion, mostly memory.","S2","S3"),
 C("AMD","Merchant accelerator challenger","winner","Data Center revenue of $8.5 billion, up 97%; two 6 gigawatt agreements backed by warrants for up to 160 million shares each.","S4","S5"),
 C("Broadcom","Custom accelerator and networking supplier","winner","AI semiconductor revenue of $16.7 billion, up 221%; residual value support of up to approximately $43 billion.","S9","S13"),
 C("TSMC","Leading-edge foundry","enabler","Revenue of $46.72 billion, up 41.2%; advanced technologies at 79% of wafer revenue.","S15"),
 C("Micron","Memory maker","winner","Fiscal fourth-quarter revenue of $54.23 billion against $11.32 billion a year earlier; gross margin 86.8%.","S14"),
 C("Samsung","Memory maker and foundry","enabler","Record memory revenue; scaled up HBM4 sales; 2026 capital expenditure of approximately KRW 84.4 trillion.","S16"),
 C("Intel","Processor maker and foundry","watch","Data Center and AI revenue up 78%; Foundry up 58%; $20 billion equity offering.","S17","S18"),
 C("Marvell","Networking and custom silicon","watch","Revenue of $3.155 billion, up 52%; data center growth of 75%; all-stock deal for Lumentum.","S19"),
]
V = [("2026-08",85,49,28,5,16),("2026-09",264,140.5,68,14.5,58),("2026-10",444,241,109.5,24.5,107),("2026-11",414,236,109,24.5,102.5)]
figures = [
 {"type":"signal_velocity","title":"Signal velocity: attention to chips keeps rising","caption":"Monthly signals in this Sector, August to November 2026.",
  "method":"Each signal counts once per source document per month; High conviction weighs 1.0, Medium 0.5 and Low 0.25, split by framing into operating news, market commentary and other. July is excluded because it carries only four distinct source documents and cannot be de-duplicated.",
  "cites":["S1"],"rows":[{"month":m,"raw":r,"weighted":w,"by_theme":{"operating":o,"market":mk,"other":ot}} for m,r,w,o,mk,ot in V]},
 {"type":"peers","title":"Growth among the companies that matter","caption":"Latest reported year-over-year growth, by layer; Samsung's figure is quarter on quarter, the only basis it reports.","cites":["S2","S4","S9","S17","S19","S14","S15","S16"],
  "labels":{"layers":{"passive":"Foundry and memory","active_system":"Accelerators and networking"}},"rows":[
   {"company":"Broadcom","layer":"active_system","currency":"USD","growth":221,"growth_basis":"reported","segment":"AI semiconductors"},
   {"company":"NVIDIA","layer":"active_system","currency":"USD","growth":110,"growth_basis":"reported","segment":"Data Center"},
   {"company":"AMD","layer":"active_system","currency":"USD","growth":97,"growth_basis":"reported","segment":"Data Center"},
   {"company":"Intel","layer":"active_system","currency":"USD","growth":78,"growth_basis":"reported","segment":"Data Center and AI"},
   {"company":"Marvell","layer":"active_system","currency":"USD","growth":75,"growth_basis":"reported","segment":"Data center"},
   {"company":"Micron","layer":"passive","currency":"USD","growth":379.3,"growth_basis":"reported","segment":"Fiscal Q4 revenue"},
   {"company":"TSMC","layer":"passive","currency":"USD","growth":41.2,"growth_basis":"reported","segment":"Revenue in US dollars"},
   {"company":"Samsung","layer":"passive","currency":"KRW","growth":15,"growth_basis":"reported","segment":"Device Solutions, quarter on quarter"},
 ]},
 {"type":"agreements_timeline","title":"Capacity is now contracted by the gigawatt","caption":"Supply agreements and support arrangements, by announcement date. Gigawatt figures are ceilings; only Meta's initial gigawatt is a disclosed binding commitment.","cites":["S8","S7","S6","S11","S12","S13","S3"],"rows":[
   {"who":"AMD","date":"2025-10","value":"up to 6 gigawatts with OpenAI","note":"First 1 gigawatt of MI450 GPUs from the second half of 2026","start":"2026-07","end":None,"kind":"customer"},
   {"who":"AMD","date":"2026-02","value":"up to 6 gigawatts with Meta; warrant for up to 160 million shares","note":"Binding commitment for the initial 1 gigawatt; warrant exercisable until February 2031","start":"2026-07","end":"2031-02","kind":"customer"},
   {"who":"Broadcom","date":"2026-04","value":"custom TPUs for Google; approximately 3.5 gigawatts for Anthropic","note":"Anthropic access begins in 2027 and depends on its commercial success; Google supply assurance up to 2031","start":"2027","end":"2031","kind":"customer"},
   {"who":"Broadcom","date":"2026-07","value":"custom ASICs for Apple","note":"Multi-year agreements extending the collaboration through 2031","start":"2026-07","end":"2031","kind":"customer"},
   {"who":"Broadcom","date":"2026-10","value":"residual value support of up to approximately $43 billion","note":"Covers the gap between 72.5% of amounts owed on rack leases and the racks' resale value","start":"2026-10","end":None,"kind":"capex"},
   {"who":"NVIDIA","date":"2026-11","value":"supply commitments of $390 billion","note":"Up from $279 billion a quarter earlier, primarily multi-year memory procurement","start":"2026-11","end":None,"kind":"capex"},
 ]},
 {"type":"capital_flows","title":"Where the money is going","caption":"Commitments, investment and deals, US$ millions.","cites":["S3","S10","S14","S5","S18","S13"],"rows":[
   {"from":"NVIDIA","to":"Component suppliers, mainly memory","amount_usd_m":390000,"period":"Fiscal 2027 Q3","flow_type":"offtake","status":"committed","source_ref":"S3"},
   {"from":"Broadcom","to":"Unconditional purchase commitments","amount_usd_m":126821,"period":"Fiscal 2026 Q3","flow_type":"offtake","status":"committed","source_ref":"S10"},
   {"from":"Broadcom","to":"Residual value support for AI rack leases","amount_usd_m":43000,"period":"2026 Q4","flow_type":"other","status":"committed","source_ref":"S13"},
   {"from":"Micron","to":"Capital expenditures","amount_usd_m":27370,"period":"Fiscal 2026","flow_type":"capex_commitment","status":"reported","source_ref":"S14"},
   {"from":"Equity investors","to":"Intel","amount_usd_m":20000,"period":"2026 Q3","flow_type":"equity","status":"committed","source_ref":"S18"},
   {"from":"AMD","to":"World Labs","amount_usd_m":8200,"period":"2026 Q3","flow_type":"m_and_a","status":"announced","source_ref":"S5"},
   {"from":"AMD","to":"Taalas","amount_usd_m":2900,"period":"2026 Q3","flow_type":"m_and_a","status":"announced","source_ref":"S5"},
 ]},
]
D = lambda value, formula, *inputs: {"value":value,"formula":formula,"inputs":[{"value":v,"source":s} for v,s in inputs]}
derived = [
 D("$140.1 billion","107.6 + 16.7 + 8.5 + 7.3",("$107.6 billion","S2"),("$16.7 billion","S9"),("$8.5 billion","S4"),("7.3","S17")),
 D("76.8%","107.6 / (107.6 + 16.7 + 8.5 + 7.3) * 100",("$107.6 billion","S2"),("$16.7 billion","S9"),("$8.5 billion","S4"),("7.3","S17")),
 D("$7.3 billion","7.3",("7.3","S17")),
 D("$6.7 billion","6.7",("6.7","S17")),
 D("379.3%","(54229 / 11315 - 1) * 100",("54,229","S14"),("11,315","S14")),
 D("$126.8 billion","126821 / 1000",("126,821","S10")),
 D("$73.0 billion","72952 / 1000",("72,952","S10")),
 D("390,000","390 * 1000",("$390 billion","S3")),
 D("43,000","43 * 1000",("$43 billion","S13")),
 D("27,370","27.37 * 1000",("$27.37 billion","S14")),
 D("20,000","20 * 1000",("$20 billion","S18")),
 D("8,200","8.2 * 1000",("$ 8.2 billion","S5")),
 D("2,900","2.9 * 1000",("$ 2.9 billion","S5")),
]
spec = {
 "profile":"topic-sector",
 "subject":{"type":"sector","key":"D1","name":"Chips & Density","briefing_id":"fabbed91-2811-4664-b2e7-1e3ac8015377"},
 "title":"Chips & Density: memory, not logic, now sets the pace of the AI build",
 "subtitle":"Accelerators are sold by the gigawatt, memory is sold out, and the chip makers are financing their own demand",
 "punchline":"NVIDIA's supply commitments jumped to $390 billion, mostly memory, as buyers contract for accelerators by the gigawatt, so whoever controls memory and leading-edge wafers now decides how fast capacity arrives.",
 "tier":"standard","as_of":"2026-12-03","byline":"Faraday Intelligence topics desk",
 "thesis":"The pace of the AI build is now set by chips, and increasingly by the memory and wafers around them. Through 2027 the suppliers that hold long-dated supply and capacity contracts, led by NVIDIA, the memory makers and Broadcom's custom silicon, should keep their pricing power, while buyers without allocations wait. The view fails if HBM supply loosens before 2027 or if the largest buyers slow their gigawatt commitments.",
 "tiles":[
  {"value":"$107.6 billion","label":"NVIDIA Data Center revenue in one quarter, up 110%","cites":["S2"]},
  {"value":"$390 billion","label":"NVIDIA supply commitments, mostly memory, up from $279 billion a quarter earlier","cites":["S3"]},
  {"value":"$16.7 billion","label":"Broadcom AI semiconductor revenue in one quarter, up 221%","cites":["S9"]},
  {"value":"6 gigawatts","label":"each of AMD's deployment agreements with Meta and with OpenAI","cites":["S7","S8"]},
 ],
 "sections":sections,"figures":figures,
 "take":{"position":"We expect chip and memory suppliers with long-dated contracts to keep their pricing power through 2027, because HBM supply is sold out, gigawatt-scale agreements are signed and custom silicon is so far adding to demand rather than replacing it.",
  "basis":"Based on the company filings and releases cited above, one trade report on memory capacity, and Faraday's signal counts for this Sector.","confidence":"moderate",
  "personas":[
   {"persona":"datacenter_design_engineering","implication":"Design for the rack, not the chip: with Vera Rubin NVL72 shipping, AMD scaling its Helios rack-scale system and buyers contracting by the gigawatt, power density, liquid cooling and floor loading need to be fixed together with the chip supplier's roadmap rather than after it.","cites":["S2","S4","S7"]},
   {"persona":"component_vendors","implication":"Memory, leading-edge wafers and optical links are where the shortage sits, so vendors in those layers can negotiate multi-year terms and prepayments now; NVIDIA's supply commitments rising to $390 billion show that buyers will commit years ahead to secure them.","cites":["S3","S19"]},
   {"persona":"growth_investors","implication":"The fastest growth is at the challengers and the memory makers, but part of it is underwritten by warrants, guarantees and customer commitments; weigh AMD's 97% Data Center growth and Broadcom's 221% AI growth against the equity and balance-sheet support behind them.","cites":["S4","S9","S6","S13"]},
  ]},
 "unit_economics":None,
 "change_view":[
  {"title":"Memory supply loosens","text":"If HBM capacity additions outrun demand before 2027, memory margins fall, allocation stops deciding shipments and the advantage of NVIDIA's large supply commitments narrows, giving smaller accelerator makers more room."},
  {"title":"Custom silicon wins faster","text":"If hyperscalers move most new capacity to their own accelerators, Broadcom and the foundries gain while merchant GPU growth slows, and the Sector's profit pool shifts from one leader to several design partners."},
  {"title":"Buyers pull back","text":"If the largest buyers slow their gigawatt commitments or cannot finance them, the warrants, guarantees and supply commitments that supported growth become exposure, and the Sector turns from shortage to surplus quickly."},
 ],
 "watch":[
  {"when":"1 April 2027","date":"2027-04-01","estimated":False,"trigger":"Interest on CoreWeave's 2.875% convertible notes starts to fall due. How easily one of the largest GPU buyers keeps raising money is a direct read on demand for accelerators bought on credit.","cites":["S25"]},
  {"when":"30 September 2028","date":"2028-09-30","estimated":False,"trigger":"End of the 24-month window in which CoreWeave expects to recognise 36% of its $132.3 billion backlog; slippage would signal slower deployment of the GPUs behind it.","cites":["S24"]},
  {"when":"31 December 2030","date":"2030-12-31","estimated":False,"trigger":"Date by which Anthropic expects approximately $451.6 billion of its committed spend, substantially all compute and infrastructure, to be incurred, the largest single test of buyer demand.","cites":["S23"]},
  {"when":"23 February 2031","date":"2031-02-23","estimated":False,"trigger":"Meta's warrant for up to 160 million AMD shares expires. Full vesting requires Meta to buy six gigawatt equivalents of AMD GPUs, so how much vests before then measures AMD's progress against the leader.","cites":["S6"]},
 ],
 "sources":sources,"derived":derived,"companies":companies,
 "momentum_call":{"call":"accelerating","because":"Weighted signal volume rose from 49.0 in August to 236.0 in November, and operating news on orders, capacity and results grew from 28.0 to 109.0 weighted signals.","cites":["S1"]},
 "change_log":"2026-12-03: first edition, BL4-10 topic-sector pilot.",
}
json.dump(spec, open('spec.json','w'), indent=1, ensure_ascii=False)
print('written')
