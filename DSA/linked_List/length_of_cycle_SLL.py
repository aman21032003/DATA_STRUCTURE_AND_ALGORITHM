# # finding the length of cycle in SLL
# # when slow and fast meet if we count from start its gives the length of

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
node5.next = node2  # it create a cycle # )


temp = head
my_set = set()
f = 1
c = 0
while temp is not None:
    if temp in my_set:  # O(1)
        print("cycle is present")
        f = 0

        break
    c += 1

    my_set.add(temp)
    temp = temp.next
k = 0
temp1 = head
while temp1 != temp:
    k += 1
    temp1 = temp1.next
if f == 1:
    c = 0
    k = 0
    print("cycle is not prsent")
    print("length of cycle is", c - k)


if temp is not None:
    print("length of cycle is", c - k)

# # TC=O(n)
# # SC=O(n)


# 2. checking is there is cycle in SLL or not if yes returning the lenght of cycle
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
node5.next = node2  # it create a cycle # )

slow = head
fast = head
f = 1
c = 0
while fast is not None and fast.next is not None:
    slow = slow.next
    fast = fast.next.next
    if fast is not None and fast.next is not None:
        c += 1
    else:
        c = 0

    if slow == fast:
        print("cycle is present")
        f = 0
        break
if f == 1:
    print("cycle is not present")
print("length of cycle is", c)
# # TC=O(n)
# # SC=O(1)
