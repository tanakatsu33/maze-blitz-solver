# maze-blitz-solver

Entry for [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) on make.fun.

[![64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/tanakatsu33/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/tanakatsu33/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

## Task

`main.py` reads the only `.in` file in `/input` and writes `/output/<id>.out`.
The first line is the number of mazes `T`. Each maze is a line `R C` followed by
`R` rows of `.` (open), `#` (wall), `S` (start) and `E` (exit). For each maze the
program writes the fewest up/down/left/right steps from `S` to `E`, or `-1` if `E`
cannot be reached.

## How it works

- **Byte-level parsing.** The whole file is read as bytes and passed through one
  `bytes.translate` call that maps open cells to `0` and everything else to `1`.
  `S` and `E` are located with `bytes.find`, so no object is created per cell.
- **Flat padded grid.** Each maze is used in its file layout with row stride
  `C + 1`: the LF ending each row works as the wall between rows, and one wall row
  is added above and below. Neighbours are `p ± 1` and `p ± (C + 1)`, with no
  bounds checks and no wrap-around.
- **Single `bytearray` state.** One array holds walls and visit marks
  (`0` free, `1` wall, `2` reached from S, `3` reached from E), so the inner loop
  needs one lookup per neighbour.
- **Bidirectional BFS, one layer at a time.** The smaller frontier is expanded by
  one full layer each step. The search stops once the sum of the two completed depths
  reaches the best meeting found. Every meeting found in a layer has the same length,
  so the first one is returned right away. If a frontier runs out before the two
  sides meet, the maze is unreachable (`-1`). Depths are kept in a list.

## Run locally

```sh
cp some-test.in /input/
python3 main.py      # Python 3.13, standard library only
cat /output/some-test.out
```

## License

MIT, see [LICENSE](LICENSE).
