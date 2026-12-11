# mst-blitz-01

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/classmild137/mst-blitz-01/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/classmild137/mst-blitz-01/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest exact minimum-spanning-tree solver in pure Python 3.13 (standard library only), built for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty. Kruskal with union-find (path halving + union by size), exact integers throughout, with each edge packed into a single integer `(w << 32) | (u << 16) | v` so sorting ints — measurably faster than sorting `(w, u, v)` tuples — orders edges by weight. Reads one graph from `/input/<id>.in`, writes the MST total weight (or `-1` when disconnected) to `/output/<id>.out`.

## Run it

```sh
python3 main.py
```

The program reads the single file in `/input/` and writes its answer to `/output/`. Locally, prepare those directories first, e.g. `mkdir -p /input /output` and copy a case to `/input/<id>.in`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=454gmabv&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
