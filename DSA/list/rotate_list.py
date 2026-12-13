# rotate array by one place =shift all elemenet by position by one (using slising)
# nums = [5, -2, 3, 9, 0, 6, 10, 7]
# n = len(nums)
# nums[:] = nums[n - 1 : n] + nums[:7]
# # [:] used to stor the list in same address in memory
# print(nums)
# TC=O(n)
# SC=O(1)
# rotate array by "one" place =shift all elemenet by position by one (no slising)
# nums = [5, -2, 3, 9, 0, 6, 10, 7]
# n = len(nums)
# temp = nums[n - 1]
# for i in range(n - 2, -1, -1):
#     nums[i + 1] = nums[i]   #same nums get changed

# nums[0] = temp
# print(nums)
# TC=O(n)
# SC=O(1)
# rotate array by "k" place =shift all elemenet by position by k (no slising)
k = int(input("enter the input k for rotation times"))
nums = [5, -2, 3, 9, 0, 6, 10, 7]
n = len(nums)


def rotate(k):
    for i in range(k % n):
        temp = nums[n - 1]
        for i in range(n - 2, -1, -1):
            nums[i + 1] = nums[i]  # same nums get changed not new nums created

        nums[0] = temp
    return nums


print(rotate(k))
# TC=O(n)
# SC=O(1)
