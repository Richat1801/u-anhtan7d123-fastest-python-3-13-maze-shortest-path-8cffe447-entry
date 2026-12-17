import os

# cell marks: 0 open, 1 reached from S, 2 reached from E, 3 wall / padding
_MARK = bytes(3 if i == 35 else 10 if i == 10 else 0 for i in range(256))
# marks -> blocked bytearray for the one-way search (S-side + walls blocked)
_BLOCK = bytes(1 if i in (1, 3) else 0 for i in range(256))


def solve(maze):
    nl = maze.find(b"\n")
    cols = nl if nl >= 0 else len(maze)
    s = maze.find(b"S")
    e = maze.find(b"E")
    sr, sc = divmod(s, cols + 1)
    er, ec = divmod(e, cols + 1)
    if 35 not in maze:  # no walls: Manhattan distance
        return abs(sr - er) + abs(sc - ec)
    # Pad with a wall border so neighbour steps need no bounds checks.
    width = cols + 2
    pad = b"\x03" * width
    body = maze.translate(_MARK).replace(b"\n", b"\x03\x03")
    marks = bytearray(pad + b"\x03" + body + b"\x03" + pad)
    start = (sr + 1) * width + sc + 1
    goal = (er + 1) * width + ec + 1
    marks[start] = 1
    marks[goal] = 2
    qa = [start]
    qb = [goal]
    da = db = 0
    # Bidirectional BFS, one level from each side per round. When a side
    # steps onto a cell the other side reached, da + db is the exact
    # shortest distance (levels stay in lockstep).
    while qa and qb:
        da += 1
        nxt = []
        append = nxt.append
        for i in qa:
            j = i - 1
            v = marks[j]
            if v == 0:
                marks[j] = 1
                append(j)
            elif v == 2:
                return da + db
            j = i + 1
            v = marks[j]
            if v == 0:
                marks[j] = 1
                append(j)
            elif v == 2:
                return da + db
            j = i - width
            v = marks[j]
            if v == 0:
                marks[j] = 1
                append(j)
            elif v == 2:
                return da + db
            j = i + width
            v = marks[j]
            if v == 0:
                marks[j] = 1
                append(j)
            elif v == 2:
                return da + db
        qa = nxt
        if not qa:
            break
        db += 1
        nxt = []
        append = nxt.append
        for i in qb:
            j = i - 1
            v = marks[j]
            if v == 0:
                marks[j] = 2
                append(j)
            elif v == 1:
                return da + db
            j = i + 1
            v = marks[j]
            if v == 0:
                marks[j] = 2
                append(j)
            elif v == 1:
                return da + db
            j = i - width
            v = marks[j]
            if v == 0:
                marks[j] = 2
                append(j)
            elif v == 1:
                return da + db
            j = i + width
            v = marks[j]
            if v == 0:
                marks[j] = 2
                append(j)
            elif v == 1:
                return da + db
        qb = nxt
        # Hand over to a plain one-way BFS from the S frontier when both
        # frontiers are wide (open/random grids, where the second search
        # only adds overhead) or both stay tiny for hundreds of levels
        # (long corridors / perfect mazes). The E-side marks are cleared
        # by the translate, so the goal is an ordinary open cell again.
        if (len(qa) > 128 and len(qb) > 128) or (
            da > 255 and len(qa) < 17 and len(qb) < 17
        ):
            blocked = bytearray(marks.translate(_BLOCK))
            queue = qa
            dist = da
            while queue:
                dist += 1
                nxt = []
                append = nxt.append
                for i in queue:
                    j = i - 1
                    if not blocked[j]:
                        if j == goal:
                            return dist
                        blocked[j] = 1
                        append(j)
                    j = i + 1
                    if not blocked[j]:
                        if j == goal:
                            return dist
                        blocked[j] = 1
                        append(j)
                    j = i - width
                    if not blocked[j]:
                        if j == goal:
                            return dist
                        blocked[j] = 1
                        append(j)
                    j = i + width
                    if not blocked[j]:
                        if j == goal:
                            return dist
                        blocked[j] = 1
                        append(j)
                queue = nxt
            return -1
    return -1


def main():
    if os.path.isdir("/input"):
        name = os.listdir("/input")[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out_path = "/output/" + name.rsplit(".", 1)[0] + ".out"
    else:
        import sys

        with open(sys.argv[1], "rb") as fh:
            data = fh.read()
        out_path = sys.argv[2]
    answers = [str(solve(m)) for m in data.rstrip(b"\n").split(b"\n\n")]
    with open(out_path, "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
