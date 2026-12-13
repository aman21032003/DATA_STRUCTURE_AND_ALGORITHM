# use integers to get the sum =target and length of integers if fixed that is k
# dont use element more than one time
# output should be unique order not matter

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
n = len(nums)
k = 2
target = 8
res = []


def solve(last, total, subset):
    if total == target and len(subset) == k:
        res.append(subset.copy())
        return
    if total > target or len(subset) > k:
        return
    for i in range(last, 10):

        sum = total + i
        subset.append(i)
        solve(i + 1, sum, subset)
        subset.pop()


solve(1, 0, [])
print(res)

# TC=O((nck)*(k))    # where c==combination  # *k deu to copy
# sC=O(k)
