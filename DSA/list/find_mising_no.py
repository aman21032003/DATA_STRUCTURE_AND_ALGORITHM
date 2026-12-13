# 1. find missing number from array
# nums = [1, 0, 3, 4, 5, 6, 7, 8, 9, 2]
# n = len(nums)
# for i in range(n + 1):
#     if i not in nums:
#         print(i)
# TC=O(n*2)
# SC=O(1)
# 2. find missing number from array (using dictionary)
# nums = [1, 0, 3, 4, 5, 6, 7, 8, 9, 2]
# n = len(nums)
# freq = {}
# for i in range(n + 1):
#     freq[i] = 0
# for num in nums:
#     if num in freq:
#         freq[num] += 1
# for key, value in freq.items():
#     if value == 0:
#         print(key)
# TC=O(3n)
# SC=O(n)   # deu to use of dictinory
# 3. find missing number from array (optimal)
nums = [1, 0, 3, 4, 5, 6, 7, 8, 9, 10]
n = len(nums)
sum = 0
total = n * (n + 1) / 2
for i in range(n):
    sum = sum + nums[i]  # O(n)
print(int(total - sum))
# TC=O(n)
# SC=O(1)
