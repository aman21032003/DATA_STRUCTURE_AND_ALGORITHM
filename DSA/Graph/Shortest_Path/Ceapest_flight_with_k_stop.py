# go from src to dest in at most k stops(nodes) inbetween, give cheapest path cost else -1


import sys
from collections import deque
from typing import List


class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        # build adjacency list: u -> [(v, price), ...]
        adj_list = [[] for _ in range(n)]
        for u, v, cost in flights:
            adj_list[u].append([v, cost])

        # cost array - start city = 0, others = +∞
        min_cost = [sys.maxsize for _ in range(n)]
        min_cost[src] = 0

        # BFS queue holds (stopsUsed, city, costSoFar)
        queue = deque()
        queue.append([0, src, 0])

        while queue:
            stops, city, cost = queue.popleft()

            # Explore outward flights
            for nxt, price in adj_list[city]:
                new_cost = cost + price
                new_stops = stops + 1  # we have used one more flight

                # Respect stop limit: total flights ≤ k + 1
                if new_stops == k + 1 and nxt != dst:
                    continue

                # Relaxation: only continue if cheaper
                if new_cost < min_cost[nxt]:
                    min_cost[nxt] = new_cost
                    queue.append([new_stops, nxt, new_cost])

        return -1 if min_cost[dst] == sys.maxsize else min_cost[dst]


n = 4

flights = [[0, 1, 100], [1, 2, 100], [2, 3, 100], [0, 2, 500]]

src = 0
dst = 3
k = 1

obj = Solution()

ans = obj.findCheapestPrice(n, flights, src, dst, k)

print(ans)
# TC=O(n*e)
# SC=O(n+e)     n= r*c
