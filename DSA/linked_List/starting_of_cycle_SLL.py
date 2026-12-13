# # 1. checking is there is cycle in SLL or not if yes than returning starting node of cycle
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
# node5.next = node2  # it create a cycle # )


# temp = head
# my_set = set()
# f = 1
# while temp is not None:
#     if temp in my_set:  # O(1)
#         print(temp.val)
#         print("cycle is present")
#         f = 0
#         break

#     my_set.add(temp)
#     temp = temp.next
# if f == 1:
#     print("cycle is not prsent")
#     print("none")
# TC=O(n)
# SC=O(n)


# 2. checking is there is cycle in SLL or not if yes than return starting node of cycle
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
node5.next = node3  # it create a cycle # )

slow = head
fast = head
f = 1
while fast is not None and fast.next is not None:
    slow = slow.next
    fast = fast.next.next
    if slow == fast:
        print("cycle is present")
        f = 0
        slow = head

        while slow != fast:
            slow = slow.next
            fast = fast.next
        break
print(slow)
print(slow.val)

if f == 1:
    print("cycle is not present")
# # TC=O(n)
# # SC=O(1)
