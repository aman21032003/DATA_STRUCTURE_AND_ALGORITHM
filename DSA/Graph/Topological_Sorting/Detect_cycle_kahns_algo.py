# detect cycle in a graph (using kahns algo only work on DAG(directed a cyclic graph))
# if kahns not work then its a have a cycle

e = 3
v = 4
edges = [[0, 1], [1, 2], [2, 3], [3, 1]]

from collections import deque


class solution:
    def toposort(self, v, edges):
        adj_list = [[] for _ in range(v)]
        indegree = [0 for _ in range(v)]

        for u, w in edges:
            adj_list[u].append(w)
            indegree[w] += 1

        que = deque()
        res = []

        for i in range(v):
            if indegree[i] == 0:
                que.append(i)

        while len(que) != 0:
            curr_node = que.popleft()
            res.append(curr_node)
            for adjnode in adj_list[curr_node]:
                indegree[adjnode] -= 1
                if indegree[adjnode] == 0:
                    que.append(adjnode)

        if len(res) == v:
            return False
        else:
            return True


obj = solution()
x = obj.toposort(v, edges)
print(x)

# TC=O(3n+e) E=no.of edges
# SC=O(3n)   n==v
