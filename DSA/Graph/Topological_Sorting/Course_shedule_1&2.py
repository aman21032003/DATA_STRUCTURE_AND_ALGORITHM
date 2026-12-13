# in a list a list of two subject(courses) int hat for second subject learning u hane to first learn subject 1
# accordind to ginen list can all subject learn (for that there is no cycle between subject)

p = prerequisites = [[1, 0], [0, 1]]  # it have a cycle
n = numcourses = 2

from collections import deque


class solution:
    def canfinish(self, n, p):
        adj_list = [[] for _ in range(n)]
        indegree = [0 for _ in range(n)]

        for u, w in p:
            adj_list[u].append(w)
            indegree[w] += 1

        que = deque()
        res = []

        for i in range(n):
            if indegree[i] == 0:
                que.append(i)

        while len(que) != 0:
            curr_node = que.popleft()
            res.append(curr_node)
            for adjnode in adj_list[curr_node]:
                indegree[adjnode] -= 1
                if indegree[adjnode] == 0:
                    que.append(adjnode)

        if len(res) == n:
            return False
        else:
            return True


obj = solution()
x = obj.canfinish(n, p)
print(x)

# TC=O(3n+e) E=no.of p
# SC=O(3n)   n==n
