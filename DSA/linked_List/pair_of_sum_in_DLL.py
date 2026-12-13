# # 1. find pair of node having sum equal to key sum in sorted and unique DLL
# # makin list into DLL
# num = [1, 2, 3, 4, 5]


# # (# creating a new node in DLL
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


# temp1 = head
# temp2 = head.next
# total = int(input("enter the sum "))
# list = []
# while temp1 and temp1.val < total:
#     while temp2 and temp2.val < total:
#         if temp1.val + temp2.val == total:
#             list.append([temp1.val, temp2.val])
#         temp2 = temp2.next
#     temp1 = temp1.next
#     temp2 = temp1.next
# print(list)
# # # TC=O(n*(n+1)/2)=O(n*2)
# # # SC=O(1)

# 2. find pair of node having sum equal to key sum in sorted and unique DLL( using set)
# makin list into DLL
# num = [1, 2, 3, 4, 5]


# # (# creating a new node in DLL
# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.next = None
#         self.pre = None


# #  direct assigning node (creating DLL directly)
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

# total = int(input("enter the sum "))
# my_set = set()
# temp = head
# list = []
# while temp:
#     rem = total - temp.val
#     if rem in my_set:
#         list.append([temp.val, rem])
#     my_set.add(temp.val)
#     temp = temp.next
# print(list)
# # # TC=O(n)
# # # SC=O(n)

# 3. find pair of node having sum equal to key sum in sorted and unique DLL (optimal)
# makin list into DLL
num = [1, 2, 3, 4, 5]


# (# creating a new node in DLL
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

left = head
right = head
total = int(input("enter the sum  : "))
list = []
while right.next:
    right = right.next
while left and right and left.val < right.val:
    if left.val + right.val == total:
        list.append([left.val, right.val])
        left = left.next
        right = right.pre
    elif left.val + right.val < total:
        left = left.next
    else:
        right = right.pre
print(list)
# # # TC=O(2n)
# # # SC=O(1)
