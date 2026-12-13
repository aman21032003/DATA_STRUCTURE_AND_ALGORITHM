# if posiitive and negative collide(comes together) then smaller one get removed
nums = [4, 7, 1, 1, 2, -3, -7, 17, 15, -16]
stack = []
n = len(nums)
for ch in nums:
    if ch > 0:
        stack.append(ch)
    else:
        while len(stack) != 0 and stack[-1] > 0 and stack[-1] < abs(ch):
            stack.pop()

        if len(stack) != 0 and stack[-1] == abs(ch):
            stack.pop()

        elif len(stack) == 0 or stack[-1] < 0:
            stack.append(ch)

print(stack)
# TC=O(2n)
# SC=O(n)
