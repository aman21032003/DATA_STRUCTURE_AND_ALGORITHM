# count all component 1 component= 1 city

from typing import List


class Solution:

    def find(self, node, parent):
        # Path compression
        if node == parent[node]:
            return node

        parent[node] = self.find(parent[node], parent)
        return parent[node]

    def union(self, u, v, parent, rank):

        pu = self.find(u, parent)
        pv = self.find(v, parent)

        # Already connected
        if pu == pv:
            return False

        # Union by rank
        if rank[pu] < rank[pv]:
            parent[pu] = pv

        elif rank[pu] > rank[pv]:
            parent[pv] = pu

        else:
            parent[pv] = pu
            rank[pu] += 1

        return True

    def numProvinces(self, isConnected: List[List[int]]) -> int:

        V = len(isConnected)

        parent = [i for i in range(V)]
        rank = [0] * V

        provinces = V

        for i in range(V):
            for j in range(i + 1, V):

                if isConnected[i][j] == 1:

                    if self.union(i, j, parent, rank):
                        provinces -= 1

        return provinces


obj = Solution()

isConnected = [[1, 1, 0], [1, 1, 0], [0, 0, 1]]

print(obj.numProvinces(isConnected))

# TC=O(n**2+4*alpa)     alph nearly equal to 1
# SC=O(2*n)
