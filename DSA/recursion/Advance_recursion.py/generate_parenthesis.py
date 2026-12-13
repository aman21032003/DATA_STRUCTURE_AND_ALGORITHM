# generate all the possible combination of paranthesis of len n in orde )(,(() this is not allowed
# ((())),(()()) allowed
n = 3
brackets = [""] * (n * 2)

result = []


def solve(index, total, brackets, result):
    if index >= len(brackets):
        if total == 0:
            result.append("".join(brackets))
        return
    if total > len(brackets) // 2:
        return
    elif total < 0:
        return
    brackets[index] = "("
    sum = total + 1
    solve(index + 1, sum, brackets, result)
    brackets[index] = ")"
    sum = total - 1
    solve(index + 1, sum, brackets, result)


result = []
solve(0, 0, brackets, result)
print(result)
# # TC=O(2**n)
# # SC=O(2*n)
