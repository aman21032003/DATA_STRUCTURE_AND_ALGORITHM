#  1. first return all odd position node and then even position node in order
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
# temp = head
# list = []
# if head is None or head.next is None:
#     print(head)
# while temp and temp.next:
#     list.append(temp.val)
#     temp = temp.next.next
# # Add last odd node if present
# if temp:
#     list.append(temp.val)

# temp = head.next
# while temp and temp.next:
#     list.append(temp.val)
#     temp = temp.next.next
# if temp:
#     list.append(temp.val)
# temp = head
# index = 0
# n = len(list)
# while temp is not None and index < n:
#     temp.val = list[index]
#     index += 1
#     temp = temp.next

# print(node1.val)
# print(node2.val)
# print(node3.val)
# print(node4.val)
# print(node5.val)
# # TC=O(2*n)
# # SC=O(n)
# # 2. first return all odd position node and then even position node in order(optimal)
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

if head is None or head.next is None:
    print(head)
odd = head
even = head.next
even_head = even
while even is not None and even.next is not None:
    odd.next = odd.next.next
    odd = odd.next
    even.next = even.next.next
    even = even.next
odd.next = even_head

# Print linked list
temp = head

while temp is not None:
    print(temp.val, end=" -> ")
    temp = temp.next

print("None")
# # TC=O(n/2)
# # SC=O(1)
