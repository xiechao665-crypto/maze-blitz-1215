"""Fast exact maze solver: bidirectional bitboard BFS.

Each maze becomes one big integer whose bits are the open cells of a
padded grid (a wall column on both sides stops horizontal wrap).  One
BFS layer is then a handful of C-speed shifts and masks on that
integer, expanding alternately from the start and from the exit, so
the search meets in the middle after about half the path length in
layers.  No per-cell Python objects are allocated.
"""

import os
import sys

# '.' 'S' 'E' are open (bit 1); '#' is a wall (bit 0).
_TABLE = bytes.maketrans(b".SE#", b"1110")


def solve_one(rows, width):
    """Return the fewest 4-directional steps from S to E, or -1."""
    # Build the open-cell mask row by row.  Reversing each translated
    # row makes its leftmost cell the least significant bit of the row.
    open_mask = 0
    start = -1
    exit_cell = -1
    shift = 0  # one wall column per row (the last) stops wrap-around
    for row in rows:
        open_mask |= int(row.translate(_TABLE)[::-1], 2) << shift
        found = row.find(83)  # 'S'
        if found >= 0:
            start = shift + found
        found = row.find(69)  # 'E'
        if found >= 0:
            exit_cell = shift + found
        shift += width

    frontier_a = 1 << start
    frontier_b = 1 << exit_cell
    # Cells a side has not reached yet; the other side has reached a
    # cell exactly when that cell is no longer free for it, which is
    # how the meeting test below works without visited masks.
    free_a = open_mask ^ frontier_a
    free_b = open_mask ^ frontier_b
    dist_a = 0
    dist_b = 0

    while frontier_a and frontier_b:
        # Expand the start side by one layer.
        f = frontier_a
        frontier_a = ((f << 1) | (f >> 1) | (f << width) | (f >> width)) & free_a
        dist_a += 1
        if frontier_a & free_b != frontier_a:
            return dist_a + dist_b
        free_a ^= frontier_a
        if not frontier_a:
            break
        # Expand the exit side by one layer.
        f = frontier_b
        frontier_b = ((f << 1) | (f >> 1) | (f << width) | (f >> width)) & free_b
        dist_b += 1
        if frontier_b & free_a != frontier_b:
            return dist_a + dist_b
        free_b ^= frontier_b
    return -1


def solve(data):
    tokens = data.split()
    if not tokens:
        return ""
    count = int(tokens[0])
    pos = 1
    answers = []
    append = answers.append
    for _ in range(count):
        row_count = int(tokens[pos])
        col_count = int(tokens[pos + 1])
        pos += 2
        rows = tokens[pos:pos + row_count]
        pos += row_count
        append(str(solve_one(rows, col_count + 1)))
    return "\n".join(answers) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    inputs = [name for name in names if name.endswith(".in")]
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for name in inputs:
            with open(os.path.join("/input", name), "rb") as handle:
                data = handle.read()
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "w") as handle:
                handle.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
