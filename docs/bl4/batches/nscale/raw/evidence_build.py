# Build evidence.json for the Nscale BL4 briefing. Every entry is a verbatim slice; passages joined with ' […] '.
import json, sys, os
D = os.path.dirname(os.path.abspath(__file__))
B = os.path.abspath(os.path.join(D, '..', '..'))
t = open(os.path.join(D, 's1a-20261112.txt')).read()
def cut(start, end, frm=0):
    i = t.index(start, frm); j = t.index(end, i) + len(end)
    return t[i:j]
S1 = [
    cut('For the six months ended June 30, 2026 and 2025, we generated revenues of $140.6 million', 'active or contracted as of that date.'),
    cut('In March 2026, we took a decisive step', 'establish our Energy & Power division.'),
    cut('As of the date of this prospectus, our infrastructure portfolio included approximately 50,000 active GPUs', 'select locations in the United States and APAC.'),
    cut('Our commercial arrangements are primarily structured as long-term, take-or-pay contracts.', 'we expect margins to stabilize at higher levels.'),
    cut('The following tables present summary consolidated financial data', 'Adjusted operating loss margin (4) (199 )% (185 )% (369 )% (66 )%'),
    cut('For example, we expect to fund the deployment required under the Anthropic Services Agreements through external financing', 'necessary level of capital expenditures to maintain and expand our operations.'),
    cut('A substantial portion of our committed revenue is driven by a limited number of customers with large contracts.', 'which provide for aggregate payments to us of up to approximately $44.6 billion,'),
    cut('However, as of the date of this prospectus, we have not obtained binding commitments for any of the financings required to fund performance under the Anthropic Services Agreements, and there can be no assurance', 'As a result, we expect Microsoft and Anthropic to be significant customers in future periods.'),
    cut('The leased sites accounted for approximately 15%', 'for the six months ended June 30, 2026.'),
    cut('Liquidity and Capital Resources As of June 30, 2026, we had $1.5 billion', 'there can be no assurance that additional capital will be obtained by us when required or on acceptable terms.'),
    cut('The following table summarizes our principal sources of liquidity:', 'refurbishment of our data center in Glomfjord, Norway.'),
    cut('As of June 30, 2026, in addition to the liabilities disclosed in the consolidated balance sheet', 'and all such financings remain in process.'),
    cut('From November 2024 through March 2026, we entered into a series of GPU infrastructure services agreements', 'the percentage is expected to continue to decrease in future years.'),
    cut('CONSOLIDATED STATEM ENTS OF CASH FLOWS (in millions, except share and per share data) Year ended December 31, 2025 2024', 'Net cash used in investing activities $ (658.5 ) $ (64.2 )'),
    cut('Remaining Performance Obligations Remaining performance obligations for contracts accounted for as service contracts', 'with the remainder expected to be recognized over the subsequent three years.'),
    cut('CONDE NSED CONSOLIDATED STATEMENTS OF CASH FLOWS (In millions) (Unaudited) Six months ended June 30, 2026 2025', 'Net cash provided by financing activities 1,628.4 50.0'),
]
ev = {"_note": ("S1: verbatim slices of Nscale plc's Amendment No. 1 to Form S-1 (filed 12 November 2026), fetched 2026-12-05 "
                "with public.artifact_body_sec_http_get (DB-side; sec.gov is unreachable from the container), HTML tags stripped by SQL "
                "regex, entities decoded with Python html.unescape, whitespace collapsed (raw/s1a-20261112.txt); passages joined with ' […] '. "
                "S2-S6: peer passages reused verbatim from docs/bl4/batches/nebius/evidence.json (S12, S1, S17, S13, S16 there; same SEC URLs). "
                "S7: computed with scripts/bl4/velocity.mjs from BL4 evidence pack db235596-bfc6-4ad3-bbdc-fd784c0f9660 (raw/velocity-items.json, raw/velocity.json). "
                "S8-S20: verbatim public.artifacts.raw_content of the cited pack artifacts (raw/pack-artifacts.json). No paraphrase.")}
ev["S1"] = " […] ".join(S1)
neb = json.load(open(os.path.join(B, 'nebius', 'evidence.json')))
ev["S2"] = neb["S12"]; ev["S3"] = neb["S1"]; ev["S4"] = neb["S17"]; ev["S5"] = neb["S13"]; ev["S6"] = neb["S16"]
vel = json.load(open(os.path.join(D, 'velocity.json')))
lines = ["Faraday evidence pack db235596-bfc6-4ad3-bbdc-fd784c0f9660 for Nscale, built 2026-12-06 (window 2025-12-06 to 2026-12-06): 808 distinct headlines, 796 in the current year. " + vel["method"],
         "month raw weighted operating market other"]
for r in vel["rows"]:
    lines.append(f'{r["month"]} {r["raw"]} {r["weighted"]} {r["by_theme"]["operating"]} {r["by_theme"]["market"]} {r["by_theme"]["other"]}')
ev["S7"] = " | ".join(lines)
arts = {a['id']: a for a in json.load(open(os.path.join(D, 'pack-artifacts.json')))}
amap = {"S8": "b73c3fc0-a047-4ceb-8946-2a1f47d5a27a", "S9": "9e05105e-1bc8-4fd3-9464-4066dcfe0a66",
        "S10": "c74af6b5-ca0e-40f3-bfdd-c8f4acef56e0", "S11": "0ae9996b-1370-4b56-a356-0d5524d26ce8",
        "S12": "94e7bae8-f866-473f-b794-192f9fa91cd9", "S13": "6c46f96e-d93d-4db6-94d4-583d74ed015f",
        "S14": "3b8b05f4-ba28-43cf-b20f-92cded687784", "S15": "66659b8b-4a4f-430e-b575-d1bf2fa1a83b",
        "S16": "8d091624-f5dc-43d9-b5a3-80c2e275210e", "S17": "3e11d222-c08b-4149-8edb-58b7df4b279f",
        "S18": "156d9b45-b795-44b3-ad20-7cb0003556a8", "S19": "40d9b2c3-cb8e-4566-a790-1e51af281e64",
        "S20": "2874ca95-dce9-4c7e-89ff-d085dd9cb780"}
for k, aid in amap.items():
    ev[k] = arts[aid]['raw']
json.dump(ev, open(os.path.join(B, 'nscale', 'evidence.json'), 'w'), indent=1, ensure_ascii=False)
print({k: len(v) for k, v in ev.items()})
