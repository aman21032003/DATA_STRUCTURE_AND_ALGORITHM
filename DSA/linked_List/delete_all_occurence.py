# 1. delete all occurence of key in DLL (optimal)
# makin list into DLL
num = [1, 2, 1, 2, 2]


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

key = int(input("enter the key to delete from DLL "))

temp = head
while temp is not None:
    if temp.pre is None and temp.val == key:  # if key is head
        head = temp.next
        if head:
            head.pre = None
    elif temp.next is None and temp.val == key:  # if key is last
        temp.pre.next = None
    elif temp.val == key:
        temp.pre.next = temp.next
        temp.next.pre = temp.pre

    temp = temp.next


temp = head
while temp is not None:
    print(temp.val, end=" -> ")
    temp = temp.next

print("None")
# # TC=O(n)
# # SC=O(1)
