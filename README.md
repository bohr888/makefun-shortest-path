# Shortest Path Blitz — Fastest Solver Wins

[![make.fun competition](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bohr888/makefun-shortest-path/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bohr888/makefun-shortest-path/reward.svg)](https://make.fun)

Entry for the [make.fun](https://make.fun) bounty "Shortest Path Blitz:
Fastest Solver Wins": given a directed graph with non-negative integer
weights (zero-weight edges and cycles allowed) and up to 50,000 queries,
answer each query's exact shortest-path weight, or -1 when unreachable.

## Approach

- Parse every integer in one shot (`map(int, data.split())` over the raw
  bytes) and build adjacency once as lists of `(v, w)` pairs, dropping
  self-loops, which can never improve a path.
- Group queries by source and deduplicate repeated `(s, t)` pairs;
  `s == t` is answered 0 without searching.
- Run one heap Dijkstra per distinct source that still has unanswered
  targets, stopping as soon as every target asked from that source is
  settled — never searching past the last target asked.
- A shared distance list is reset through a touched-nodes list, so
  many-source cases never pay O(N) initialization per source; target
  tracking uses a `bytearray` of marks with a countdown.
- Distances stay exact Python integers end to end (answers can pass
  2^53), and output is written in a single join.

Verified locally against all four public examples (byte-identical),
against an independent Bellman-Ford on hundreds of random small graphs
(zero weights, parallel edges, self-loops, unreachable and repeated
queries), and timed on synthetic heavy cases shaped like the hidden
tests (few sources with many queries, many sources over small graphs,
repeated pairs, a long chain with huge weights, and no edges).
