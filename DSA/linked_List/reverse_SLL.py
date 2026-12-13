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


curr = head
pre = None
while curr is not None:
    front = curr.next
    curr.next = pre
    pre = curr
    curr = front
head = pre
print(head.val)
# TC=O(n)
# SC=O(1)
