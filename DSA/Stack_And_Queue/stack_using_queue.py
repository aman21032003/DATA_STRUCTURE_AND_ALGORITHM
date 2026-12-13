# class Deque  (its a class)
# double ended queue use doubly link list for implementation from this
#  enqueue is O(1)
#  dequeue is O(1)
# from collections import deque

# lst = deque([])
# lst.append(10)
# lst.append(20)
# lst.append(30)
# lst.appendleft(0)
# lst.append(1)
# print(lst)
# lst.pop()
# print(lst)
# lst.popleft()
# print(lst)

# implementind stack (LIFO) using queue(FIFO)
# [ stack ka in out (queue out)             queue in]

from collections import deque


class stackusingqueue:
    def __init__(self):
        self.queue = deque()

    def push(self, item):
        self.queue.append(item)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())
        return

    def pop(self):
        if len(self.queue) == 0:
            return "stack is empty"
        return self.queue.popleft()

    def peek(self):
        if len(self.queue) == 0:
            return "stack is empty"
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)


satqu = stackusingqueue()
satqu.push(10)
satqu.push(20)
satqu.push(30)
print(satqu.queue)
print(satqu.pop())

print(satqu.queue)
print(satqu.pop())
print(satqu.queue)
print(satqu.size())
# # TC=O(n)
# # SC=O(1)
