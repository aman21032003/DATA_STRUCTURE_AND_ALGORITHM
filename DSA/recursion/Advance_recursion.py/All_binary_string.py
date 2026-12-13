# genrate all posible binary string of n bits which dont have two consecative 1
# order should be maintain 000 001 010 (011 not allowed) 100 101 like this
class solution:
    def solve(self, index, flag, numbers, result):
        if index >= len(numbers):
            result.append("".join(numbers))
            return
        numbers[index] = "0"
        self.solve(index + 1, True, numbers, result)
        if flag == True:
            numbers[index] = "1"
            self.solve(index + 1, False, numbers, result)
            numbers[index] = "0"


def generatebinarystring(n):
    numbers = ["0"] * n
    result = []
    obj = solution()
    obj.solve(0, True, numbers, result)
    return result


print(generatebinarystring(3))

# # TC=O(2**n)
# # SC=O(n)
