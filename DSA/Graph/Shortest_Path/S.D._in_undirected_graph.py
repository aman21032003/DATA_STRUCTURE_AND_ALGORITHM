# give shortest distance of source  from each node  else return -1
from collections import deque


def shortestpath(adj, src):  # src=source
    n = len(adj)
    dis = [-1 for _ in range(n)]
    que = deque()
    que.append([src, 0])
    dis[src] = 0
    while len(que) != 0:
        node, dis_travel = que.popleft()
        for adjnode in adj[node]:
            if dis[adjnode] == -1:
                dis[adjnode] = dis_travel + 1
                que.append([adjnode, dis_travel + 1])
    return dis


src = 1
adj = [
    [1, 2],  # 0
    [0, 3],  # 1
    [0, 4],  # 2
    [1, 5],  # 3
    [2, 5, 6],  # 4
    [3, 4, 7],  # 5
    [4, 7],  # 6
    [5, 6],  # 7
]

print(shortestpath(adj, src))


# 0 ─── 1
# │     │
# │     3
# │     │
# 2 ─── 4 ─── 6
#       │     │
#       └──5──┘
#          │
#          7
# TC=O(n+e) E=no.of edges
# SC=O(n)   n==v
