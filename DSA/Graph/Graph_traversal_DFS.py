# Graph traversal (using DFS)
# traversal not always start with root it can be start from any vertex given in question
n = 9
adjancy_list = [
    [],
    [2, 8],
    [1, 3, 4],
    [2],
    [2, 5],
    [4, 6],
    [5, 7],
    [6, 8],
    [1, 7, 9],
    [8],
]
visited = [0] * (n + 1)


def dfs(node, res, visited, adj):
    visited[node] = 1
    res.append(node)
    for k in adj[node]:
        if visited[k] == 0:
            dfs(k, res, visited, adj)


res = []
dfs(1, res, visited, adjancy_list)
print(res)

# TC=O(n+2*e) E=no.of edges
# SC=O(3n)
