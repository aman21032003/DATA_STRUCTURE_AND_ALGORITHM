# # implementing stack using doubly link list
# # Stack using Doubly Linked List


# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.pre = None
#         self.next = None


# class Stack:
#     def __init__(self):
#         self.top = None
#         self.count = 0

#     # Push
#     def push(self, val):
#         node = Node(val)

#         if self.top is None:
#             self.top = node

#         else:
#             node.pre = self.top
#             self.top.next = node
#             self.top = node

#         self.count += 1

#     # Pop
#     def pop(self):
#         if self.top is None:
#             print("Stack is empty")
#             return

#         node = self.top
#         self.top = node.pre

#         if self.top:
#             self.top.next = None

#         self.count -= 1

#         return node.val

#     # Peek
#     def peek(self):
#         if self.top is None:
#             print("Stack is empty")
#             return

#         return self.top.val

#     # Is Empty
#     def is_empty(self):
#         return self.top is None

#     # Size
#     def size(self):
#         return self.count

#     # Display
#     def display(self):
#         node = self.top

#         while node:
#             print(node.val, end=" ")
#             node = node.pre

#         print()


# # Main
# s = Stack()

# s.push(10)
# s.push(20)
# s.push(30)
# s.push(40)

# s.display()

# print("Top:", s.peek())

# print("Pop:", s.pop())

# s.display()

# print("Size:", s.size())

# print("Empty:", s.is_empty())


# 2. queue using DLL
# Queue using Doubly Linked List


class Node:
    def __init__(self, val):
        self.val = val
        self.pre = None
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    # Enqueue
    def enqueue(self, val):
        node = Node(val)

        if self.rear is None:
            self.front = node
            self.rear = node

        else:
            node.pre = self.rear
            self.rear.next = node
            self.rear = node

        self.count += 1

    # Dequeue
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return

        node = self.front
        self.front = node.next

        if self.front:
            self.front.pre = None
        else:
            self.rear = None

        self.count -= 1

        return node.val

    # Get front element
    def peek(self):
        if self.front is None:
            print("Queue is empty")
            return

        return self.front.val

    # Check empty
    def is_empty(self):
        return self.front is None

    # Size
    def size(self):
        return self.count

    # Display
    def display(self):
        node = self.front

        while node:
            print(node.val, end=" ")
            node = node.next

        print()


# Main
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)

print("Queue:")
q.display()

print("Front:", q.peek())

print("Dequeue:", q.dequeue())

print("Queue after dequeue:")
q.display()

print("Size:", q.size())


print("Empty:", q.is_empty())
