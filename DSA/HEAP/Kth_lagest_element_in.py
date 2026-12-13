# 1. give kth largest element from heap
# import heapq


# def find(nums, k):
#     ans = []
#     n = len(nums)
#     for i in range(k):
#         heapq.heappush(ans, nums[i])

#     for i in range(k, n):
#         if nums[i] > ans[0]:
#             heapq.heappop(ans)
#             heapq.heappush(ans, nums[i])
#     return ans[0]


# import random

# arr = random.sample(range(1, 100), 10)
# print(arr)
# x = find(arr, 4)
# print(x)


# # TC=O(nlog2(k))  # imp
# # SC=O(k)

# 2. give kth largest element from heap
# logic-> use quick and partition algorith (new algo)


import random


class Solution:

    def findKthLargest(self, nums, k):

        left = 0
        right = len(nums) - 1

        while True:

            pivotIndex = self.randomIndex(left, right)

            pivotIndex = self.partitionAndReturnIndex(nums, pivotIndex, left, right)

            if pivotIndex == k - 1:
                return nums[pivotIndex]

            elif pivotIndex > k - 1:
                right = pivotIndex - 1

            else:
                left = pivotIndex + 1

    def randomIndex(self, left, right):

        return random.randint(left, right)

    def partitionAndReturnIndex(self, nums, pivotIndex, left, right):

        pivot = nums[pivotIndex]

        # Move pivot to the beginning
        nums[left], nums[pivotIndex] = nums[pivotIndex], nums[left]

        index = left + 1

        # Put elements greater than pivot on the left
        for i in range(left + 1, right + 1):

            if nums[i] > pivot:

                nums[index], nums[i] = nums[i], nums[index]

                index += 1

        # Put pivot at its correct position
        nums[left], nums[index - 1] = nums[index - 1], nums[left]

        return index - 1


# Function call
arr = [3, 2, 1, 5, 6, 4]

k = 3

obj = Solution()

print(obj.findKthLargest(arr, k))
# # TC=O(n)  # imp
# # SC=O(1)
