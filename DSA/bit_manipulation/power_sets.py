# power set( print all subsets)
# elemet should be form left to right
nums = [1, 2, 3]
n = len(nums)
subsets = 1 << n
res = []
for num in range(0, subsets):
    lst = []
    for i in range(n):
        if num & (1 << i) != 0:
            lst.append(nums[i])
    res.append(lst)
print(res)
# TC=O(n*(2**n))
# SC=O(n*(2**n))
