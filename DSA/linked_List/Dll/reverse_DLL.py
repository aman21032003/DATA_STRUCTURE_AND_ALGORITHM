# # 1. reverse the DLL (using the trail(pre node))(done by me )
# # makin list into DLL
# num = [1, 2, 3, 4, 5]
# (# creating a new node in DLL
# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.next = None
#         self.pre = None


# # 1. direct assigning node (creating DLL directly)
# n1 = Node(num[0])
# n2 = Node(num[1])
# n3 = Node(num[2])
# n4 = Node(num[3])
# n5 = Node(num[4])

# head = n1
# n1.next = n2
# n2.next = n3
# n3.next = n4
# n4.next = n5
# n5.next = None
# n1.pre = None
# n2.pre = n1
# n3.pre = n2
# n4.pre = n3
# n5.pre = n4  #)end  start uy actual code


# curr = head
# while curr.next:
#     curr = curr.next
# head = curr
# temp = head

# while temp is not None:
#     print(temp.val, end=" -> ")
#     temp = temp.pre

# print("None")
# TC=O(n)
# SC=O(1)


# # 2. reverse the DLL (using stack by changing the data of nodes)

# (makin list into DLL
# num = [1, 2, 3, 4, 5]


# # creating a new node in DLL
# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.next = None
#         self.pre = None


# # 1. direct assigning node (creating DLL directly)
# n1 = Node(num[0])
# n2 = Node(num[1])
# n3 = Node(num[2])
# n4 = Node(num[3])
# n5 = Node(num[4])

# head = n1
# n1.next = n2
# n2.next = n3
# n3.next = n4
# n4.next = n5
# n5.next = None
# n1.pre = None
# n2.pre = n1
# n3.pre = n2
# n4.pre = n3
# n5.pre = n4  # )end  start uy actual code

# temp = head
# stack = []
# while temp is not None:
#     stack.append(temp.val)
#     temp = temp.next
# temp = head
# while temp is not None:
#     e = stack.pop()
#     temp.val = e
#     temp = temp.next
# temp = head

# while temp is not None:
#     print(temp.val, end=" -> ")
#     temp = temp.next

# print("None")
# # TC=O(n)
# # SC=O(n)

# # 3. reverse the DLL (changing links)(optimal)

# (makin list into DLL
num = [1, 2, 3, 4, 5]


# creating a new node in DLL
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.pre = None


# 1. direct assigning node (creating DLL directly)
n1 = Node(num[0])
n2 = Node(num[1])
n3 = Node(num[2])
n4 = Node(num[3])
n5 = Node(num[4])

head = n1
n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5
n5.next = None
n1.pre = None
n2.pre = n1
n3.pre = n2
n4.pre = n3
n5.pre = n4  # )end  start uy actual code

if head.next is None:
    print(head.val)
curr = head
pre = None
while curr:
    front = curr.next
    curr.next = pre
    curr.pre = front
    pre = curr
    curr = front
head = pre
temp = head
while temp is not None:
    print(temp.val, end=" -> ")
    temp = temp.next

print("None")
# # TC=O(n)
# # SC=O(1)
