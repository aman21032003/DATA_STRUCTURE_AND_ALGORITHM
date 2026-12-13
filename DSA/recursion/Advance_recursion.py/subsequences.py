# print all the subsequences
# order should be followed
# a continous/non-continous sequence which follows the order
# if only continous==subarray
# subarray is subset of subsequence
# for n element subsequence is 2**n
nums = [5, 9, 7]
res = []
subset = []


def solve(index, subset):
    if index >= len(nums):
        res.append(subset.copy())
        return
    subset.append(nums[index])
    solve(index + 1, subset)
    subset.pop()
    solve(index + 1, subset)


solve(0, subset)
print(res)
# TC=O(2**n)
# SC=O(n)
