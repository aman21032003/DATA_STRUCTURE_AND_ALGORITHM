# color the graph only using two color
# two adjecent vertex must not have same color

# graph = [
#     [],
#     [2, 8],
#     [1, 3, 4],
#     [2],
#     [2, 5],
#     [4, 6],
#     [5, 7],
#     [6, 8],
#     [1, 7, 9],
#     [8],
# ]

graph = [  # disconnected graph
    [1],  # 0 → 1
    [0],  # 1 → 0
    [3],  # 2 → 3
    [2],  # 3 → 2
    [],  # 4 has no connection
]


class Solution:
    # Helper DFS to try coloring one component
    def dfs(self, current_node, visited, graph, color):
        visited[current_node] = color  # paint current node
        for adjNode in graph[current_node]:  # go through all neighbors
            if visited[adjNode] != -1:  # neighbor already colored
                if visited[adjNode] == color:  # same color → clash!
                    return False
            else:
                # color neighbor with opposite color (1 - color)
                ans = self.dfs(
                    adjNode, visited, graph, 1 - color
                )  # logic to change color
                if ans == False:  # clash found deeper
                    return False
        return True  # this branch is fine

    def isBipartite(self, graph: list[list[int]]) -> bool:
        total_nodes = len(graph)
        visited = [-1] * total_nodes  # -1 means "no color yet"
        for index in range(0, total_nodes):
            if visited[index] == -1:  # unvisited component
                ans = self.dfs(index, visited, graph, 0)  # start with color 0
                if ans == False:  # clash in this component
                    return False
        return True  # all components are okay


obj = Solution()
ans = obj.isBipartite(graph)
print(ans)
# TC=O(n+e) E=no.of edges
# SC=O(n)
