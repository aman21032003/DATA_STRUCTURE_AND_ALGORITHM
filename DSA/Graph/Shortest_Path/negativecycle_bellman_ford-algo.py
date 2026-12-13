# intro to bellman ford algo

# especialy use if any single negative weight in graph
# work on cycle or negative cycle
# only work on DG(directed graph)
# if undirected grah then convert into directed


# working
# 1. relax all the edges by n-1 times(itration) sequentially
#    if dis[u]+w<dis[v]        u --w--> v
#    dis[v]=diw[u]+w


# detect cycle
# detect cycle in graph if not return distance else return [-1]


class Solution:
    def bellmanFord(self, V, edges, src):
        INF = 10**8  # a very large number
        dist = [INF for _ in range(V)]
        dist[src] = 0  # distance to source is zero

        # repeat edge relaxation V-1 times
        for _ in range(V - 1):
            for u, v, w in edges:
                if dist[u] != INF and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

        # check for negative-weight cycles
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                return [-1]  # cycle found

        return dist  # shortest distances


# Function call
V = 5

edges = [[0, 1, 2], [0, 2, 4], [1, 2, -1], [1, 3, 3], [2, 3, 2], [3, 4, 1]]

src = 0

sol = Solution()

ans = sol.bellmanFord(V, edges, src)
print(ans)

# TC=O(v*e) E=no.of edges   IMP
# SC=O(v)     n==v
