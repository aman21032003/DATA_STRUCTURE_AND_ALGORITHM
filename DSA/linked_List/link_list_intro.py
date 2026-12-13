# intriduction to link list
# list=>  stroes in continues manner
# link list=>  stroes in non continues manner
# every nod estores data and a next holder which stors address of next data


# singly link list ==>#data1 add data2 add data3 add data
class node:  # () just creating list to link list
    def __init__(self, val):
        self.val = val
        self.next = None


node1 = node(5)
node2 = node(10)
node3 = node(7)
node4 = node(8)
head = node1
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = None  # )

print(head)
print(node1)
print(node1.val)
print(node1.next)
print(node2)
print(node1.next.next.val)
print(node1.next.next.next.val)
print(node1.next.next.next.next)
