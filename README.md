# Adaptive Bidirectional BFS Maze Solver

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Richat1801/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Richat1801/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fastest Python 3.13 maze shortest-path solver for the make.fun bounty:
for every maze in the input file, print the number of moves in a shortest
path from `S` to `E`, or `-1` when `E` is unreachable. Mazes are separated
by one empty line; one answer line per maze, in order.

## Algorithm

- A maze with no walls is answered directly with the Manhattan distance.
- Otherwise the grid is padded with a wall border (built with C-speed
  `bytes.translate` / `replace`), so neighbour steps need no bounds checks,
  and searched with a bidirectional breadth-first search over a `bytearray`
  of cell marks — one level from each side per round, so the first contact
  between the two searches gives the exact distance as `da + db`.
  Bidirectional search ends almost immediately when one side is walled into
  a small region, the common no-path case.
- The search adapts: when both frontiers grow wide (open / random grids) or
  both stay tiny for hundreds of levels (long corridors, perfect mazes), it
  hands over to a plain one-way level-by-level BFS from the S frontier —
  the E-side marks are cleared with a single `translate`, so the goal
  becomes an ordinary open cell again. This avoids the second search's
  overhead exactly where it stops paying for itself.

Pure Python 3.13 standard library, deterministic, no network.

## Run

As graded, the program reads the only file in `/input/` and writes the
answers to the matching file in `/output/`:

```sh
python3 -P -s main.py
```

For local testing, pass input and output paths explicitly:

```sh
python3 main.py input.in output.out
```

## License

MIT — see [LICENSE](LICENSE).
