# 1. rearrange element of array by their sign
# give pattern like + - + -  (positive negative ...)
# order should me maitained
# nums = [5, 10, -3, -1, -10, 6]
# n = len(nums)
# ne_list = []
# po_list = []
# list = []
# for i in range(n):
#     if nums[i] < 0:
#         ne_list.append(nums[i])
#     else:
#         po_list.append(nums[i])
# m = len(po_list)
# for i in range(m):
#     list.append(po_list[i])  # list[2*i]=po_list[i]
#     list.append(ne_list[i])  # list[(2*i)+1]=ne_list[i]
print(list)
# TC=O(n)
# SC=O(n)
# 2. rearrange element of array by their sign (optimal)
# give pattern like + - + -  (positive negative ...)
# order should me maitained
nums = [5, 10, -3, -1, -10, 6]
n = len(nums)
res = [0] * n  # takes time O(n) and takes space O(n) ignore it5

po_index = 0
neg_index = 1
for i in range(n):
    if nums[i] >= 0:
        res[po_index] = nums[i]
        po_index += 2
    else:
        res[neg_index] = nums[i]
        neg_index += 2
print(res)
# TC=O(n)
# SC=O(1)
