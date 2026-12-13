# divide a set into 2 subset with difference D and and total sum of both set is equal to set sum return count
# s1>=s2#
# logic
# s2+s1=total
# s1-s2=d
# therefor s2=(total-d)//2

# # 4. tabulation(space-optimization) TC=O(n*target)  SC=O(2*target)  # not imp

nums = [5, 4, 9, 1, 3, 7, 2]

# Correct Base Case Initialization


def sumset(nums, target):
    n = len(nums)
    prev = [0 for i in range(target + 1)]
    if nums[0] == 0:
        prev[0] = 2
    else:
        prev[0] = 1
        if nums[0] <= target:
            prev[nums[0]] += 1

    for index in range(1, n):
        curr = [0 for i in range(target + 1)]
        for total in range(target + 1):
            if nums[index] > total:
                pick = 0
            else:
                pick = prev[total - nums[index]]
            not_pick = prev[total]
            curr[total] = pick + not_pick
        prev = curr
    return prev[target]


d = 3

total = sum(nums)


def count(nums, d):

    if (total - d) < 0 or (total - d) % 2 == 1:
        return 0
    return sumset(nums, (total - d) // 2)


print(count(nums, d))
