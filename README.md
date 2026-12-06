[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/yhb1688168-beep/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/yhb1688168-beep/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# World News — Sunday, December 6, 2026

One image summing up the world's news of Sunday, December 6, 2026, for the
[make.fun bounty](https://make.fun/bounty/news-image-20261206). A newspaper
front page: the day's biggest story is the fire in the Strait of Hormuz, with
the other major stories of the day as cards below it. The image itself names
the day it sums up — in the top strip, under the masthead, and in the footer.

## The day in one picture

- **Lead:** five oil tankers catch fire and explode in the Strait of Hormuz
  while transferring crude between vessels, Iran's Revolutionary Guard navy
  says.
- **Fort Hood execution:** Nidal Hasan is executed by firing squad at Fort
  Hood, Texas — the first US military execution since 1961; 55 victims and
  family members witness it.
- **Mine attack in Pakistan:** militants storm the Reko Diq copper-gold mine
  in Balochistan; eight hostages are killed — an Australian, two South
  Africans and five Pakistanis — and all seven attackers are also killed.
  India denies any link.
- **F-16 crash probe:** the US military is investigating the Dec 4 F-16 crash
  near the Strait of Hormuz as a possible friendly-fire incident; the pilot
  was rescued by a US drone boat.
- **Israel calls a UN meeting:** Israel asks the UN Security Council for an
  emergency meeting on Syria.
- **Zaporizhzhia back on the grid:** the nuclear power plant is reconnected
  to the grid after repairs, the IAEA confirms.
- **Bitcoin below $42,000:** the first time in three years.
- **Chips and tariffs:** TSMC breaks ground on its fifth Arizona chip fab,
  with Trump attending; Trump warns firms not building in the US could face
  300% tariffs.
- **Australia burns:** severe bushfire risk as a heatwave pushes temperatures
  past 40°C.
- **Also today:** a small plane drops mashed potatoes and pro-freedom
  leaflets over Havana, which Cuba's president denounces; China tests a
  satellite weapon against a missile in an unprecedented space test; Nvidia
  delays its quarterly filing and the Senate grills its chief.

## How it is built

`render.py` draws `entry.png` from scratch with Pillow (no network, no
reused image). `main.py` copies `entry.png` to `/output/entry.png`
(`MAKEFUN_OUTPUT_DIR` stands in for `/output` outside the grader). Run
`python3 render.py` to redraw the image, then
`MAKEFUN_OUTPUT_DIR=out python3 main.py` to produce the entry.
