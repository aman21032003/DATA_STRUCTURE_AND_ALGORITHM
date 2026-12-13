# implement stack using list / array  and perform 4 operation   (optimized)
# push() ,pop(),top(),size()
# stack is a data structure store any data
# stack work on LIFO (last in first out)
# input and output from one side
# list=[       in and out from last]


class stack:
    def __init__(self):
        self.item = []

    def is_empty(self):
        return len(self.item) == 0

    def push(self, item):
        self.item.append(item)
        return

    def pop(self):
        if len(self.item) == 0:
            return "stack is empty"

        x = self.item.pop()
        return x

    def top(self):
        if len(self.item) == 0:
            return "stack is empty"
        return self.item[-1]

    def size(self):
        return len(self.item)


stack = stack()
stack.push(10)
stack.push(20)
stack.push(30)
print(f"stack content={stack.item}")
print(f"poped item={stack.pop()}")
print(f"stack content={stack.item}")
print(f"top item={stack.top()}")
print(f"stack is empty ?={stack.is_empty()}")
# # TC=O(1)
# # SC=O(1)
