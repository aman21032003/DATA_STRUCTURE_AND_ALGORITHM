# 2. print true if the subsequences having sum = target  at least ones(optimal)
# order should be followed
# a continous/non-continous sequence which follows the order
# if only continous==subarray
# subarray is subset of subsequence
# for n element subsequence is 2**n
# no negative value allowed
nums = [5, 9, 3, 4, 1]
target = 9
res = []


def solve(index, total, subset):
    if total == target:
        res.append(subset.copy())
        return True
    elif total > target:
        return False
    if index >= len(nums):
        return False
    subset.append(nums[index])
    sum = total + nums[index]
    peak = solve(index + 1, sum, subset)
    if peak == True:
        return True
    e = subset.pop()
    sum = total
    not_peak = solve(index + 1, sum, subset)
    return not_peak


lst = []
print(solve(0, 0, lst))
# # TC=O(2**n)
# # SC=O(n)
