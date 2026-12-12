import os
import sys
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    end_edges = 3 + 3 * m
    while i < end_edges:
        u = nums[i]
        v = nums[i + 1]
        if u != v:
            adj[u].append((v, nums[i + 2]))
        i += 3

    # Group queries by source so each distinct source costs one Dijkstra run.
    by_source = {}
    answers = [0] * q
    qi = 0
    while i < len(nums) and qi < q:
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            answers[qi] = 0
        else:
            bucket = by_source.get(s)
            if bucket is None:
                by_source[s] = [(t, qi)]
            else:
                bucket.append((t, qi))
        qi += 1

    inf = float("inf")
    dist = [inf] * n
    is_target = bytearray(n)
    touched = []

    for s, bucket in by_source.items():
        # Distinct targets still to settle for this source.
        remaining = 0
        for t, _ in bucket:
            if not is_target[t]:
                is_target[t] = 1
                remaining += 1

        # Bucket Dijkstra: nodes sharing a tentative distance share one
        # bucket, so the heap holds one entry per distinct distance value
        # rather than one per relaxation. Exact for non-negative weights,
        # zero included; stale bucket entries are filtered by dist check.
        touched.clear()
        dist[s] = 0
        touched.append(s)
        buckets = {0: [s]}
        bucket_get = buckets.get
        dist_heap = [0]
        while dist_heap and remaining:
            d = heappop(dist_heap)
            nodes = buckets.pop(d, None)
            if nodes is None:
                continue
            for u in nodes:
                if dist[u] != d:
                    continue
                if is_target[u]:
                    is_target[u] = 0
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] is inf:
                            touched.append(v)
                        dist[v] = nd
                        b = bucket_get(nd)
                        if b is None:
                            buckets[nd] = [v]
                            heappush(dist_heap, nd)
                        else:
                            b.append(v)

        for t, idx in bucket:
            dt = dist[t]
            answers[idx] = -1 if dt == inf else dt
            is_target[t] = 0
        for v in touched:
            dist[v] = inf

    return "\n".join(map(str, answers)).encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    out = solve(data)
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/" + name[:-3] + ".out", "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
