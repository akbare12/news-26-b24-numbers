# The World in One Page — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b24-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b24-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026** —
50 stories across 16+ regions, drawn from Reuters, AP, BBC, CNN, NPR,
UKMTO, ONS and KCNA reporting of that day.

## Layout (V22)

- Masthead + a two-line **DATE CHECK**: everything below happened or was
  first reported on 26 Nov 2026; COP31, Shenzhou-24, the Cairo tanker,
  the Cartagena hostages, the Australia–Solomon pact, UK energy +26% and
  the Huawei verdict are named as deliberately left out (22–25 Nov).
- A full-width **world map strip** directly under the DATE CHECK, with
  12 story locations pinned (gold stars = hero stories, red dots = the
  rest) and a legend naming every pin.
- Three horizontal heroes: Macy's 100th Thanksgiving Parade postponed
  for weather for the first time [C]; the IRGC claim of two tankers hit
  by mines in Hormuz [CL]; global markets rebounding on the Trump tariff
  salvo [C]. Each hero carries a labelled `WHY IT MATTERS:` line.
- A 2 × 5 card grid (Kyiv, Gaza, Bogor, Jerusalem, Pyongyang,
  Washington, London, Moscow, Bangkok, Cologne).
- An **ALSO** band with 37 further stories and additive sub-facts, a
  timeline strip, and a sources footer.

Every story carries a literal tag: `[C]` confirmed, `[R]` reported,
`[CL]` claim. Ras Tanura is dated 25 Nov where it appears.

## How it is built

`gen.py` (Pillow, build time only) renders `entry.png` at 1024×1024.
Every string is measured against its real column width with PIL font
metrics and hard-asserted to fit — nothing is silently truncated, and
the WHY IT MATTERS line of each hero is asserted to sit at least 6 px
above its stat bar. Art scenes are drawn on layers clamped to their own
boxes, so no art ever covers a headline or a stat.
`main.py` is standard-library only: it copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`.

```sh
python3 gen.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verification

- `entry.png`: 1024×1024 px, 197494 bytes (limit 1 MiB)
- sha256: `fb027efc8ff31065890d77f14b2b1cc4a1fe2138d09966835ec2c63606bc03dc`
- Stories: 50 (3 heroes + 10 cards + 37 ALSO), 16+ regions
- Stdlib-venv simulation: exit 0, output sha matches `entry.png`

## License

MIT — see `LICENSE`.
