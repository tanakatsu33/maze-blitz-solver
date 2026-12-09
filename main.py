"""64-Maze Blitz solver: bidirectional layer-by-layer BFS over a flat padded grid.

Reads the only .in file in /input and writes /output/<id>.out (one line per maze).
"""
import os

# Byte translation: open cells ('.', 'S', 'E') -> 0, everything else -> 1 (wall).
_TABLE = bytearray(b"\x01" * 256)
for _ch in b".SE":
    _TABLE[_ch] = 0
_TABLE = bytes(_TABLE)


def solve(g, s, e, W, dist):
    """Bidirectional BFS, expanding the smaller frontier one full layer at a time.

    g: bytearray, 0 = free, 1 = wall, 2 = seen from S, 3 = seen from E.
    dist[i]: BFS depth of cell i from the side that marked it.

    Stop rule: with ds / de the completed depths, the search stops once
    ds + de >= best.  Every meeting found while expanding a layer has the
    same value nd + de (resp. nd + ds): a meeting with a shallower cell of
    the other side would already have been seen when that cell was expanded,
    giving best <= ds + de and stopping the search before this layer.  So
    the first meeting in a layer is the optimum and is returned at once
    (after this layer ds + de == best would hold anyway).
    An exhausted frontier without a meeting means E is unreachable.
    """
    g[s] = 2
    g[e] = 3
    dist[s] = 0
    dist[e] = 0
    fs = [s]
    fe = [e]
    ds = de = 0
    nW = -W
    while True:
        if len(fs) <= len(fe):
            if not fs:
                break
            nd = ds + 1
            nxt = []
            app = nxt.append
            for p in fs:
                q = p + nW
                v = g[q]
                if not v:
                    g[q] = 2; dist[q] = nd; app(q)
                elif v == 3:
                    return nd + dist[q]
                q = p - 1
                v = g[q]
                if not v:
                    g[q] = 2; dist[q] = nd; app(q)
                elif v == 3:
                    return nd + dist[q]
                q = p + 1
                v = g[q]
                if not v:
                    g[q] = 2; dist[q] = nd; app(q)
                elif v == 3:
                    return nd + dist[q]
                q = p + W
                v = g[q]
                if not v:
                    g[q] = 2; dist[q] = nd; app(q)
                elif v == 3:
                    return nd + dist[q]
            fs = nxt
            ds = nd
        else:
            if not fe:
                break
            nd = de + 1
            nxt = []
            app = nxt.append
            for p in fe:
                q = p + nW
                v = g[q]
                if not v:
                    g[q] = 3; dist[q] = nd; app(q)
                elif v == 2:
                    return nd + dist[q]
                q = p - 1
                v = g[q]
                if not v:
                    g[q] = 3; dist[q] = nd; app(q)
                elif v == 2:
                    return nd + dist[q]
                q = p + 1
                v = g[q]
                if not v:
                    g[q] = 3; dist[q] = nd; app(q)
                elif v == 2:
                    return nd + dist[q]
                q = p + W
                v = g[q]
                if not v:
                    g[q] = 3; dist[q] = nd; app(q)
                elif v == 2:
                    return nd + dist[q]
            fe = nxt
            de = nd
    return -1


def run(data):
    if b"\r" in data:  # the rules promise LF line ends; tolerate CRLF anyway
        data = data.replace(b"\r", b"")
    tdata = data.translate(_TABLE)
    nl = data.find(b"\n")
    t = int(data[:nl])
    pos = nl + 1
    dist = [0] * (123 * 121 + 8)
    out = []
    for _ in range(t):
        nl = data.find(b"\n", pos)
        r, c = data[pos:nl].split()
        r = int(r)
        W = int(c) + 1  # the LF at the end of each row acts as the right/left wall
        pos = nl + 1
        end = pos + r * W
        pad = b"\x01" * W
        g = bytearray(pad)
        g += tdata[pos:end]
        g += pad
        s = data.find(b"S", pos, end) - pos + W
        e = data.find(b"E", pos, end) - pos + W
        out.append(str(solve(g, s, e, W, dist)))
        pos = end
    return "\n".join(out) + "\n"


def main():
    indir = "/input"
    outdir = "/output"
    name = next(f for f in os.listdir(indir) if f.endswith(".in"))
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    res = run(data)
    with open(os.path.join(outdir, name[:-3] + ".out"), "w") as f:
        f.write(res)


if __name__ == "__main__":
    main()
