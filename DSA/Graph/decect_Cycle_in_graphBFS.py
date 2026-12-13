# detect cycle in a graph (using BFS)
v = 4
e = 4
edeges = [[0, 1], [0, 2], [1, 2], [2, 3]]

from collections import deque


class solution:
    def iscycle(self, v, edges):
        adj_list = [[] for _ in range(v)]  # creating a adjancy matrix
        for u, w in edges:
            adj_list[u].append(w)
            adj_list[w].append(u)  # end

        visited = [0] * v
        for i in range(0, v):  # for disconnected component
            if visited[i] == 1:
                continue
            queue = deque()
            queue.append((i, -1))
            visited[i] = 1
            while len(queue) != 0:
                node, parent = queue.popleft()
                for adjnode in adj_list[node]:
                    if visited[adjnode] == 0:
                        visited[adjnode] = 1
                        queue.append((adjnode, node))
                    else:
                        if adjnode != parent:
                            return True
        return False


obj = solution()
print(obj.iscycle(4, edeges))
# TC=O(2n+2*e)   E=no.of edges
# SC=O(2n)
