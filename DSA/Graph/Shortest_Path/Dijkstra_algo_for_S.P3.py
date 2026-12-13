# dijkstra alogo using (3. using Queue not better than other two)
# not work on a single negative weigth graph(infenite loop)
# and a graph containing negative cycle

from collections import deque


class Solution:
    def dijkstra(self, V, edges, src):

        # 1. Build adjacency list
        adj_list = [[] for _ in range(V)]

        for u, v, w in edges:
            adj_list[u].append([v, w])

        # 2. Distance array
        distance = [float("inf")] * V
        distance[src] = 0

        # 3. Queue
        queue = deque()
        queue.append(src)

        # 4. Process queue
        while queue:
            node = queue.popleft()

            for adjNode, weight in adj_list[node]:

                dist_trav = distance[node] + weight

                if dist_trav < distance[adjNode]:
                    distance[adjNode] = dist_trav
                    queue.append(adjNode)

        return distance


edges = [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1], [2, 3, 5], [3, 4, 3]]

obj = Solution()

ans = obj.dijkstra(5, edges, 0)

print(ans)

# TC = O((V + E) log V)
# SC = O(V + E)
