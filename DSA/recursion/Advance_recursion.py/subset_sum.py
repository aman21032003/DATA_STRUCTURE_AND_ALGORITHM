# give all subsets sum seprate in a list order not matter
nums = [5, 9, 3]
n = len(nums)
result = []


def solve(index, total):

    if index >= n:
        result.append(total)
        return
    sum = total + nums[index]
    solve(index + 1, sum)
    sum = total
    solve(index + 1, sum)


solve(0, 0)
print(result)
# # TC=O(2**n)
# # SC=O(n)
