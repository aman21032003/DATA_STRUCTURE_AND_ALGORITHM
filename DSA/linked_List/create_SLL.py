# create singly link list


# creating new node
class node:
    def __init__(self, val):
        self.val = val
        self.next = None


# creating singly link list
class singlylinklist:
    def __init__(self):
        self.head = None

    # creating append function
    def append(self, val):
        new_node = node(val)
        if self.head == None:
            self.head = new_node
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.next = new_node

    # TC=O(n)
    # SC=O(1)
    def traverse(self):
        if self.head == None:
            print("link list is empty")
        else:
            curr = self.head
            while curr is not None:
                print(curr.val, end="->")
                curr = curr.next
            print("none")

    # TC=O(n)
    # SC=O(1)

    # inesrting val at position index
    def insert(self, val, pos):
        new_node = node(val)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            curr = self.head
            pre_node = None
            c = 0
            while curr is not None and c < pos:
                pre_node = curr
                curr = curr.next
                c += 1
            if c == pos:
                pre_node.next = new_node
                new_node.next = curr
            else:
                print("invalid position")

    # TC=O(n)
    # SC=O(1)

    # creating delete function
    def delete(self, val):
        temp = self.head
        if temp is None:
            print("link list is empty")
            return
        if temp.val == val:

            self.head = temp.next
            del temp
            return
        else:
            found = False
            pre = None

        while temp is not None:
            if temp.val == val:
                found = True
                break
            pre = temp
            temp = temp.next
        if found:
            pre.next = temp.next
            del temp
            return
        else:
            print("node is not in SLL")


# TC=O(n)
# SC=O(1)

sll = singlylinklist()
sll.append(10)
sll.append(20)
sll.append(30)
sll.append(40)
sll.append(50)
sll.traverse()
sll.delete(50)
sll.traverse()
sll.insert(100, 2)
sll.traverse()
