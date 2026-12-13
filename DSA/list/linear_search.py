# find a number in a list return its index
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
n = len(nums)
target = int(input("enter the number to find "))
for i in range(n):
    if nums[i] == target:
        print(" number is  in list at index", i)
        break
else:
    print("number is not in list")
# TC=O(n)
# SC=O(1)
