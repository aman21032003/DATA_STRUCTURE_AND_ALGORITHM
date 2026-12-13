# implement queue from list
# queue works on FIFO=(first in first out) ( in and out from two different side)
# persorm enqueue, dequeue,size,front (first),rear(last),is_empty
# <- [out side                in side ] <-
class queue:
    def __init__(self):
        self.item = []

    def is_empty(self):
        return len(self.item) == 0

    def enqueue(self, item):
        self.item.append(item)
        return

    def dequeue(self):  # O(n)
        if len(self.item) == 0:
            return "queue is empty"
        x = self.item.pop()
        return x

    def front(self):
        if len(self.item) == 0:
            return "queue is empty"
        return self.item[0]

    def rear(self):
        if len(self.item) == 0:
            return "queue is empty"
        return self.item[-1]

    def size(self):
        return len(self.item)


queue = queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print(queue.item)
print(queue.dequeue())
print(queue.item)
print(queue.size())
print(queue.is_empty())
print(queue.front())
print(queue.rear())
# # TC=O(n)
# # SC=O(1)
