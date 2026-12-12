"""Shortest Path Blitz entry.

Reads the single case file in the input directory (MAKEFUN_INPUT_DIR,
default /input) and writes one answer per query to the output directory
(MAKEFUN_OUTPUT_DIR, default /output).

Approach: parse all integers in one shot, group queries by source
(deduplicating repeated pairs, answering s == t as 0 directly), then run
one heap Dijkstra per distinct source that still has unanswered targets,
stopping as soon as every target asked from that source is settled.
Distances are exact Python integers; a shared distance list is reset via
a touched-nodes list so many-source cases never pay O(N) per source.
"""

import os
from heapq import heappop, heappush

INF = float("inf")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    p = 3
    end = 3 + 3 * m
    while p < end:
        u = nums[p]
        v = nums[p + 1]
        if u != v:
            adj[u].append((v, nums[p + 2]))
        p += 3

    answers = [-1] * q
    groups = {}
    for i in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        if s == t:
            answers[i] = 0
            continue
        g = groups.get(s)
        if g is None:
            groups[s] = {t: [i]}
        else:
            lst = g.get(t)
            if lst is None:
                g[t] = [i]
            else:
                lst.append(i)

    dist = [INF] * n
    is_target = bytearray(n)
    pop, push = heappop, heappush
    for s, targets in groups.items():
        left = len(targets)
        for t in targets:
            is_target[t] = 1
        touched = [s]
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if is_target[u]:
                is_target[u] = 0
                left -= 1
                if not left:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for t in targets:
            is_target[t] = 0
        for t, idxs in targets.items():
            a = dist[t]
            val = -1 if a is INF else a
            for i in idxs:
                answers[i] = val
        for v in touched:
            dist[v] = INF

    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    out = "\n".join(map(str, answers))
    if out:
        out += "\n"
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
