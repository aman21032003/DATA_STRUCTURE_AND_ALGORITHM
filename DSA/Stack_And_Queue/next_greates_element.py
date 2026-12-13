# # 1.  write the  just next greatest element at the position of each

# nums = [19, 4, 2, 11, 6, 5, 3, 10]
# ans = [-1] * len(nums)

# for i in range(0, len(nums)):
#     for j in range(i + 1, len(nums)):
#         if nums[i] < nums[j]:
#             ans[i] = nums[j]
#             break

# print(ans)
# # # TC=O(n**2)
# # # SC=O(1) not incuding ans space

#  2.  write the  just next greatest element at the position of each( using monotonic stack)

nums = [19, 4, 2, 11, 6, 5, 3, 10]
n = len(nums)
ans = [-1] * n
stack = []
for i in range(n - 1, -1, -1):
    while len(stack) != 0 and stack[-1] <= nums[i]:
        stack.pop()
    if len(stack) != 0:
        ans[i] = stack[-1]
    stack.append(nums[i])
print(ans)
# # TC=O(2n)
# # SC=O(n)
