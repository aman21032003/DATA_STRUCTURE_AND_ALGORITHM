# implement queue by using 2 stacks


class queueusingstack:
    def __init__(self):
        self.st1 = []
        self.st2 = []

    def enqueue(self, x):
        while self.st1:
            self.st2.append(self.st1.pop())
        self.st1.append(x)
        while self.st2:
            self.st1.append(self.st2.pop())
        return

    def dequeue(self):
        if not self.st1:
            print("queue is empty")
            return
        top_element = self.st1.pop()
        return top_element

    def peek(self):
        if not self.st1:
            print("queue is empty")
            return
        return self.st1[-1]

    def is_empty(self):
        return not self.st1

    def size(self):
        return len(self.st1)


queue = queueusingstack()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print(queue.st1)
print(queue.dequeue())
print(queue.st1)
print(queue.size())
print(queue.is_empty())
# # TC=O(2*n)   n=st1 len
# # SC=O(1)
