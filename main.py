"""Fastest maze shortest-path solver.

Reads a file holding one or more grid mazes separated by a blank line
(each maze: rows of '#', '.', 'S', 'E') and writes, per maze, the number
of moves in a shortest 4-directional path from S to E, or -1.

Input/output follow the make.fun program harness: the single file in
$MAKEFUN_INPUT_DIR (default /input) is read and the answer is written to
the matching file in $MAKEFUN_OUTPUT_DIR (default /output). With no input
directory present, stdin/stdout are used instead, so the program can be
run by hand.

Method: bidirectional breadth-first search, one level at a time from
whichever frontier (from S, or back from E) is currently smaller, over
the maze kept as a single bytearray. A translate table first recodes the
bytes in C speed: '.' becomes 0 (open, unvisited), '#' and the newline
at the end of each row both become 35 (wall), 'S' becomes 1 and 'E'
becomes 2, the two visited marks. The newline column then doubles as the
wall on both sides of the grid, and one extra wall row is padded above
and below, so no neighbour ever needs a bounds check. Claiming a cell is
one byte store; a neighbour holding the other search's mark is where the
two searches meet, and the answer is the sum of the two level counts.
A maze with no walls at all is answered directly by the Manhattan
distance between S and E.
"""

import os
import sys

_TABLE = bytes.maketrans(b".\nSE", b"\x00#\x01\x02")


def solve_maze(maze):
    """Shortest S->E path length in one maze (bytes, no trailing blank)."""
    if maze.endswith(b"\n"):
        maze = maze[:-1]
    nl = maze.find(10)
    width = len(maze) if nl < 0 else nl
    stride = width + 1
    s = maze.find(83)  # 'S'
    e = maze.find(69)  # 'E'
    if 35 not in maze:  # no '#': open grid, Manhattan distance
        return abs(s // stride - e // stride) + abs(s % stride - e % stride)

    grid = bytearray(b"#" * stride)
    grid += maze.translate(_TABLE)
    grid += b"#" * stride

    fa = [s + stride]
    fb = [e + stride]
    da = db = 0
    while fa and fb:
        if len(fa) < len(fb) or (len(fa) == len(fb) and da <= db):
            da += 1
            nxt = []
            append = nxt.append
            for pos in fa:
                n = pos - 1
                v = grid[n]
                if v == 0:
                    grid[n] = 1
                    append(n)
                elif v == 2:
                    return da + db
                n = pos + 1
                v = grid[n]
                if v == 0:
                    grid[n] = 1
                    append(n)
                elif v == 2:
                    return da + db
                n = pos - stride
                v = grid[n]
                if v == 0:
                    grid[n] = 1
                    append(n)
                elif v == 2:
                    return da + db
                n = pos + stride
                v = grid[n]
                if v == 0:
                    grid[n] = 1
                    append(n)
                elif v == 2:
                    return da + db
            fa = nxt
        else:
            db += 1
            nxt = []
            append = nxt.append
            for pos in fb:
                n = pos - 1
                v = grid[n]
                if v == 0:
                    grid[n] = 2
                    append(n)
                elif v == 1:
                    return da + db
                n = pos + 1
                v = grid[n]
                if v == 0:
                    grid[n] = 2
                    append(n)
                elif v == 1:
                    return da + db
                n = pos - stride
                v = grid[n]
                if v == 0:
                    grid[n] = 2
                    append(n)
                elif v == 1:
                    return da + db
                n = pos + stride
                v = grid[n]
                if v == 0:
                    grid[n] = 2
                    append(n)
                elif v == 1:
                    return da + db
            fb = nxt
    return -1


def solve(data):
    if not data.strip():
        return b""
    answers = [str(solve_maze(maze)) for maze in data.split(b"\n\n")]
    return ("\n".join(answers) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
