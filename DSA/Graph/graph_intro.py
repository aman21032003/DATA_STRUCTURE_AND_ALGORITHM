#   Graph

# terminology

# vertev(node)

# edge

# path=contains node(vertex)  where all nodes are reacheble it should caintain unique node

# degree of a node=no. of edge is connected to anode
# sum of degrees of all nodes =2*(total edges)
# indegree=edge coming toward node
# outdegree=edge going  away from node

# degreeof graph=heghest degree of a node present in the graph

# weight=some value is assign to edges
# if not assign consider 1 for all edges

# connected component=  two or more graph is not connected thay can be a single graph
# and all disconnected part(graph )is known as componnent
# visited list is used to travers all componnent

# type

# 1. undirected graph

# 2. directed graph(can be birected)

# 3. cycle graph=  if a path starting to a node and ending to anode
#  means graph cntain a cycle and minimum one cycle in graph then its a cyclic graph
# it can be directed or undirected


# input from question is given

# 1. n=no. of vertex
# 2. e=no. of edges
# 3. next m lines= connection between vertexes


# Graph representation
# 1. matrix represented
# for every edge in between nodes marked as 1 in matrix else mark 0
# for weighted graph add weight instead of 1

# manly use when edges are more
# code

# 1 base index graph
# n = 5
# m = 5
# edges = [[1, 2], [2, 4], [3, 4], [1, 3], [3, 5], [5, 4]]
# matrix = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

# for u, v in edges:
#     matrix[u][v] = 1
#     matrix[v][u] = 1 # remove this if its a directed graph

# print(matrix)
# requers more space


# 2.  adjancy list base representation
# for weighted graph add a list [connection, wweight]

# 1 base index graph
# code
# n = 5
# m = 6
# edges = [[1, 2], [2, 4], [3, 4], [1, 3], [3, 5], [5, 4]]

# lst = [[] for _ in range(n + 1)]

# for u, v in edges:
#     lst[u].append(v)
#     lst[v].append(u)

# print(lst)


# 2. dictanory base representation

# 1 base index graph
# code
# n = 5
# m = 6
# edges = [[1, 2], [2, 4], [3, 4], [1, 3], [3, 5], [5, 4]]
# my_dict = {}

# for i in range(1, n + 1):
#     my_dict[i] = []

# for u, v in edges:
#     my_dict[u].append(v)
#     my_dict[v].append(u)

# print(my_dict)
