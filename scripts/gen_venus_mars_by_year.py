import csv, html
G="https://genesis-astro-guide-r2owtywexa-an.a.run.app"
SG=["aries","taurus","gemini","cancer","leo","virgo","libra","scorpio","sagittarius","capricorn","aquarius","pisces"]
EN=[s.capitalize() for s in SG]
JA=["牡羊座","牡牛座","双子座","蟹座","獅子座","乙女座","天秤座","蠍座","射手座","山羊座","水瓶座","魚座"]
MON=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
rows={}
for r in csv.DictReader(open("data/planet-sign-ingress-1940-2030.csv",encoding="utf-8")):
    rows.setdefault(r["planet"],[]).append(r)
def periods(pl,year):
    rs=sorted([r for r in rows[pl] if r["ingress_utc"][:4]==str(year)],key=lambda r:r["ingress_utc"])
    out=[]
    if not rs: return None
    cur=rs[0]["previous_sign_en"]; start="01-01"
    for r in rs:
        out.append((cur,start,r["ingress_utc"][5:10])); cur=r["sign_en"]; start=r["ingress_utc"][5:10]
    out.append((cur,start,"12-31"))
    return out
def fmt(md):
    return f"{MON[int(md[:2])-1]} {int(md[3:])}"
def cellh(pl,y):
    ps=periods(pl,y)
    if ps is None: return "<td>—</td>"
    items=[]
    for s,a,b in ps:
        i=EN.index(s)
        link=f'<a href="{G}/en/guides/{pl.lower()}/{SG[i]}">{s}</a>'
        items.append(f"{link} <small>{fmt(a)}–{fmt(b)}</small>")
    return "<td>"+"<br>".join(items)+"</td>"
def table(pl):
    return "\n".join(f"<tr id=\"{pl.lower()}-{y}\"><th scope=row>{y}</th>{cellh(pl,y)}</tr>" for y in range(1940,2031))
page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Venus sign and Mars sign by birth year 1940–2030: date ranges table</title>
<meta name="description" content="What zodiac sign was Venus (or Mars) in on your birth date? Year-by-year date ranges for 1940 to 2030, tropical zodiac, UTC, computed from open ephemeris data, with links to each placement.">
<link rel="canonical" href="https://aether-core1219.github.io/planet-sign-ingress-data/venus-mars-by-birth-year.html">
<style>body{{font-family:system-ui,sans-serif;max-width:980px;margin:40px auto;padding:0 16px;line-height:1.6;color:#1b1f29}}a{{color:#0b6b7a}}.w{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:520px;font-size:14px}}th,td{{border-bottom:1px solid #e3e6ec;padding:6px 8px;text-align:left;vertical-align:top}}small{{color:#5a6273}}</style>
</head>
<body>
<h1>Venus sign and Mars sign by birth year, 1940–2030</h1>
<p>Find your birth year, then the date range that contains your birth date. Dates are UTC in the tropical zodiac; if you were born within a day of a change, check the exact time in <a href="data/planet-sign-ingress-1940-2030.csv">the CSV</a> (UTC and JST). Each sign links to the meaning of that placement. Jump to: <a href="#venus">Venus</a> · <a href="#mars">Mars</a>.</p>
<h2 id="venus">Venus sign by birth date</h2>
<div class="w"><table><thead><tr><th>Year</th><th>Venus in (UTC date range)</th></tr></thead><tbody>
{table("Venus")}
</tbody></table></div>
<h2 id="mars">Mars sign by birth date</h2>
<div class="w"><table><thead><tr><th>Year</th><th>Mars in (UTC date range)</th></tr></thead><tbody>
{table("Mars")}
</tbody></table></div>
<h2 lang="ja">日本語：生まれ年から金星・火星の星座を調べる</h2>
<p lang="ja">上の表は生まれ年ごとの金星・火星の星座と期間です（西洋式、UTC、1940〜2030年）。誕生日が切り替わりの前後1日以内の場合は、<a href="data/planet-sign-ingress-1940-2030.csv">CSV</a>で日本時間の時刻を確認してください。日本語の解説は <a href="{G}/ja/guides/venus">金星星座の調べ方と早見表</a>・<a href="{G}/ja/guides/mars">火星星座の調べ方と早見表</a> にあります。</p>
<p>To see these placements together in your own birth chart, in both Western astrology and Jyotish, <a href="https://app.aether-core.org/en?utm_source=github-pages&utm_medium=entry&utm_campaign=venus-mars-by-year">run the free GenesisCore analysis</a>. <span lang="ja">自分の出生図でまとめて読む場合は <a href="https://app.aether-core.org/ja?utm_source=github-pages&utm_medium=entry&utm_campaign=venus-mars-by-year">GenesisCoreの無料分析</a> へ。</span></p>
<p><a href="./">Planet sign ingress data</a> · <a href="signs.html">All signs</a> · <a href="https://github.com/AETHER-CORE1219/planet-sign-ingress-data">GitHub</a> · Data <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</body>
</html>
'''
open("venus-mars-by-birth-year.html","w",encoding="utf-8").write(page)
print(len(page))
