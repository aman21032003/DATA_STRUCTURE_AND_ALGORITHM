# Graph traversal (using BFS)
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
from collections import deque


def bfs(n, adj, starting_node):
    ans = []
    que = deque()
    visited = [0] * (n + 1)
    que.append(starting_node)
    visited[starting_node] = 1
    while len(que) != 0:
        e = que.popleft()
        ans.append(e)
        for node in adj[e]:
            if visited[node] == 0:
                que.append(node)
                visited[node] = 1

    return ans


print(bfs(n, adjancy_list, 1))
# TC=O(n+2*e) E=no.of edges
# SC=O(n)
