# 1. 3 sum proble
# ans should be unique
# no repetion
#


# TC=O(n*3)   # complicated
# SC=O(ans)


# 2. 3 sum proble   (difficult)
# ans should be unique
# no repetion
# arr = [-1, 0, 1, 2, -1, -4]
# n = len(arr)
# myset = set()
# result = set()
# for i in range(n):
#     for j in range(i + 1, n):

#         third = -(arr[i] + arr[j])
#         if third in myset and :
#             temp = [arr[i], arr[j], third]
#             temp.sort()
#             result.add(tuple(temp))
#         myset.add(arr[j])
# for ans in result:
#     print([ans])
# TC=O(n*2)
# SC=O(ans n)

# from leet code
nums = [-1, 0, 1, 2, -1, -4]


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                rem = 0 - nums[i] - nums[j]
                for ind in range(j + 1, n):
                    if nums[ind] == rem:
                        e = [nums[i], nums[j], rem]
                        e.sort()
                        if e not in res:
                            res.append(e)
        return res


# 3. 3 sum proble
# ans should be unique
# no repetion
nums = [-1, 0, 1, 2, -1, -4]


def sum(nums):
    res = []
    nums.sort()

    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        j = i + 1
        k = len(nums) - 1

        while j < k:
            total = nums[i] + nums[j] + nums[k]

            if total > 0:
                k -= 1
            elif total < 0:
                j += 1
            else:
                res.append([nums[i], nums[j], nums[k]])
                j += 1

                while nums[j] == nums[j - 1] and j < k:
                    j += 1

    return res


print(sum(nums))
