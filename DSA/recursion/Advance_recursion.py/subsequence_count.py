# 1. count all the subsequences having sum = target (optimal)
# order should be followed
# a continous/non-continous sequence which follows the order
# if only continous==subarray
# subarray is subset of subsequence
# for n element subsequence is 2**n
# no negative value allowed
nums = [5, 9, 3, 4, 1]
target = 9


def solve(index, total):
    if total == target:
        return 1
    elif total > target:
        return 0
    if index >= len(nums):
        return 0
    sum = total + nums[index]
    peak = solve(index + 1, sum)
    sum = total
    not_peak = solve(index + 1, sum)
    return peak + not_peak


print(solve(0, 0))

# # TC=O(2**n)
# # SC=O(n)
