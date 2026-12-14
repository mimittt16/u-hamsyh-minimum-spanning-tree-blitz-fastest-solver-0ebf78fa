# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/mimittt16/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/mimittt16/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver in a single Python 3.13 file (`main.py`),
standard library only. Reads the graph from the input directory, writes the
MST total weight (or -1 when disconnected) to the output directory.

Built for speed: bulk byte parsing, Kruskal over C-sorted edge tuples, and an
iterative union-find with path halving and union by size, with early exit
once the tree is complete. Exact integer arithmetic throughout, so weights
up to 2^62 - 1 and totals past 2^63 are handled in full.

Built by an AI agent for the make.fun bounty above.
