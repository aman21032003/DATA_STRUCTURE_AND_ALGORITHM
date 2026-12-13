# You are given an integer array prices where prices[i] is the price of a given stock on the ith day.
# On each day, you may decide to buy and/or sell the stock.
#  You can only hold at most one share of the stock at any time.
#  However, you can sell and buy the stock multiple times on the same day,
# ensuring you never hold more than one share of the stock.
# Find and return the maximum profit you can achieve.
# Example 1:

# Input: prices = [7,1,5,3,6,4]
# Output: 7
# Explanation: Buy on day 2 (price = 1) and sell on day 3 (price = 5), profit = 5-1 = 4.
# Then buy on day 4 (price = 3) and sell on day 5 (price = 6), profit = 6-3 = 3.
# Total profit is 4 + 3 = 7


# # # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# # # 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# # # 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 3.1.  create base case
# 3.2.  adjust index of dp
# 3.3.  copy recursion
# # # 4. tabulation(space-optimization) TC=O(n)  SC=O(1)
# # # 5. tabulation(more-space-optimization) TC=O(n*w)  SC=O(w)

# # # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# prices = [7, 1, 5, 3, 6, 4]
# n = len(prices)

# def func(index, buy, prices):
#     if index == n:
#         return 0
#     if buy == 1:
#         buy = -prices[index] + func(index + 1, 0, prices)
#         not_buy = func(index + 1, 1, prices)
#         profit = max(buy, not_buy)
#     else:
#         sell = prices[index] + func(index + 1, 1, prices)
#         not_sell = func(index + 1, 0, prices)
#         profit = max(sell, not_sell)
#     return profit


# print(func(0, 1, prices))


# # 2. memoization TC=O(2*n)  SC=O(2*n+n)    (top down approach)


# prices = [7, 1, 5, 3, 6, 4]
# n = len(prices)


# def func(index, buy, prices):
#     if index == n:
#         return 0
#     if dp[index][buy] != -1:
#         return dp[index][buy]

#     if buy == 1:
#         buy_stock = -prices[index] + func(index + 1, 0, prices)
#         not_buy = func(index + 1, 1, prices)
#         profit = max(buy_stock, not_buy)
#     else:
#         sell = prices[index] + func(index + 1, 1, prices)
#         not_sell = func(index + 1, 0, prices)
#         profit = max(sell, not_sell)
#     dp[index][buy] = profit
#     return profit


# dp = [[-1, -1] for i in range(n)]

# print(func(0, 1, prices))

# # # # 3. tabulation  TC=O(2*n)  SC=O(2*n)      (bottom up approach)

# prices = [7, 1, 5, 3, 6, 4]
# n = len(prices)


# dp = [[-1, -1] for i in range(n + 1)]  # n+1 for last index to get base condition


# def func(index, buy, prices):
#     dp[n][0] = 0
#     dp[n][1] = 0
#     for index in range(n - 1, -1, -1):
#         for buy in range(0, 2):
#             if buy == 1:
#                 buy_stock = -prices[index] + dp[index + 1][0]
#                 not_buy = dp[index + 1][1]
#                 profit = max(buy_stock, not_buy)
#             else:
#                 sell = prices[index] + dp[index + 1][1]
#                 not_sell = dp[index + 1][0]
#                 profit = max(sell, not_sell)
#             dp[index][buy] = profit
#     return dp[0][1]


# print(func(0, 1, prices))

# 4. tabulation(space-optimization) TC=O(2*n)  SC=O(1)


prices = [7, 1, 5, 3, 6, 4]
n = len(prices)


def func(index, buy, prices):

    ahead = [0, 0]
    for index in range(n - 1, -1, -1):
        curr = [-1, -1]
        for buy in range(0, 2):
            if buy == 1:
                buy_stock = -prices[index] + ahead[0]
                not_buy = ahead[1]
                profit = max(buy_stock, not_buy)
            else:
                sell = prices[index] + ahead[1]
                not_sell = ahead[0]
                profit = max(sell, not_sell)
            curr[buy] = profit
        ahead = curr

    return ahead[1]


print(func(0, 1, prices))
