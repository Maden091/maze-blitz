# Maze Blitz

Batch shortest-path solver for grid mazes. Each maze asks for
the minimum number of 4-directional steps from `S` to `E`, or
`-1` when the exit cannot be reached.

## Input and output

First line: `T`, the number of mazes (1..64). Per maze: a line
`R C` (each 2..120), then `R` rows of `.` (open), `#` (wall),
`S` (start) and `E` (exit). One answer line per maze.

```sh
python3 main.py < sample.txt
```

Under the harness, files `/input/<id>.in` are solved into
`/output/<id>.out`; `MAKEFUN_INPUT_DIR` and
`MAKEFUN_OUTPUT_DIR` override those directories. Without
harness files it falls back to stdin/stdout.

## Why it is fast

A maze is packed into one big integer, one bit per cell plus a
wall border. Each BFS layer expands with four shifts and a
couple of ANDs inside C big-integer code, and rows are turned
into bitmasks by a byte-translation table parsed with
`int(..., 2)`, so Python never loops over individual cells.
The search halts on the layer where the exit bit appears,
which is exactly the shortest-path length. Checked against a
plain reference BFS on hundreds of random mazes, including
sealed-exit cases.

## Licence

MIT, see `LICENSE`.
