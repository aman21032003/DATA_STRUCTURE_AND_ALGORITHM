# # 1. find the middle(position ) in a SLL
# # ef threre is even node return second middle
# # in leetcode SLLis not given only List and head is given
# num = [5, 10, 27, 3, 99]


# # creating new node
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
# node5.next = None

# n = 0
# temp = head
# while temp is not None:
#     n += 1
#     temp = temp.next
# temp = head
# for i in range(0, n // 2):
#     temp = temp.next
# print(temp.val)
# print(temp)
# TC=O(3n/2)=O(n)
# SC=O(1)


# 2. find the middle(position ) in a SLL   (optimal)
# ef threre is even node return second middle
# in leetcode SLLis not given only List and head is given
# tortoise - hare approach =
# slow runner=runnes 1 node at astep
# fast runner=runnes 2 node at astep
# therefore when fast runner reach at last node slow is at middel node

num = [5, 10, 27, 3, 99]


# creating new node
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
node5.next = None
slow = head
fast = head
while fast is not None and fast.next is not None:
    slow = slow.next
    fast = (fast.next).next
print(slow)
print(slow.val)
# TC=O(n/2)
# SC=O(1)
