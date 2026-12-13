num = [5, 10, 27, 3, 99]


# creating new node
class node:
    def __init__(self, val):
        self.val = val
        self.next = None


class singlylinklist:
    def __init__(self):
        self.head = node1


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

print(head)
print(node1)
print(node1.val)
print(node2.val)
print(node3.val)
print(node4.val)
print(node5.val)
