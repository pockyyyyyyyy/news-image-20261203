# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/pockyyyyyyyy/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/pockyyyyyyyy/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A flat vector infographic that sums up Thursday 3 December 2026's world news in a single 1024×1024 image: 38 dated, sourced stories across 9 regions and 15 fields — 12 drawn scenes, a numbered world map, a UTC timeline and a date check. Every story was first reported on Thursday 3 December 2026; anything from an earlier day is listed in the DATE CHECK box as deliberately left out. The program validates the bundled image and copies it byte-for-byte to the output directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## The image

The page is headed "Thursday 3 December 2026" with a count strip, six big numbers, a region distribution bar and a UTC timeline, then 12 illustrated cards and a 26-item "ALSO ON THURSDAY 3 DECEMBER" list. Every card carries a verification badge (OFFICIAL / CONFIRMED / REPORTED / CLAIM) and a named source. All scenes are geometric illustrations drawn in code by `draw_page.py` (Python PIL, DejaVu fonts) — no photos and no image-generation model.

1. **Russian drone hits Kyiv mall, 4 killed (Kyiv, Ukraine).** A drone hit the Oasis shopping centre in Obolon; 6 killed, 53 hurt across Kyiv on 3 Dec. Source: BBC / Kyiv Independent. Badge: CONFIRMED.
2. **Huang: chips smuggled to China (Washington, USA).** Nvidia's chief told the Senate its AI chips reached China by smuggling; shares fell 3.6%. Source: BBC / Reuters / CNBC. Badge: CONFIRMED.
3. **Bitcoin plunges to two-year low (Global).** Bitcoin fell 13% to $51,359 after a US warning that AI can crack today's encryption. Source: Reuters / CNBC. Badge: CONFIRMED.
4. **500 troops for Gaza in 60 days (Gaza).** The US-led stabilisation force will send 500 troops to Rafah; Morocco, Kosovo and Albania to join. Source: Reuters. Badge: CONFIRMED.
5. **Floods kill boy in Gaza (Gaza).** Rain flooded 20,000+ displacement tents; 1.36m people live in tents. Source: BBC / CARE. Badge: CONFIRMED.
6. **Nepal toll rises to 5,366 dead (Nepal).** 3,915 people missing since August's glacial flood were declared dead. Source: Reuters / BBC. Badge: CONFIRMED.
7. **India redraws electoral map (New Delhi, India).** Parliament cleared bills to expand legislatures and redraw the electoral map. Source: Reuters / BBC. Badge: CONFIRMED.
8. **Indonesia finds $200bn reserves (Indonesia).** A rare earth find worth $200bn+ could shake China's grip on supply. Source: Reuters. Badge: REPORTED.
9. **Denmark joins French shield (Paris, France).** Denmark signed up to France's nuclear umbrella; about 12 allies are now in. Source: Reuters. Badge: CONFIRMED.
10. **Carney drops climate goal (Ottawa, Canada).** Canada will miss its 2030 climate goal, the PM admits, as a major-projects bill advances. Source: BBC. Badge: CONFIRMED.
11. **Brazil plans solo Canada deal (Montevideo, Uruguay).** Brazil readies a bilateral Canada deal as Mercosur splits in its worst crisis in 35 years. Source: Reuters. Badge: CONFIRMED.
12. **Abiy backed for president (Addis Ababa, Ethiopia).** The ruling party backed the PM's move to the presidency. Source: BBC. Badge: REPORTED.

The ALSO list adds 26 more Thursday stories, including US jobless claims at a 57-year low (181,000), Salesforce −9.3% and Snowflake +5% on earnings, Fonterra's profit nearly doubling, 75,321 US layoffs in November, eurozone inflation easing to 3.7%, Russia's petrol output down 24%, Germany summoning Russia's envoy, the fake Burnham–Macron call dismissed as disinformation, the Hormuz tanker mine strike, the $480m Accenture–Jio AI company, China's human-robot rules, the COP31 collapse, a record El Niño, 122 bodies found in South Africa, 40+ elephants dead in Botswana, and Tottenham 1–1 Fulham.

DATE CHECK (left out as other days' news): Epstein Files vote (2 Dec), UAE quits Sudan Quad (2 Dec), Treasury cuts off UBL (2 Dec), Senegal migrant boat (2 Dec), Bad Bunny tops Spotify Wrapped (2 Dec), Premier League games (2 Dec), NBA results (2 Dec), MLS playoffs (2 Dec), Russia's 2 Dec attacks on Ukraine, Pakistan troops to Saudi Arabia (29 Nov), Ecuador/Peru El Niño floods (28 Nov), measles elimination loss (17 Nov), Duterte ICC plea (30 Nov), Canada cyberattack (1 Dec), Kuwait attack review (2 Dec), Anthropic post-quantum finding (30 Nov), Israel ISF pilot approval (30 Nov), Spain election (29–30 Nov), Falklands tribunal (~30 Nov), Australia GDP (2 Dec).

## Verification

The program runs twice with byte-identical output:

```sh
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 node main.ts
MAKEFUN_OUTPUT_DIR=out2 node main.ts
sha256sum entry.png out1/entry.png out2/entry.png
```

All three hashes are identical:

```
0c12355acab66541cdb812cbca703faf8716b77a80627da51af1f101fef5b2b3  entry.png
```

The image is exactly 1024×1024 pixels and 263,118 bytes, under the 1 MiB limit. `draw_page.py` also runs twice with byte-identical output, and no title or body text is truncated (all 12 card titles fit their two-line budgets at 26–28px bold, body text at 15px, ALSO list at 13px).

---

<sub>Entered on [make.fun](https://make.fun/?ref=06rpxgfj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
