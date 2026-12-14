[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/xiechao665-crypto/maze-blitz-1215/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/xiechao665-crypto/maze-blitz-1215/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz solver

Entry for make.fun's "64-Maze Blitz: Fastest Python Solver Wins"
($2, 3 places paid, closes Tuesday 2026-12-15 09:00 CST).

`main.py` (Python 3.13, standard library only) reads a batch of grid
mazes from `/input/<id>.in` and writes one line per maze to
`/output/<id>.out`: the minimum number of 4-directional steps from
`S` to `E`, or `-1` when unreachable. With no `/input` file it reads
standard input and prints, which is how the public sample is checked.

## How it works

Each maze becomes one big integer whose bits are the open cells of a
padded grid (one wall column per row stops horizontal wrap-around).
A whole BFS layer is then a handful of C-speed shifts and masks on
that integer — no per-cell Python objects. The search expands
alternately from the start and from the exit, so it meets in the
middle after about half the path length in layers, and the meeting
test reuses the "not yet reached" masks instead of keeping separate
visited masks.

## Local checks

- Public sample: outputs `8` and `-1`.
- 205 random and edge-shape mazes (2×2 up to 30×30, wall densities
  0.1–0.4, 1×120 and 120×1 corridors) match a reference BFS exactly.
- Timing on this machine, process start included, ~250,000 cells per
  batch: 64 random 64×64 mazes ≈ 38 ms; 17 open 120×120 grids
  ≈ 46 ms; 17 snake-corridor 120×120 mazes (answer 7139 each)
  ≈ 338 ms — all well under the 0.75 s per-test cap.
