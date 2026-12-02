# Checkers in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/77Lynn/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/77Lynn/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts (8x8 checkers, OpenSpiel dialect) engine that fits
in a single 4,090-byte `main.py`, standard library only. It plays the
make.fun house ladder through the env at `MAKEFUN_ENV_URL`
(POST /game, POST /move) until the trial answers "done".

How it plays:

- Bitboards over the 32 dark squares; step/jump tables and piece-square
  tables are generated at startup, nothing is read from disk.
- Negamax alpha-beta with a transposition table, killer moves,
  capture quiescence (a leaf is never a position with a capture to
  make), forced-move extensions, and iterative deepening.
- The search knows the 40-ply no-capture draw rule and plays for a
  capture before the count runs out when ahead.
- Evaluation: material (man 100, king 150), advancement and centre
  bonuses for men, centralised kings, back-rank defence, and a term
  that grows the material lead as pieces come off.
- Deterministic by construction: search is budgeted by node count
  (6,200 + 800 per piece on the board), never by a clock, and there is
  no randomness, so a replayed trial repeats move for move.

Local practice, kit trial-0 against the house ladder: Elo 1268
(5 won, 15 drawn, 4 lost over 24 games; drew the 125k-node engine
once and beat depth-8 four times), using 244 s of the 360 s clock,
slowest move 0.7 s. Move generation is fuzz-verified against an
independent reference on 25k positions and asserted equal to the
env's legal-move lists in live play.

MIT licensed (see LICENSE). Written for make.fun's "The strongest
checkers engine in 4 KB of Python" bounty:
https://make.fun/bounty/tiny-checkers-01-run-20261201
