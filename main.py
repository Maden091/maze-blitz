#!/usr/bin/env python3
"""64-Maze Blitz: minimum 4-directional steps S -> E, or -1.

Bit-parallel BFS: each maze is one big integer, one bit per cell
on a padded grid (width C+2, wall border), so a whole BFS layer
expands with four shifts and three ANDs executed in C. Layers
stop the moment the exit bit enters the frontier, which makes
the layer count exactly the shortest-path length.

Reads /input/<id>.in -> /output/<id>.out when the harness
provides them (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR honoured);
otherwise reads stdin and writes stdout, as the public sample
does.
"""

import os
import sys

# '#' -> '0' (wall); '.', 'S', 'E' -> '1' (open). Every other
# byte maps to '0' so stray characters can never open a cell.
OPEN_TABLE = bytes(
    49 if byte in b".SE" else 48 for byte in range(256)
)


def solve(data: bytes) -> str:
    """Solve one batch: T, then T mazes of 'R C' + R rows."""
    lines = data.split(b"\n")
    if not lines or not lines[0].strip():
        return ""
    total = int(lines[0])
    out = []
    idx = 1
    for _ in range(total):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        rows, cols = map(int, lines[idx].split())
        idx += 1
        width = cols + 2
        open_bits = 0
        start = exit_bit = 0
        # Build the open-cell bitmask row by row. Bit position
        # r*width + c + 1; the padding column stays wall, which
        # stops left/right shifts wrapping into the next row.
        # A translation table turns a row into a binary string
        # ('1' open, '0' wall) that int(..., 2) parses in C, so
        # no Python loop ever touches individual cells.
        for r in range(rows):
            row = lines[idx + r].rstrip(b"\r")[:cols]
            base = r * width + 1
            open_bits |= int(row.translate(OPEN_TABLE)[::-1] or b"0", 2) << base
            s_at = row.find(b"S")
            if s_at >= 0:
                start = 1 << (base + s_at)
            e_at = row.find(b"E")
            if e_at >= 0:
                exit_bit = 1 << (base + e_at)
        idx += rows
        if not start or not exit_bit:
            out.append("-1")
            continue
        visited = start
        frontier = start
        steps = 0
        while frontier:
            if frontier & exit_bit:
                break
            frontier = (
                (frontier << 1)
                | (frontier >> 1)
                | (frontier << width)
                | (frontier >> width)
            ) & open_bits & ~visited
            visited |= frontier
            steps += 1
        else:
            steps = -1
        out.append(str(steps if frontier else -1))
    return "\n".join(out) + ("\n" if out else "")


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                answer = solve(fh.read())
            target = os.path.join(out_dir, name[:-3] + ".out")
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(answer)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
