-- BL4-10 TSMC weighted signal velocity, computed 2026-12-03 from evidence pack 7652958e-4854-4664-999e-2aaab9a6d563
with it as (
  select (i->>'date')::date d, i->>'title' title, i->>'url' url, i->>'source_type' st,
         lower(coalesce(substring(i->>'url' from '^https?://([^/]+)'),'')) host
  from public.bl4_evidence_packs p, jsonb_array_elements(p.pack->'items') i
  where p.id='7652958e-4854-4664-999e-2aaab9a6d563'
), c as (
  select *, lower(case when host like 'news.google.com%' then coalesce(substring(title from ' - ([^-]+)$'),'') else host end) pub
  from it where d >= '2026-01-01' and d < '2026-12-01'
), t as (
  select *,
   case
    when host like '%tsmc.com' or host like '%sec.gov' or st in ('financial','sec_filing')
         or host ~ '(globenewswire|businesswire|prnewswire)' or pub ~ '(^tsmc$|taiwan semiconductor manufacturing|business wire|globenewswire|pr newswire)' then 1.0
    when st='social' or host ~ '(x\.com|twitter|reddit|linkedin|facebook|youtube|stocktitan|marketbeat|seekingalpha|zacks|fool\.com|finance\.yahoo|investing\.com|tipranks|simplywall|benzinga|msn\.com|nasdaq\.com|tradingview|gurufocus|americanbankingnews|defenseworld|etfdailynews|marketscreener|insidermonkey|stockstory|ainvest|theglobeandmail|marketwatch|investorplace|kalkine|stocktwits|finviz|moomoo|webull)'
         or pub ~ '(marketbeat|seeking alpha|zacks|motley fool|yahoo|investing\.com|tipranks|simply wall|benzinga|msn|nasdaq|tradingview|gurufocus|american banking|defense world|etf daily|marketscreener|insider monkey|stockstory|ainvest|marketwatch|investorplace|kalkine|stocktwits|finviz|moomoo|ad hoc news|baystreet|stock titan|investing|sharecast)' then 0.25
    else 0.6 end w,
   case
    when title ~* '(share|stock|price target|rating|analyst|upgrade|downgrade|dividend|holding|stake|position in|investor|outperform|underperform|valuation|short interest|nyse:\s*tsm|\(tsm\)|buy |sell |hedge fund|52-week|market cap|options|bonds? offering|notes offering|priced? .*notes|trillion-dollar|market value)' then 'market'
    when title ~* '(data cent|datacent|campus|fab|foundry|wafer|cowos|packaging|2nm|3nm|a16|a14|n2|chip|semiconductor|capacity|\mmw\M|megawatt|acqui|deal|contract|partner|launch|open|build|invest|expan|results|revenue|earnings|quarter|guidance|\mai\M|power|facilit|construct|lease|arizona|japan|kumamoto|dresden|germany|capex|tariff|nvidia|apple|amd|broadcom|hyperscal|joint venture|jv|sales|profit)' then 'operating'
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
