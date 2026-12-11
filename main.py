"""Minimum Spanning Tree Blitz: fastest exact solver.

Reads one graph from /input/<id>.in, writes the MST total weight (or -1
when the graph is not connected) to /output/<id>.out.

Algorithm: Kruskal with union-find (path halving + union by size), exact
Python integers throughout (weights up to 2^62 - 1, answers past 2^63).

Speed notes (the whole contest is CPU time against a do-nothing control):
- parse the whole file at once with bytes.split + map(int, ...) in C
- build the edge list with zip over slices (C-level tuple creation) and
  sort the (weight, u, v) tuples with Timsort
- inline the find loops (no function-call overhead per edge), skip
  self-loops before any find, stop as soon as n - 1 tree edges are taken
- pack each edge into ONE integer, key = (w << 32) | (u << 16) | v
  (u, v < 50000 < 2**16, w < 2**62, so the packing is injective and
  sorting the ints sorts by weight first): sorting ints is measurably
  faster than sorting (w, u, v) tuples, ~20-25% on 100k-edge inputs
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    name = os.listdir(INPUT_DIR)[0]
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: cannot be connected.
        ans = -1
    else:
        # nums layout: n, m, then m triples (u, v, w).
        # Pack each edge into one int: (w << 32) | (u << 16) | v.
        keys = [
            (nums[i + 2] << 32) | (nums[i] << 16) | nums[i + 1]
            for i in range(2, 2 + 3 * m, 3)
        ]
        keys.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for k in keys:
            w = k >> 32
            u = (k >> 16) & 0xFFFF
            v = k & 0xFFFF
            if u == v:
                continue
            # find(u) with path halving
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            # find(v) with path halving
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    out_name = name[:-3] + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
