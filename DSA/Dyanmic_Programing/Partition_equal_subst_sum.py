# a nums array is given
# create two subset of array if both are containg addition of value are same return true else false
# if a subset total value is half of sets total value mean other subset have half same total value
# therefor find a subset with total value= half of sets total value
nums = [1, 5, 11, 5]


def func(nums):
    n = len(nums)
    target = sum(nums)
    if target % 2 == 1:
        return False
    k = target // 2
    prev = [False for i in range(k + 1)]
    prev[0] <= k
    if nums[0] <= k:
        prev[nums[0]] = True

    for index in range(1, n):
        curr = [False for i in range(k + 1)]
        for target in range(k + 1):
            if nums[index] > target:
                pick = False
            else:
                pick = prev[target - nums[index]]
            not_pick = prev[target]
            curr[target] = pick or not_pick
        prev = curr
    if prev[k] == True:
        return True


print(func(nums))
