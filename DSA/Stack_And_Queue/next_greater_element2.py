#  1.  write the  just next greatest element at the position of each( using monotonic stack)
# if there is no  next greater element than check from to start to that element

nums = [
    19,
    4,
    2,
    11,
    6,
    5,
    3,
    10,
]  # +[19, 4, 2, 11, 6, 5, 3, 10] # addind imaginary same array
n = len(nums)
ans = [-1] * n
stack = []

for i in range(2 * n - 1, -1, -1):
    while len(stack) != 0 and stack[-1] <= nums[i % n]:
        stack.pop()

    if i < n:
        if len(stack) != 0:
            ans[i] = stack[-1]
    stack.append(nums[i % n])

print(ans)
# # # TC=O(4n)
# # # SC=O(n) not incuding ans space
