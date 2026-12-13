# detect cycle in dircted graph

V = 4
edges = [[0, 1], [1, 2], [2, 3], [3, 1]]


class Solution:
    # DFS that returns True as soon as a cycle is detected
    def dfs(self, current_node, visited, path_visited, adj_list):
        visited[current_node] = 1  # mark as visited (gray → black later)
        path_visited[current_node] = 1  # mark as part of current path (gray)

        for adjNode in adj_list[current_node]:  # explore all outgoing edges
            if visited[adjNode] == 0:  # white node
                x = self.dfs(adjNode, visited, path_visited, adj_list)
                if x == True:  # cycle found deeper
                    return True
            elif path_visited[adjNode] == 1:  # edge to gray node → cycle
                return True

        path_visited[current_node] = 0  # leave path (node becomes black)
        return False

    def isCycle(self, V, edges):
        # build adjacency list
        adj_list = [[] for _ in range(V)]
        for u, v in edges:  # edge u → v
            adj_list[u].append(v)

        visited = [0] * V  # 0 = white (not visited at all)
        path_visited = [0] * V  # 0 = not in current DFS call stack

        for i in range(V):  # handle all components
            if visited[i] == 0:
                ans = self.dfs(i, visited, path_visited, adj_list)
                if ans == True:
                    return True  # cycle exists
        return False  # no cycles anywhere


obj = Solution()
ans = obj.isCycle(V, edges)
print(ans)
