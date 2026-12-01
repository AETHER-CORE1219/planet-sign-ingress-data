# Planet sign ingress data (Moon, Venus, Mars, Mercury) 1940–2030

Free open data: every time the **Moon** (tropical and sidereal/Lahiri), **Venus, Mars and Mercury** entered a new zodiac sign between 1940 and 2030, in UTC and JST, as CSV and JSON.

To read a full birth chart in both Western astrology and Jyotish, [start a paid analysis on the GenesisCore app](https://app.aether-core.org/en/paid/start?source=guide&utm_source=github&utm_medium=readme&utm_campaign=ingress-data-paid).

| file | rows |
|---|---|
| `data/planet-sign-ingress-1940-2030.csv` / `.json` | 3,130 (Mercury 1,350 · Venus 1,153 · Mars 627) |
| `data/moon-sign-ingress-1940-2030.csv` / `.json` | 29,197 (tropical 14,599 · sidereal Lahiri 14,598) |

Generators: `scripts/ingress.mjs` (planets) and `scripts/moon-ingress.mjs` (Moon), using Astronomy Engine 2.1.19.
Pages demo: https://aether-core1219.github.io/planet-sign-ingress-data/

Browse the tables and free calculators (no signup):
- Moon sign: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/moon
- Venus sign: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/venus
- Mars sign: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/mars
- Mercury sign: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/mercury
- Every planet in every sign (entries 1940–2030, next dates, links to each placement): https://aether-core1219.github.io/planet-sign-ingress-data/signs.html
- Venus sign and Mars sign by birth year, 1940–2030 (date ranges): https://aether-core1219.github.io/planet-sign-ingress-data/venus-mars-by-birth-year.html
- Ascendant (rising sign): https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/tools/ascendant
  — calculation notes: https://aether-core1219.github.io/planet-sign-ingress-data/ascendant.html
- Sade Sati (Moon sign table): https://aether-core1219.github.io/planet-sign-ingress-data/sade-sati-2000-2060.html
  — calculator: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/sade-sati
- Saturn returns: https://aether-core1219.github.io/planet-sign-ingress-data/saturn-returns.html
  — calculator: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/saturn-return
- Jupiter transits 2020–2035: https://aether-core1219.github.io/planet-sign-ingress-data/jupiter-transits-2020-2035.html
  — guide: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/jupiter-transit
- Solar eclipses 2027–2028 (50 cities): https://aether-core1219.github.io/planet-sign-ingress-data/solar-eclipses-2027-2028.html
  — guide: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/solar-eclipse-2027
- New and full moons 2026–2027 (table): https://aether-core1219.github.io/planet-sign-ingress-data/lunations-2026-2027.html
- Retrograde dates 2025–2027 (table): https://aether-core1219.github.io/planet-sign-ingress-data/retrograde-2025-2027.html
- Dataset page: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/data

## Columns
| column | meaning |
|---|---|
| planet (planet file) | Mercury / Venus / Mars |
| zodiac (Moon file) | tropical / sidereal_lahiri |
| ingress_utc | time the body entered the sign, UTC, to the minute (seconds truncated) |
| ingress_jst | same time in Japan Standard Time (UTC+9) |
| sign_index | 0 = Aries … 11 = Pisces |
| sign_en / sign_ja | sign name in English / Japanese |
| previous_sign_en | sign the body left |

## Method
Geocentric apparent ecliptic longitude (true equinox and ecliptic of date) from [Astronomy Engine](https://github.com/cosinekitty/astronomy) 2.1.19, scanned every 6 hours (Moon: every 2 hours); each sign change is refined by bisection to within 30 seconds. Retrograde re-entries are separate rows. Sidereal = tropical minus the Lahiri ayanamsa (quadratic fit to Swiss Ephemeris SIDM_LAHIRI plus the main nutation terms).
Check: Mercury's 2026 stations computed the same way (Feb 26, Mar 20, Jun 29, Jul 23, Oct 24, Nov 13 UTC) match published dates.

## Citation and license
See [CITATION.cff](CITATION.cff). Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — please credit "GenesisCore Astrology Guide" with a link to https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/data. Code: MIT.

---

## 日本語
月（西洋式・インド式ラヒリ）と金星・火星・水星が1940〜2030年に星座を移った日時を、UTCと日本時間でまとめた無料データです（CSV・JSON、CC BY 4.0）。

出生図全体を西洋占星術とインド占星術の両方で読む場合は、[GenesisCoreの有料版入力](https://app.aether-core.org/ja/paid/start?source=guide&utm_source=github&utm_medium=readme&utm_campaign=ingress-data-paid)へ進めます。

早見表と無料ツール（登録不要）：
- 月星座：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/moon
- 金星星座：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/venus
- 火星星座：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/mars
- 水星星座：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/mercury
- アセンダント：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/tools/ascendant
  — 計算の説明：https://aether-core1219.github.io/planet-sign-ingress-data/ascendant.html
- サデサティ：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/sade-sati
  — 表：https://aether-core1219.github.io/planet-sign-ingress-data/sade-sati-2000-2060.html
- サターンリターン：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/saturn-return
  — 表：https://aether-core1219.github.io/planet-sign-ingress-data/saturn-returns.html
- 木星の星座移動：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/jupiter-transit
  — 表：https://aether-core1219.github.io/planet-sign-ingress-data/jupiter-transits-2020-2035.html
- 2027–2028年の日食（50都市）：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/solar-eclipse-2027
  — 表：https://aether-core1219.github.io/planet-sign-ingress-data/solar-eclipses-2027-2028.html
- 新月・満月の表：https://aether-core1219.github.io/planet-sign-ingress-data/lunations-2026-2027.html
- 逆行の表：https://aether-core1219.github.io/planet-sign-ingress-data/retrograde-2025-2027.html
- データの説明：https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/data

## Retrograde periods 2025–2027
`data/retrograde-periods-2025-2027.csv` — Mercury, Venus, Mars, Jupiter and Saturn retrograde and direct station times (UTC, minutes truncated) with sign and degree. Astronomy Engine 2.1.19, geocentric apparent longitude of date; station = sign change of daily motion, bisected to 30 s. Table page: https://aether-core1219.github.io/planet-sign-ingress-data/retrograde-2025-2027.html
Human-readable calendar: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/retrograde

## New moons, full moons and eclipses 2026–2027
`data/new-full-moons-2026-2027.csv` — every new and full moon in 2026 and 2027 (UTC and JST, minutes truncated) with the Moon's tropical sign and degree, flagged where a solar or lunar eclipse occurs. Astronomy Engine 2.1.19 (SearchMoonQuarter, SearchGlobalSolarEclipse, SearchLunarEclipse). Table page: https://aether-core1219.github.io/planet-sign-ingress-data/lunations-2026-2027.html
Human-readable calendar: https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/full-moon-new-moon （日本語: <https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/guides/full-moon-new-moon>）

## Saturn sign ingresses 1935–2080 (sidereal and tropical)

`data/saturn-ingresses-1935-2080.csv`: every time Saturn changes zodiac sign from 1935 to 2080, in both the sidereal zodiac (Lahiri ayanamsa) and the tropical zodiac, including retrograde re-entries. Columns: `utc` (to the minute), `zodiac` (`sidereal_lahiri` or `tropical`), `from_sign`, `to_sign`, `direction`. Source: NASA JPL Horizons (target 699), geocentric apparent ecliptic-of-date longitude, daily, 4-point Lagrange interpolation. Checked against Swiss Ephemeris tables: tropical Aries 2025-05-25 03:36, sidereal Aries 2027-06-02 23:58 UTC (both within 1 minute).

Table pages: [Sade Sati 2000–2060](https://aether-core1219.github.io/planet-sign-ingress-data/sade-sati-2000-2060.html) · [Saturn ingresses and returns](https://aether-core1219.github.io/planet-sign-ingress-data/saturn-returns.html)

Built on this data: [Sade Sati dates by Moon sign and calculator](https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/sade-sati?utm_source=github&utm_medium=dataset&utm_campaign=saturn-data) · [Saturn return calculator](https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/saturn-return?utm_source=github&utm_medium=dataset&utm_campaign=saturn-data)

## Use it from an AI assistant (MCP)
Free remote MCP server, no key: `https://genesis-astro-guide-r2owtywexa-an.a.run.app/mcp` — tools for Western + Vedic signs, nakshatra, Ascendant/Lagna, retrograde dates and these ingress tables. Setup: https://github.com/AETHER-CORE1219/genesis-astro-mcp

```bash
claude mcp add --transport http genesis-astro https://genesis-astro-guide-r2owtywexa-an.a.run.app/mcp
```

## Free calculators in other languages
[Español](https://genesis-astro-guide-r2owtywexa-an.a.run.app/es) · [Português](https://genesis-astro-guide-r2owtywexa-an.a.run.app/pt) · [हिन्दी](https://genesis-astro-guide-r2owtywexa-an.a.run.app/hi) · [Türkçe](https://genesis-astro-guide-r2owtywexa-an.a.run.app/tr) · [English](https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/tools/sign-checker) · [日本語](https://genesis-astro-guide-r2owtywexa-an.a.run.app/ja/tools/sign-checker)

## Jupiter sign ingresses 1935–2080 (sidereal and tropical)

`data/jupiter-ingresses-1935-2080.csv`: every time Jupiter changes zodiac sign from 1935 to 2080, in both the sidereal zodiac (Lahiri ayanamsa, "Guru Gochar") and the tropical zodiac, including retrograde re-entries. Columns: `utc` (to the minute), `zodiac` (`sidereal_lahiri` or `tropical`), `from_sign`, `to_sign`, `direction`. Source: NASA JPL Horizons (target 599), geocentric apparent ecliptic-of-date longitude, daily, 4-point Lagrange interpolation. Tropical ingresses into Cancer (2025-06-09 21:02 UTC), Leo (2026-06-30 05:52 UTC) and Virgo (2027-07-26 04:49 UTC) match published JPL-based almanacs to the minute.

Table page: [Jupiter sign changes 2020–2035](https://aether-core1219.github.io/planet-sign-ingress-data/jupiter-transits-2020-2035.html)

Built on this data: [Jupiter transit dates 2020-2035, retrogrades and house by Moon/rising sign](https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/jupiter-transit?utm_source=github&utm_medium=dataset&utm_campaign=jupiter-data)

## Solar eclipses 2027–2028: local circumstances for 50 cities

`data/solar-eclipses-2027-2028-cities.csv`: for the annular eclipse of 2027-02-06, the total eclipse of 2027-08-02, the annular eclipse of 2028-01-26 and the total eclipse of 2028-07-22, every one of 50 cities where the eclipse is visible: local type (total / annular / partial), share of the Sun's disc covered, contact times (UTC, to the second), Sun altitude at maximum and duration of totality or annularity. Computed with Astronomy Engine 2.1.19 (`SearchLocalSolarEclipse`, sea-level observer). Luxor totality on 2027-08-02 comes out at 6 min 25 s.

Table page: [Solar eclipses 2027–2028, 50 cities](https://aether-core1219.github.io/planet-sign-ingress-data/solar-eclipses-2027-2028.html)

Built on this data: [Total solar eclipse of August 2, 2027: where and when, 50 cities](https://genesis-astro-guide-r2owtywexa-an.a.run.app/en/guides/solar-eclipse-2027?utm_source=github&utm_medium=dataset&utm_campaign=eclipse-data)
