# dynamic graph = checking at any node(time)

# union => 1. size = no. of disendent node( height at node)
#       => 2. size = no. of in the grap below node including node


# union (using size)

# union(u,v)
# 1. find ultimate parent(root node) of u,v as Pu and pv
# 2. find sizee of pu , pv
# 3. connect smaller size to larger size

# path compression = connecting to root node
# sudo code for  path compression

# def findparent(u):
#     if u==par[uu]:
#         return u
#     return p[u]=findparent(par[u])


# union (using size)


# # code for disjoint set using size


# class disjointset:
#     def __init__(self, n):
#         self.parent = [i for i in range(n + 1)]
#         self.size = [0] * (n + 1)

#     def find(self, x):
#         if x == self.parent[x]:
#             return x

#         self.parent[x] = self.find(self.parent[x])
#         return self.parent[x]

#     def union(self, u, v):
#         pu = self.find(u)
#         pv = self.find(v)

#         if pu == pv:
#             return

#         if self.parent[pu] < self.parent[pv]:
#             self.parent[pu] = pv

#         elif self.parent[pu] > self.parent[pv]:
#             self.parent[pv] = pu
#         else:
#             self.parent[pv] = pu
#             self.size[pu] += 1


# ds = disjointset(7)
# ds.union(1, 2)
# ds.union(2, 3)
# ds.union(4, 5)
# ds.union(6, 7)
# ds.union(5, 6)
# ds.union(3, 7)

# component1 = ds.find(1)
# component2 = ds.find(7)
# if component1 == component2:
#     print("are in same component")
# else:
#     print("are in different component")

# TC=O(4*alpa)     alph nearly equal to 1
# SC=O(2*n)

# code for disjoint set using size


class disjointset:
    def __init__(self, n):
        self.parent = [i for i in range(n + 1)]
        self.size = [1] * (n + 1)

    def find(self, x):
        if x == self.parent[x]:
            return x

        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return

        if self.parent[pu] < self.parent[pv]:
            self.parent[pu] = pv
            self.size[pv] += self.size[pu]

        elif self.parent[pu] > self.parent[pv]:
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]
        else:
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]


ds = disjointset(7)
ds.union(1, 2)
ds.union(2, 3)
ds.union(4, 5)
ds.union(6, 7)
ds.union(5, 6)
ds.union(3, 7)

component1 = ds.find(1)
component2 = ds.find(7)
print(ds.size)
if component1 == component2:
    print("are in same component")
else:
    print("are in different component")

# TC=O(4*alpa)     alph nearly equal to 1
# SC=O(2*n)
