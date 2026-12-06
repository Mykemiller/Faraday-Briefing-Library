-- Weighted signal velocity for NextEra Energy, pack 5d56f926-5696-488c-98d2-03d8d4460f7a (BL4-06, 2026-12-05)
with it as (
  select (i->>'date')::date d, i->>'title' title, i->>'url' url, i->>'source_type' st, coalesce(i->>'publisher','') pubf,
         lower(coalesce(substring(i->>'url' from '^https?://([^/]+)'),'')) host
  from public.bl4_evidence_packs p, jsonb_array_elements(p.pack->'items') i
  where p.id='5d56f926-5696-488c-98d2-03d8d4460f7a'
), c as (
  select *, lower(case when host like 'news.google.com%' then coalesce(substring(title from ' - ([^-]+)$'),pubf) else host||' '||pubf end) pub
  from it where d >= '2026-01-01' and d < '2026-12-01'
), t as (
  select *,
   case
    when host ~ '(nexteraenergy\.com|nexteraenergyresources\.com|fpl\.com|newsroom\.fpl|sec\.gov|floridapsc\.com|ferc\.gov|scc\.virginia\.gov|energy\.gov)' or st in ('financial','sec_filing','regulatory','state_puc_filing','permit_utility')
         or host ~ '(globenewswire|businesswire|prnewswire)' or pub ~ '(nextera energy|florida power|business wire|globenewswire|pr newswire)' then 1.0
    when st='social' or host ~ '(x\.com|twitter|reddit|linkedin|facebook|youtube|stocktitan|marketbeat|seekingalpha|zacks|fool\.com|finance\.yahoo|investing\.com|tipranks|simplywall|benzinga|msn\.com|nasdaq\.com|tradingview|gurufocus|americanbankingnews|defenseworld|etfdailynews|marketscreener|insidermonkey|stockstory|ainvest|theglobeandmail|marketwatch|investorplace|kalkine|stocktwits|finviz|moomoo|webull)'
         or pub ~ '(marketbeat|seeking alpha|zacks|motley fool|yahoo|investing\.com|tipranks|simply wall|benzinga|msn|nasdaq|tradingview|gurufocus|american banking|defense world|etf daily|marketscreener|insider monkey|stockstory|ainvest|marketwatch|investorplace|kalkine|stocktwits|finviz|moomoo|ad hoc news|baystreet|stock titan|sharecast)' then 0.25
    else 0.6 end w,
   case
    when title ~* '(share|stock|price target|rating|analyst|upgrade|downgrade|dividend|holding|stake|position in|investor|outperform|underperform|valuation|short interest|nyse:\s*nee|\(nee\)|\mnee\M stock|buy |sell |hedge fund|52-week|market cap|options|notes offering|priced? .*notes)' then 'market'
    when title ~* '(data cent|datacent|campus|capacity|\mmw\M|\mgw\M|megawatt|gigawatt|acqui|merger|combin|dominion|deal|contract|agreement|launch|build|invest|expan|results|revenue|earnings|quarter|guidance|\mai\M|power|grid|transmission|substation|load|tariff|rate|bill|scc|commission|wind|hub|backlog|ppa|solar|nuclear|smr|gas|plant|generat|storage|battery|utility|customer|outage|storm)' then 'operating'
    else 'other' end theme
  from c
), dd as (
  select to_char(d,'YYYY-MM') m, lower(btrim(title)) k, max(w) w, min(theme) theme from t group by 1,2
)
select m, count(*) raw, sum(case when w=1.0 then 1 else 0 end) t1, sum(case when w=0.6 then 1 else 0 end) t6, sum(case when w=0.25 then 1 else 0 end) t25,
 round(sum(w),2) weighted,
 round(sum(case when theme='operating' then w else 0 end),2) operating,
 round(sum(case when theme='market' then w else 0 end),2) market,
 round(sum(case when theme='other' then w else 0 end),2) other
from dd group by m order by m;
