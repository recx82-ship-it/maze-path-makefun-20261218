# maze-path-makefun-20261218

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/recx82-ship-it/maze-path-makefun-20261218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/recx82-ship-it/maze-path-makefun-20261218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast maze shortest-path solver in pure Python. It reads a file of grid
mazes (rows of `#`, `.`, `S`, `E`, mazes separated by a blank line) and
writes, per maze, the number of moves in a shortest 4-directional path
from `S` to `E`, or `-1` when no path exists.

The search is bidirectional breadth-first search, one level at a time from
whichever frontier is smaller, over the maze kept as a single bytearray:
a translate table recodes `.` to 0, walls and row newlines to a wall byte,
and `S`/`E` to the two visited marks, so claiming a cell is one byte store
and no neighbour ever needs a bounds check (the newline column and padded
wall rows guard every edge). A maze with no walls is answered directly by
Manhattan distance. It reads `/input/<id>.in` and writes
`/output/<id>.out` (via `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` when set);
run by hand with no input directory, it reads stdin and writes stdout.

## Run it

```sh
python3 main.py < sample.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=17s3abg9&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
