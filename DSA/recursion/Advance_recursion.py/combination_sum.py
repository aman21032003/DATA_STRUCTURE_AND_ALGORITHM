# make combination of  distinct element from array such that sum=target can pick a element unlimited time
candidates = [2, 3, 6, 7]
target = 7


class solution:
    def solve(self, index, total, subset, nums, target, result):
        if total == target:
            result.append(subset.copy())
            return
        elif total > target:
            return
        if index >= len(nums):
            return
        sum = total + nums[index]
        subset.append(nums[index])
        self.solve(index, sum, subset, nums, target, result)
        sum = total
        subset.pop()
        self.solve(index + 1, sum, subset, nums, target, result)


def combinationsum(candidates: list[int], target: int) -> list[list[int]]:
    result = []
    obj = solution()
    obj.solve(0, 0, [], candidates, target, result)
    return result


print(combinationsum(candidates, target))
# # TC=O(2**t*k)  #t==no. of option  #k=no. of output
# # SC=O(t+k)
