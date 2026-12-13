# give shortest distance for every node to each node in graph


class Solution:
    def floydWarshall(self, dist):
        n = len(dist)
        INF = 10**8

        for via in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][via] != INF and dist[via][j] != INF:
                        dist[i][j] = min(dist[i][j], dist[i][via] + dist[via][j])
        return dist


# Function call with example
dist = [[0, 5, 10], [INF := 10**8, 0, 3], [2, INF, 0]]

obj = Solution()
ans = obj.floydWarshall(dist)

print(ans)

# TC=O(n**3) E=no.of edges   IMP
# SC=O(n**2)     n==v
