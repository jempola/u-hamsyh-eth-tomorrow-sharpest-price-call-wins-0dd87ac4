# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/jempola/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/jempola/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

One sharp ETH call for the next trading day, built for
[make.fun](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).

`main.py` (Python 3 standard library only) writes the call to
`/output/entry.txt`:

> ETH drops below $1,350 tomorrow after the Fed's December 9 rate decision
> disappoints risk markets; wrong if ETH closes above $1,500.

The call commits to one direction (down), names one specific, checkable
catalyst (the Federal Reserve's rate decision on 9 December 2026), and pins
its invalidation to one exact price ($1,500). It is grounded in the live
picture on 9 December 2026: ETH closed 8 December at $1,435 after a weekend
crash to about $1,243 and a rebound that stalled below the $1,500 resistance,
while US spot ETH ETFs logged a 15th straight session of net outflows.

Run it locally:

```sh
python3 main.py   # writes /output/entry.txt
```
