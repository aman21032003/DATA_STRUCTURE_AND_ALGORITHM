# topological sort=ordring of nodes in such a way that if there is an directed edge between u and v then
#  u should appesr before v in sort in this ordering there many ans return any one (using DFS)
e = 3
v = 4
edges = [[3, 0], [1, 0], [2, 0]]


class solution:
    def dfs(self, curr_node, visited, stack, adj_list):
        visited[curr_node] = 1
        for adjnode in adj_list[curr_node]:
            if visited[adjnode] == 0:
                self.dfs(adjnode, visited, stack, adj_list)

        stack.append(curr_node)

    def toposort(self, v, edges):
        adj_list = [[] for _ in range(v)]
        for u, w in edges:
            adj_list[u].append(w)

        stack = []
        visited = [0 for _ in range(v)]
        for i in range(v):
            if visited[i] == 0:
                self.dfs(i, visited, stack, adj_list)

        return stack[::-1]


obj = solution()
ans = obj.toposort(v, edges)
print(ans)
# TC=O(n+e) E=no.of edges
# SC=O(n)   n==v
