# a stair is marked from 0 to n
# a person can climeb 1 or 2 stair at a time  find no. of ways to reach at stair n
# logic-> no. of ways to reach a stair =addition of ways of previous two stairs


def func(index):
    if index == 1 or index == 0:
        return 1
    return func(index - 1) + func(index - 2)


print(func(5))
#  all can be performed
# 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 4. tabulation(space-optimization) TC=O(n)  SC=O(1)
