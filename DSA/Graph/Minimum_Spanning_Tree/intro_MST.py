# spanning tree = a tree with n nodes and n-1 edges and all nodes should be reachable
# minimum spanning tree = a tree with n nodes and n-1 edges and all nodes should be
#                         reachable with minimum path cost


import heapq


class Solution:
    def spanningTree(self, V, edges):

        # Build adjacency list
        adj = [[] for _ in range(V)]

        for u, v, w in edges:
            adj[u].append([v, w])
            adj[v].append([u, w])

        visited = [False] * V

        # [weight, node]
        pq = [[0, 0]]

        mst_sum = 0

        while pq:
            weight, node = heapq.heappop(pq)

            if visited[node]:
                continue

            visited[node] = True
            mst_sum += weight

            for adjNode, edgeWeight in adj[node]:
                if not visited[adjNode]:
                    heapq.heappush(pq, [edgeWeight, adjNode])

        return mst_sum


V = 3
edges = [[0, 1, 5], [1, 2, 3], [0, 2, 1]]

obj = Solution()

print(obj.spanningTree(V, edges))
