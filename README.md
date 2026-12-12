# u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-v1

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mohamad824/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mohamad824/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest paths on a directed graph with non-negative
integer weights. Queries are grouped by source so each distinct source costs
one search, and each search stops as soon as every target asked from that
source is settled. The search is a bucket Dijkstra: nodes sharing a tentative
distance share one bucket, so the heap holds one entry per distinct distance
value instead of one per relaxation. Distances are exact Python integers
(weights up to 10^12, answers past 2^53 stay exact), unreachable targets
answer -1, and the distance array is reset through a touched-node list so
many-source cases never pay an O(N) refill per source. Reads the case from
`/input/<id>.in` and writes answers to `/output/<id>.out`.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=196fg0bj&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
