# removing duplicates from the sorted  DLL (optimal)
# makin list into DLL
num = [1, 2, 2, 3, 3]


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
temp = head
while temp.next:
    if temp.next.next == None and temp.val == temp.next.val:  # last
        temp.next = None

    elif temp.val == temp.next.val:
        temp.next = temp.next.next
        if temp.next:

            temp.next.pre = temp
    else:
        temp = temp.next

# to print DLL
temp = head
while temp is not None:
    print(temp.val, end=" -> ")
    temp = temp.next

print("None")
# # TC=O(n)
# # SC=O(1)
