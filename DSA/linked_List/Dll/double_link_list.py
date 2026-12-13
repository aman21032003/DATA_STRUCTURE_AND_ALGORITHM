# intro to doubly link list
# none<=node1<=>node2<=> node3<=>node4=>none
# head=node1
# node= (pre_add) <=[data ]=> (Post_add)
# data= int, floar,string,list,set,dict,tuple


# creating a new node in DLL
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.pre = None


# 1. direct assigning node (creating DLL directly)
# n1 = Node(1)
# n2 = Node(2)
# n3 = Node(3)
# n4 = Node(4)
# n5 = Node(5)
# head = n1
# n1.next = n2
# n2.next = n3
# n3.next = n4
# n4.next = n5
# n5.next = None
# n1.pre = None
# n2.pre = n1
# n3.pre = n2
# n4.pre = n3
# n5.pre = n4


# 2. creating Dll using function
# creating Double link list
class Doublelinklist:
    def __init__(self):
        self.head = None

    # 1. insert at head
    def insert_at_head(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.pre = new_node
            self.head = new_node
        # TC=O(1)
        # SC=O(1)

    # creating append function
    def append(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
            new_node.pre = current
        # TC=O(n)
        # SC=O(1)

    # insert at a position
    def insert_at(self, val, position):
        new_node = Node(val)
        if position == 0:
            self.insert_at_head(val)
            return
        current = self.head
        count = 0
        while current and count < position - 1:
            current = current.next
            count += 1
        if current is None:
            print("invalid input")
            return
        new_node.next = current.next
        new_node.pre = current
        if current.next:
            current.next.pre = new_node
        current.next = new_node
        # TC=O(n)
        # SC=O(1)

    # traverse
    def traverse(self):
        curr = self.head
        while curr is not None:
            print(curr.val, end="->")
            curr = curr.next
        print("none")
        # TC=O(n)
        # SC=O(1)

    # delete head
    def delete_head(self):
        if self.head == None:
            return
        curr = self.head
        self.head = curr.next
        curr.next.pre = None
        # TC=O(1)
        # SC=O(1)

    # delete last node
    def delete_last(self):
        if self.head is None:
            return
        elif self.head.next is None:
            self.head = None
        elif self.head.next.next is None:
            self.head.next = None
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.pre.next = None
        # TC=O(n)
        # SC=O(1)

    # dlete at p aosition
    def delete_at(self, position):

        # delete head
        if position == 0:
            curr = self.head

            if curr is None:
                return

            self.head = curr.next

            if self.head:
                self.head.pre = None

            return

        current = self.head
        count = 0

        # reach the node at given position
        while current and count < position:
            current = current.next
            count += 1

        if current is None:
            print("invalid position")
            return

        # connect previous node to next node
        current.pre.next = current.next

        # connect next node to previous node
        if current.next:
            current.next.pre = current.pre
        # TC=O(n)
        # SC=O(1)


dll = Doublelinklist()
dll.append(1)
dll.append(2)
dll.append(3)
dll.append(4)
dll.append(5)
# dll.insert_at(100, 3)
# dll.traverse()
# dll.delete_head()
# dll.traverse()
# dll.delete_last()
# dll.traverse()
dll.delete_at(4)
dll.traverse()
