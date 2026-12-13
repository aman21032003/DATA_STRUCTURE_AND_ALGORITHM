# BT                 ->  at most 2 child
# complete BT        ->  exact 2 child ecapt leaf node
# almost complete BT ->  1. all nodes shoul have 2 child exept last 2 level
#                        2. leaf node should start from extreme left


# Preority Queue
# 1. max PQ -> maximum no. is on top side
# 2. min PQ -> minimum no. is on top side


# Heap
# 1. max heap -> root node is maximum or = than its every child node
# 2. min heap -> root node is minimum or = than its every child node


# converting heap into list

# for every root node with index i  in list its
# left child index-> 2*i+1
# right child index-> 2*i+2
# parent index  of a node with index i -> floor of [(i-1)/2]   # floor= lower integer    , floor of [3/2]==1


# no. of internal node in

# 1. complete BT = total nodes - total leaf node

# 2. aimost complete BT   (n= total node)
# range of leaf node -> [ceil[n/2], n-1]
# range of internal node ->[0,n/2-1]
