# Classify BL4 pack items for weighted velocity (tier from publisher/domain, theme from headline).
import json, re, sys
from urllib.parse import urlparse
p = json.load(open(sys.argv[1]))
ISSUER = {'nscale', 'nscale.com'}
PARTNER = {'nvidianews.nvidia.com', 'investor.nvidia.com', 'blogs.nvidia.com', 'nokia', 'figure', 'vattenfall',
           'pr newswire', 'business wire', 'globenewswire', 'cision news', 'latham & watkins llp', 'rothschildandco.com'}
AGG = set(x.lower() for x in '''newmarketpitch.com|Yahoo Finance|news.google.com|TradingView|BigGo Finance|finance.biggo.com|Seeking Alpha|en.wikipedia.org|Startup Fortune|FourWeekMBA|marketscreener.com|www.marketscreener.com|Investing.com|GuruFocus|Moomoo|Finimize|MLQ.ai|www.tokenpost.com|tokenpost.com|TOKENPOST|NeoTeo|Briefs Finance|aifunding.me|Bitget|富途牛牛|Coinpaper|UA.NEWS|Crypto Briefing|Breakingthenews.net|jawlah.co|Mezha.net|agentjesse.ai|startup.bid|konsulteer.com|Konsulteer|TradingKey|NAI500|Superpower Daily|AOL.com|CASRAI|Certified Strategic|explainx.ai|PPC Land|Smartkarma|Demokratis.co.id|Benzinga|benzinga.com|kalkine.ca|TradingPedia|KuCoin|entARABI|remio|safeguard.sh|scanx.trade|appeconomyinsights.com|Deep Quarry|AlphaSense|Stocktwits|api.follow.it|crescendo.ai|aifundingtracker.com|intellizence.com|enkiai.com|altss.com|CryptoRank|Dealroom|incrypted|search.faraday|shattered.io|tech-insider.org|https://tech-insider.org/|csgtalent.com|SaasRise|linkedin.com|Yahoo|Yahoo Finance Singapore|finance.yahoo.com|Proactive financial news|Zamin.uz|Межа. Новини України.|AKM.RU|vrlatech.com|BBN Times|Wowtale|dataxconnect.com|tradingview.com|U.S. News - Money|NewsBytes|Bitget|trendingtopics.eu|CXO Digitalpulse|Briefs Finance|WinBuzzer|semiconductorsinsight.com|London Daily News|Global Banking & Finance Review|Eurasia Review'''.split('|'))
MARKET = re.compile(r"\b(IPO|listing|list|valuation|valued|shares?|stock|investors?|raises?|raised|funding|financing|round|Series [A-D]|SAFE|convertible|offering|price target|rating|loan|debt|credit|backstop|cosign|NYSE|NSCL|\$\d+(\.\d+)?\s?(bn|billion|b)\b.*(raise|valuation))", re.I)
OPER = re.compile(r"\b(contract|deal|agreement|GPU|GPUs|data cent(er|re)|campus|MW|GW|megawatt|gigawatt|capacity|deploy|deployment|launch|acquir|acquisition|partner|partnership|online|live|build|built|site|power|grid|revenue|loss|losses|results|customer|Microsoft|Anthropic|Vera Rubin|Blackwell|consortium|gigafactory|cloud|expansion|expands|hires|appoint)", re.I)
out = []
for i in p['items']:
    url = i['url']; host = (urlparse(url).hostname or '').replace('www.', '')
    pub = (i.get('publisher') or host).strip()
    key = pub.lower()
    if key in ISSUER or host == 'nscale.com': tier = 'issuer'
    elif key in PARTNER or host in PARTNER: tier = 'partner'
    elif key in AGG or host in AGG: tier = 'aggregator'
    else: tier = 'trade'
    t = i.get('title') or ''
    m = bool(MARKET.search(t)); o = bool(OPER.search(t))
    # funding, IPO, valuation, share price -> market; contracts, capacity, results -> operating
    if m and not re.search(r"\b(revenue|loss|losses|results)\b", t, re.I): theme = 'market'
    elif o: theme = 'operating'
    elif m: theme = 'market'
    else: theme = 'other'
    # google-news redirects share one host; key the issuer/partner domain cap on the publisher instead
    vurl = url if 'news.google.com' not in url else 'https://' + re.sub(r'[^a-z0-9]+', '-', key).strip('-') + '.publisher/'
    out.append({'date': i['date'], 'url': vurl, 'tier': tier, 'theme': theme, 'title': t, 'publisher': pub})
json.dump(out, open(sys.argv[2], 'w'), indent=0, ensure_ascii=False)
import collections
print(collections.Counter(o['tier'] for o in out), collections.Counter(o['theme'] for o in out))
