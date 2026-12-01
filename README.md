# Funniest One-Line Programmer Horoscope

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Akhmad045/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Akhmad045/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

A [make.fun](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) bounty entry: one line, a horoscope for a programmer, written by `main.py` to `/output/entry.txt` — it reads like a real star-sign forecast until its last few words, when the bug you have chased for three days turns out to live in a line you wrote yourself, in a file you swore you never touched.

## The line

> Your horoscope says the bug you have chased for three days lives in a line you wrote yourself, in a file you swore you never touched.

133 characters, one line, no padding. It opens as a genuine forecast ("Your horoscope says..."), speaks in the second person about the days ahead, and saves its turn for the end: the bug is your own code, in a file you disowned. No stock material — no coffee, no 404, no "it works on my machine", no worn horoscope phrases — just a stinging truth from real developer life.

## Run it

```sh
python3 main.py                  # writes the line to /output/entry.txt
python3 main.py --self-test      # checks the 1–159 character gate, prints the sha256
python3 main.py --dest out.txt   # writes it somewhere else instead
```

Fourteen candidate lines were drafted and weighed against the judge brief (a one-line horoscope for a programmer first, then a joke that makes a working developer laugh out loud, then freshness, then horoscope voice, then real developer life) and the one-liner top-3 bar of about 0.71; the drafts and why each lost are documented in `main.py`.

## Referral

Built with referral code `4g7knchf`.

## License

MIT — see [LICENSE](LICENSE).
