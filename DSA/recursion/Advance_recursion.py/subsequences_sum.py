# 1. print all the subsequences having sum = target
# order should be followed
# a continous/non-continous sequence which follows the order
# if only continous==subarray
# subarray is subset of subsequence
# for n element subsequence is 2**n
# no negative value allowed

# nums = [5, 9, 3, 4, 1]
# target = 9
# res = []
# subset = []


# def solve(index, subset):
#     if index >= len(nums):
#         if sum(subset) == target:
#             res.append(subset.copy())
#         return
#     subset.append(nums[index])
#     solve(index + 1, subset)
#     subset.pop()
#     solve(index + 1, subset)


# solve(0, subset)
# print(res)
# # TC=O(2**n)
# # SC=O(n)


# 2. print all the subsequences having sum = target (optimal)
# order should be followed
# a continous/non-continous sequence which follows the order
# if only continous==subarray
# subarray is subset of subsequence
# for n element subsequence is 2**n
# no negative value allowed
nums = [5, 9, 3, 4, 1]
target = 9
res = []
subset = []


def solve(index, total, subset):
    if total == target:
        res.append(subset.copy())
        return
    elif total > target:
        return
    if index >= len(nums):
        return
    subset.append(nums[index])
    sum = total + nums[index]
    solve(index + 1, sum, subset)
    e = subset.pop()
    sum = sum - e
    solve(index + 1, sum, subset)


lst = []
solve(0, 0, lst)
print(res)
# # TC=O(2**n)
# # SC=O(n)
