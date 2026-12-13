#!/usr/bin/env python3
"""Solve a batch of mazes: shortest S-to-E path, or -1.

Input format: a count T, then for each maze a line "R C"
followed by R rows over the alphabet '.', '#', 'S', 'E'.
Movement is 4-directional and the answer is the number of
steps on a shortest route, or -1 when the exit is sealed off.

Speed strategy: pack each maze into a single Python integer,
one bit per cell, with a one-cell wall border around the grid.
A breadth-first layer is then just four big-integer shifts
(left, right, up, down) masked against the open cells, all
executed in C. The border bits are never open, so horizontal
shifts cannot wrap from one row into the next. The layer on
which the exit bit first appears is exactly the shortest
distance, so the search stops there.

I/O: when the harness drops files in the input directory
(MAKEFUN_INPUT_DIR, default /input), each "<id>.in" is solved
into "<id>.out" under MAKEFUN_OUTPUT_DIR (default /output).
With no such files the program reads stdin and writes stdout,
which is how the public sample is exercised.
"""

import os
import sys
from pathlib import Path

# Byte translation turning a maze row into a binary digit row:
# open cells ('.', 'S', 'E') become '1', everything else '0'.
_table = bytearray(b"0" * 256)
for _ch in b".SE":
    _table[_ch] = ord("1")
OPEN_DIGITS = bytes(_table)
del _table, _ch


def shortest_steps(rows: list[bytes], n_rows: int, n_cols: int) -> int:
    """Bit-parallel BFS over one maze given as raw row bytes."""
    if len(rows) < n_rows or n_rows <= 0 or n_cols <= 0:
        return -1  # truncated or degenerate grid: no route exists
    stride = n_cols + 2  # grid width including the wall border
    free = 0  # bitmask of walkable cells
    start = goal = 0
    for r, raw in enumerate(rows):
        row = raw.rstrip(b"\r")[:n_cols]
        offset = r * stride + 1  # skip the left border column
        # Reversing the digit row puts column c at bit offset+c,
        # so int(..., 2) parses the whole row in C at once.
        digits = row.translate(OPEN_DIGITS)[::-1]
        if digits:
            free |= int(digits, 2) << offset
        s_col = row.find(b"S")
        if s_col >= 0:
            start = 1 << (offset + s_col)
        e_col = row.find(b"E")
        if e_col >= 0:
            goal = 1 << (offset + e_col)
    if not start or not goal:
        return -1
    seen = start
    wave = start
    distance = 0
    while wave and not wave & goal:
        wave = (
            (wave << 1)
            | (wave >> 1)
            | (wave << stride)
            | (wave >> stride)
        ) & free & ~seen
        seen |= wave
        distance += 1
    return distance if wave & goal else -1


def solve_batch(data: bytes) -> str:
    """Solve every maze in one input blob, one answer per line."""
    lines = data.split(b"\n")
    cursor = 0

    def next_content_line() -> bytes:
        nonlocal cursor
        while cursor < len(lines) and not lines[cursor].strip():
            cursor += 1
        line = lines[cursor] if cursor < len(lines) else b""
        cursor += 1
        return line

    header = next_content_line()
    if not header.strip():
        return ""
    answers = []
    for _ in range(int(header)):
        dims = next_content_line().split()
        n_rows, n_cols = int(dims[0]), int(dims[1])
        grid = lines[cursor:cursor + n_rows]
        cursor += n_rows
        answers.append(str(shortest_steps(grid, n_rows, n_cols)))
    return "\n".join(answers) + ("\n" if answers else "")


def run() -> int:
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    inputs = sorted(in_dir.glob("*.in")) if in_dir.is_dir() else []
    if inputs:
        out_dir.mkdir(parents=True, exist_ok=True)
        for path in inputs:
            result = solve_batch(path.read_bytes())
            (out_dir / (path.stem + ".out")).write_text(result)
    else:
        sys.stdout.write(solve_batch(sys.stdin.buffer.read()))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
