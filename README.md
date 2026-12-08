# BTC Tomorrow: Sharpest Price Call Wins

[![BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Hasanrdp/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Hasanrdp/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small deterministic program for the [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) bounty on make.fun. It writes tomorrow's BTC call — one committed direction with a price path, a single named catalyst, and an exact invalidation level — to `/output/entry.txt`.

## The call

Tomorrow BTC breaks $50,000 and runs toward $52,000 as the Fed delivers its fully priced 25bp hike on December 9 at 2 p.m. ET with a dovish dot plot, forcing shorts to cover the bounce off the $40,900 washout. The call is dead on a daily close below $45,000.

The thesis: the December 9 hike is ~97% priced and the repricing already caused the crash to $40,900, so the decision landing without a hawkish surprise is the buy-the-fact trigger; $50,000 is the round-number level the bounce has to reclaim, and a daily close below $45,000 voids the call outright.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (258 bytes, UTF-8). The program checks the text against its pinned byte count and SHA-256 before writing, so any change to the call fails loudly instead of silently shipping a different text. No network, no clock — the same bytes on every run.

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for the entry
