# remove edges from componnent and use them to connect component
# logic => edges requieres= total disconnected componnent -1
# if extra edges in compnnent > required edges then it can be connected else not connected


class Solution:
    def makeConnected(self, n, connections):

        # Initially every node is its own parent
        parent = [i for i in range(n)]

        # Rank of every node
        rank = [0] * n

        # Find ultimate parent
        def findParent(node):
            if node == parent[node]:
                return node

            # Path compression
            parent[node] = findParent(parent[node])
            return parent[node]

        # Union using rank
        def union(u, v):
            pu = findParent(u)
            pv = findParent(v)

            # Already connected -> extra cable
            if pu == pv:
                return False

            # Attach smaller rank to larger rank
            if rank[pu] < rank[pv]:
                parent[pu] = pv

            elif rank[pu] > rank[pv]:
                parent[pv] = pu

            else:
                parent[pv] = pu
                rank[pu] += 1

            return True

        extra = 0

        # Connect all given cables
        for u, v in connections:
            if not union(u, v):
                extra += 1

        # Count connected components
        components = 0

        for i in range(n):
            if findParent(i) == i:
                components += 1

        # Need components - 1 cables
        # Check if enough extra cables are available
        if extra >= components - 1:
            return True

        return False


n = 4
connections = [[0, 1], [0, 2], [1, 2]]

obj = Solution()
print(obj.makeConnected(n, connections))
# TC=O(e*n+4*alpa)     alph nearly equal to 1
# SC=O(2*n)
