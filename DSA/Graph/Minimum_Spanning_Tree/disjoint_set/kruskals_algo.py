# kruskal algo==> use to find MST
# 1. sort the edges by weight
# 2. apply disjoint set using union with rank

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

        # already in same component
        if pu == pv:
            return False

        # smaller rank -> larger rank
        if rank[pu] < rank[pv]:
            parent[pu] = pv

        elif rank[pu] > rank[pv]:
            parent[pv] = pu

        else:
            parent[pv] = pu
            rank[pu] += 1

        return True

    def spanningTree(self, V: int, edges: List[List[int]]) -> int:

        # 1. Sort edges according to weight
        edges.sort(key=lambda x: x[2])

        # 2. Initially every node is its own parent
        parent = [i for i in range(V)]

        # 3. Initially rank is 0
        rank = [0] * V

        mst_weight = 0
        edges_taken = 0

        # 4. Process edges
        for u, v, w in edges:

            # If different components, include edge
            if self.union(u, v, parent, rank):
                mst_weight += w
                edges_taken += 1

            # MST has V-1 edges
            if edges_taken == V - 1:
                break

        return mst_weight


obj = Solution()

V = 3
edges = [[0, 1, 5], [1, 2, 3], [0, 2, 1]]

print(obj.spanningTree(V, edges))

# TC=O(n+e+e*4*alpa)     alph nearly equal to 1
# SC=O(2*n)
