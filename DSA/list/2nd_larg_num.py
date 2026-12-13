# #  1.find secound largest number
# nums = [55, 32, 97, 97, -55, 45, 32, 88, 21]
# n = len(nums)
# max = nums[0]
# sec_max = nums[0]
# for i in range(n):
#     if max < nums[i]:
#         max = nums[i]

# for i in range(n):
#     if sec_max < max:
#         if sec_max < nums[i] and nums[i] != max:
#             sec_max = nums[i]
# print(sec_max)
# TC=O(n)
# SC=O(1)

# 2. mentosh jindgi
# nums = [55, 32, 97, -55, 45, 32, 88, 21]
# n = len(nums)
# nums.sort()
# for i in range(len(nums) - 2, -1, -1):  # to handle duplicate max values
#     if nums[i] != max:
#         print("Second largest:", nums[i])
#         break
# TC=O(nlogn)
# SC=O(1)

# 3. optimal solution
nums = [55, 32, 97, 97, -55, 45, 32, 88, 21]
n = len(nums)
max = nums[0]
sec_max = nums[0]
for i in range(n):
    if nums[i] > max:
        max, sec_max = nums[i], max
    if nums[i] < max and nums[i] > sec_max:
        sec_max = nums[i]
print(sec_max)
# TC=O(n)    #optimal smile please
# SC=O(1)
