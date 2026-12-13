# check array is soted or not (my code lenthy code ha ha )
# nums = [1, 2, 3, 4, 5, 5, 6, 7, 86, 190]
# n = len(nums)
# for i in range(n ):
#     if i == n-1 :
#         print("sorted")
#         break

#     if nums[i] <= nums[i + 1]:
#         pass
#     else:
#         print("not sorted array")
#         break
# TC=O(n)
# SC=O(1)
# check array is soted or not (my code lenthy code ha ha )
nums = [1, 2, 3, 4, 5, 5, 6, 10, 86, 190]
n = len(nums)
for i in range(n - 1):
    if nums[i] > nums[i + 1]:
        print("not sorted")
        break
else:  # if for loop stop by break than else part not excuted
    print("sorted")
# TC=O(n)
# SC=O(1)
