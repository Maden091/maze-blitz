[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Maden091/maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Maden091/maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# maze-blitz

Fastest-batch maze solver: minimum 4-directional steps from `S`
to `E`, or `-1` when unreachable.

## Running it

```sh
python3 main.py < sample.txt
```

With harness files present it reads `/input/<id>.in` and writes
`/output/<id>.out` (honouring `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`); otherwise it reads stdin and writes
stdout. Input: `T` (1..64), then per maze `R C` (2..120) and
`R` rows of `.` `#` `S` `E`. Output: one answer per maze.

## How it is fast

Each maze is one big integer, one bit per cell on a padded grid,
so a whole BFS layer expands with four shifts and three ANDs in
C. Rows become bitmasks through a translation table parsed by
`int(..., 2)` — no Python loop touches individual cells. The
search stops the layer the exit bit enters the frontier, so the
layer count is exactly the shortest path. Verified against a
reference BFS on 300 random mazes; 64 open 120x120 mazes solve
in about 0.12 s locally.

## Licence

MIT; see `LICENSE`.
