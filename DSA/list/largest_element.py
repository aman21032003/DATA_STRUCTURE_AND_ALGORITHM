# largest element in list(array)
nums = [55, 32, -97, 3, 67, 5, 85, 65, -1000]
m = nums[0]
for i in range(len(nums)):
    if m < nums[i]:
        m = nums[i]
print(m)
# infinity=float("inf") # this gives infinity as a number to perform calculation
