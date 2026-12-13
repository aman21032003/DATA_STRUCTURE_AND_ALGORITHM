# in list nums numbers are given u can jump(go forward directly) less or equal to that number
# if u reach end return true else return false
nums = [
    3,
    2,
    1,
    4,
    0,
    2,
    1,
    5,
]  # for first elment 3 u can go index 1 2 3  directl but not 4
n = len(nums)
max_index = 0
for i in range(n):
    if i > max_index:
        print("false")
        break
    max_index = max(max_index, i + nums[i])
else:
    print("true")
    print(max_index)
# TC=(n)
# SC=(1)
