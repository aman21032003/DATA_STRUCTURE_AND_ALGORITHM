# detect cycle in a graph (using DFS)
v = 4
e = 4
edeges = [[0, 1], [0, 2], [1, 2], [2, 3]]

from collections import deque


class solution:
    def dfs(self, node, parent, visited, adj_list):
        visited[node] = 1
        for adjnode in adj_list[node]:
            if visited[adjnode] == 0:
                ans = self.dfs(adjnode, node, visited, adj_list)
                if ans == True:
                    return True
            elif visited[adjnode] == 1 and adjnode != parent:
                return True
        return False

    def iscycle(self, v, edges):
        adj_list = [[] for _ in range(v)]
        for u, w in edges:
            adj_list[u].append(w)
            adj_list[w].append(u)

        visited = [0] * v
        for i in range(0, v):
            if visited[i] == 1:
                continue
            if self.dfs(1, -1, visited, adj_list) == True:
                return True
        return False


obj = solution()
print(obj.iscycle(v, edeges))
# TC=O(2n+2*e)   E=no.of edges
# SC=O(2n)
