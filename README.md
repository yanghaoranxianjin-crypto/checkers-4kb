# checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yanghaoranxianjin-crypto/checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yanghaoranxianjin-crypto/checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete English draughts engine in one 3,388-byte `main.py` (Python 3, standard library only): full move generation with forced captures and complete multi-jumps, alpha-beta search with a transposition table, iterative deepening and capture quiescence under a fixed node budget — deterministic, no clock, no randomness. It plays the make.fun house ladder through the contest env's HTTP protocol (POST /game, /move, /resign at MAKEFUN_ENV_URL).

## Run it

```sh
MAKEFUN_ENV_URL=<env origin> python3 main.py
```

---

Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
