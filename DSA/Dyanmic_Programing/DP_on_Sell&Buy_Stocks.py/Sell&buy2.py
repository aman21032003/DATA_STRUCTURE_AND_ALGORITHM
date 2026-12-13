# You are given an integer array prices where prices[i] is the price of a given stock on the ith day.
# On each day, you may decide to buy and/or sell the stock.
#  You can only hold at most one share of the stock at any time.
#  However, you can sell and buy the stock atmost 2 times on the same day,           @@ changes in question
# ensuring you never hold more than one share of the stock.
# Find and return the maximum profit you can achieve.
# Example 1:


# # # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)
# # # 2. memoization TC=O(n)  SC=O(n+n)    (top down approach)
# # # 3. tabulation  TC=O(n)  SC=O(n)      (bottom up approach)
# 3.1.  create base case
# 3.2.  adjust index of dp
# 3.3.  copy recursion
# # # 4. tabulation(space-optimization) TC=O(n)  SC=O(1)
# # # 5. tabulation(more-space-optimization) TC=O(n*w)  SC=O(w)

# # # 1. Recursion-> TC=O(2**n)  SC=O(n)   (top down approach)  gives TLE error

# prices = [3, 3, 5, 0, 0, 3, 1, 4]
# n = len(prices)


# def func(index, buy, prices, limit):
#     if index == n:
#         return 0
#     if limit <= 0:
#         return 0
#     if buy == 1:
#         buy = -prices[index] + func(index + 1, 0, prices, limit)
#         not_buy = func(index + 1, 1, prices, limit)
#         profit = max(buy, not_buy)
#     else:
#         sell = prices[index] + func(index + 1, 1, prices, limit - 1)
#         not_sell = func(index + 1, 0, prices, limit)
#         profit = max(sell, not_sell)
#     return profit


# print(func(0, 1, prices, 2))


# # # 2. memoization TC=O(3*2*n)  SC=O(3*2*n+n)    (top down approach)

prices = [3, 3, 5, 0, 0, 3, 1, 4]
n = len(prices)


def func(index, buy, prices, limit):
    if index == n:
        return 0
    if limit <= 0:
        return 0
    if dp[index][buy][limit] != -1:
        return dp[index][buy][limit]
    if buy == 1:
        buy_stock = -prices[index] + func(index + 1, 0, prices, limit)
        not_buy = func(index + 1, 1, prices, limit)
        profit = max(buy_stock, not_buy)
    else:
        sell = prices[index] + func(index + 1, 1, prices, limit - 1)
        not_sell = func(index + 1, 0, prices, limit)
        profit = max(sell, not_sell)
    dp[index][buy][limit] = profit
    return dp[index][buy][limit]


dp = [[[-1 for i in range(3)] for i in range(2)] for i in range(n)]
print(func(0, 1, prices, 2))


# # # # 3. tabulation  TC=O(3*2*n)  SC=O(3*2*n)      (bottom up approach)


prices = [3, 3, 5, 0, 0, 3, 1, 4]
n = len(prices)


dp = [[[-1 for i in range(3)] for i in range(2)] for i in range(n + 1)]


def func(index, buy, prices, limit):
    for buy in range(2):
        for limit in range(3):
            dp[n][buy][limit] = 0

    for index in range(n + 1):
        for buy in range(2):
            dp[index][buy][0] = 0

    for index in range(n - 1, -1, -1):
        for buy in range(2):
            for limit in range(1, 3):

                if buy == 1:
                    buy_stock = -prices[index] + dp[index + 1][0][limit]
                    not_buy = dp[index + 1][1][limit]
                    profit = max(buy_stock, not_buy)
                else:
                    sell = prices[index] + dp[index + 1][1][limit - 1]
                    not_sell = dp[index + 1][0][limit]
                    profit = max(sell, not_sell)
                dp[index][buy][limit] = profit
    return dp[0][1][2]


print(func(0, 1, prices, 2))


# # # 4. tabulation(space-optimization) TC=O(3*2*n)  SC=O(1)


prices = [3, 3, 5, 0, 0, 3, 1, 4]
n = len(prices)


def func(index, buy, prices, limit):
    ahead = [[-1 for i in range(3)] for i in range(2)]
    for buy in range(2):
        for limit in range(3):
            ahead[buy][limit] = 0

        for buy in range(2):
            ahead[buy][0] = 0

    for index in range(n - 1, -1, -1):
        curr = [[-1 for i in range(3)] for i in range(2)]
        for buy in range(2):
            for limit in range(3):
                if limit == 0:
                    profit = 0
                else:
                    if buy == 1:
                        buy_stock = -prices[index] + ahead[0][limit]
                        not_buy = ahead[1][limit]
                        profit = max(buy_stock, not_buy)
                    else:
                        sell = prices[index] + ahead[1][limit - 1]
                        not_sell = ahead[0][limit]
                        profit = max(sell, not_sell)
                    curr[buy][limit] = profit
            ahead = curr
    return ahead[1][2]


print(func(0, 1, prices, 2))
