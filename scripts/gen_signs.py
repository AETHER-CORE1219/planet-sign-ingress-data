import csv, datetime as dt, html
NOW = "2026-11-30T09:00Z"
G = "https://genesis-astro-guide-r2owtywexa-an.a.run.app"
SIGNS = ["aries","taurus","gemini","cancer","leo","virgo","libra","scorpio","sagittarius","capricorn","aquarius","pisces"]
EN = [s.capitalize() for s in SIGNS]
JA = ["牡羊座","牡牛座","双子座","蟹座","獅子座","乙女座","天秤座","蠍座","射手座","山羊座","水瓶座","魚座"]
rows = {}
for r in csv.DictReader(open("data/planet-sign-ingress-1940-2030.csv", encoding="utf-8")):
    rows.setdefault(r["planet"].lower(), []).append(r)
for r in csv.DictReader(open("data/moon-sign-ingress-1940-2030.csv", encoding="utf-8")):
    if r["zodiac"] == "tropical": rows.setdefault("moon", []).append(r)
PL = ["moon","mercury","venus","mars"]
PEN = {"moon":"Moon","mercury":"Mercury","venus":"Venus","mars":"Mars"}
PJA = {"moon":"月","mercury":"水星","venus":"金星","mars":"火星"}
def stat(p, i):
    rs = [r for r in rows[p] if int(r["sign_index"]) == i]
    nxt = next((r for r in sorted(rs, key=lambda r: r["ingress_utc"]) if r["ingress_utc"] > NOW), None)
    return len(rs), nxt
def cell(p, i, ja):
    n, nxt = stat(p, i)
    if ja:
        when = nxt["ingress_jst"][:10] if nxt else "2030年まで該当なし"
        return f'<td><a href="{G}/ja/guides/{p}/{SIGNS[i]}">{PJA[p]}{JA[i]}</a><br><small>{n}回・次 {when}</small></td>'
    when = nxt["ingress_utc"][:10] if nxt else "none before 2031"
    return f'<td><a href="{G}/en/guides/{p}/{SIGNS[i]}">{PEN[p]} in {EN[i]}</a><br><small>{n} entries · next {when}</small></td>'
def asc(i, ja):
    return f'<td><a href="{G}/{"ja" if ja else "en"}/guides/ascendant/{SIGNS[i]}">{"アセンダント" + JA[i] if ja else EN[i] + " Ascendant"}</a></td>'
th_en = "".join(f"<th>{PEN[p]}</th>" for p in PL) + "<th>Ascendant</th>"
th_ja = "".join(f"<th>{PJA[p]}</th>" for p in PL) + "<th>アセンダント</th>"
body_en = "\n".join(f"<tr><th scope=row>{EN[i]}</th>" + "".join(cell(p, i, False) for p in PL) + asc(i, False) + "</tr>" for i in range(12))
body_ja = "\n".join(f"<tr><th scope=row>{JA[i]}</th>" + "".join(cell(p, i, True) for p in PL) + asc(i, True) + "</tr>" for i in range(12))
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Moon, Mercury, Venus and Mars in each sign: entries 1940-2030 and next dates</title>
<meta name="description" content="For each zodiac sign: how many times the Moon (tropical), Mercury, Venus and Mars entered it between 1940 and 2030, the next entry date, and a link to the meaning and full date table for that placement.">
<link rel="canonical" href="https://aether-core1219.github.io/planet-sign-ingress-data/signs.html">
<style>body{{font-family:system-ui,sans-serif;max-width:980px;margin:40px auto;padding:0 16px;line-height:1.6;color:#1b1f29}}a{{color:#0b6b7a}}.w{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:720px;font-size:14px}}th,td{{border-bottom:1px solid #e3e6ec;padding:6px 8px;text-align:left;vertical-align:top}}thead th{{background:#f3f5f8}}small{{color:#5a6273}}</style>
</head>
<body>
<h1>Planets in each sign: entries 1940–2030 and next dates</h1>
<p>Counted from this repository’s open data (<a href="data/planet-sign-ingress-1940-2030.csv">planet CSV</a>, <a href="data/moon-sign-ingress-1940-2030.csv">Moon CSV</a>, tropical zodiac, UTC). “Entries” counts every ingress into the sign, including re-entries after a retrograde. “Next” is the first entry after 30 November 2026. Each link opens the meaning of that placement with every period from 1940 to 2030.</p>
<div class="w"><table><thead><tr><th>Sign</th>{th_en}</tr></thead><tbody>
{body_en}
</tbody></table></div>
<h2 lang="ja">日本語：星座ごとの入った回数と次の日付</h2>
<p lang="ja">このリポジトリの公開データ（西洋式・1940〜2030年）から数えました。回数は逆行による入り直しも含みます。「次」は2026年11月30日以降で最初に入る日（日本時間）です。リンク先で、その配置の意味と1940〜2030年の全期間を確認できます。</p>
<div class="w" lang="ja"><table><thead><tr><th>星座</th>{th_ja}</tr></thead><tbody>
{body_ja}
</tbody></table></div>
<p>To see these placements together in your own birth chart, in both Western astrology and Jyotish, <a href="https://app.aether-core.org/en?utm_source=github-pages&utm_medium=entry&utm_campaign=signs-table">run the free GenesisCore analysis</a>. <span lang="ja">自分の出生図でまとめて読む場合は <a href="https://app.aether-core.org/ja?utm_source=github-pages&utm_medium=entry&utm_campaign=signs-table">GenesisCoreの無料分析</a> へ。</span></p>
<p><a href="./">Planet sign ingress data</a> · <a href="https://github.com/AETHER-CORE1219/planet-sign-ingress-data">GitHub</a> · Data <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</body>
</html>
'''
open("signs.html", "w", encoding="utf-8").write(page)
print("ok", sum(len(v) for v in rows.values()))
