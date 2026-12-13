# # 1. remove nth node from last of SLL
# # to remove a node just direct the link coming in the node  from previos node to its next node
# num = [5, 1, 2, 3, 4]


# # (creating new node
# class node:
#     def __init__(self, val):
#         self.val = val
#         self.next = None


# node1 = node(num[0])
# node2 = node(num[1])
# node3 = node(num[2])
# node4 = node(num[3])
# node5 = node(num[4])

# head = node1
# node1.next = node2
# node2.next = node3
# node3.next = node4
# node4.next = node5
# node5.next = None  # it create a cycle # )

# n = int(input("inter the position"))
# length = 0
# temp = head
# while temp is not None:
#     length += 1
#     temp = temp.next
# if length == n:
#     head = head.next
#     print(head.val)
# elif length < n or n < 0:
#     print("invalid position")
# else:
#     stop_position = length - n - 1
#     temp = head
#     count = 0
#     while count < stop_position:
#         temp = temp.next
#         count += 1
#     temp.next = temp.next.next
# # Print list
# if n <= length and n > 0:
#     temp = head

#     while temp is not None:
#         print(temp.val, end=" -> ")
#         temp = temp.next
#     print("None")
# # TC=O(2*n)
# # SC=O(1)


# 2. remove nth node from last of SLL  (optimal)
# to remove a node just direct the link coming in the node  from previos node to its next node
# slow and fast put fast nth place forwaod to get pre node of nth node
num = [5, 1, 2, 3, 4]


# (creating new node
class node:
    def __init__(self, val):
        self.val = val
        self.next = None


node1 = node(num[0])
node2 = node(num[1])
node3 = node(num[2])
node4 = node(num[3])
node5 = node(num[4])

head = node1
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
node5.next = None  # it create a cycle # )


n = int(input("enter the position"))
slow = head
fast = head
for _ in range(n):
    if fast is None:
        print("invalid input")
    fast = fast.next
if fast == None:
    head = head.next
    print(head.val)
else:
    while fast.next is not None:
        slow = slow.next
        fast = fast.next
slow.next = slow.next.next


temp = head

while temp is not None:
    print(temp.val, end=" -> ")
    temp = temp.next

print("None")
# # TC=O(n)
# # SC=O(1)
