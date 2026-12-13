# dijkstra alogo using ( 1. priority queue) (in python use this)
# not work on a single negative weigth graph(infenite loop)
# and a graph containing negative cycle

import heapq


class Solution:

    def dijkstra(self, V, edges, src):

        adj_list = [[] for _ in range(V)]
        for u, v, d in edges:
            adj_list[u].append([v, d])

        distance = [float("inf") for _ in range(V)]
        distance[src] = 0
        priority_queue = [[0, src]]  # (dist, vertex)

        while priority_queue:
            curr_dist, node = heapq.heappop(priority_queue)

            if curr_dist != distance[node]:
                continue

            for adjNode, weight in adj_list[node]:
                dist_trav = curr_dist + weight
                if dist_trav < distance[adjNode]:
                    distance[adjNode] = dist_trav
                    heapq.heappush(priority_queue, [dist_trav, adjNode])

        return distance


V = 5

edges = [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1], [2, 3, 5], [3, 4, 3]]

src = 0

obj = Solution()

ans = obj.dijkstra(V, edges, src)

print(ans)

# TC=O(elogv) E=no.of edges   IMP
# SC=O(n)     n==v
