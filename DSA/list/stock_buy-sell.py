# 1. best time to buy and sell a stock
# buy and sell not happend on same day
# should be maximum profit
# first buy then sell
# buy and sell on any day
# prices = [7, 2, 1, 5, 6, 4, 8]
# n = len(prices)

# max_diff = 0
# for i in range(n):
#     for j in range(i + 1, n):
#         diff = prices[j] - prices[i]
#         max_diff = max(max_diff, diff)
# print("maximum profit is :", max_diff)
# TC=O(n*(n+1)/2)=O(n*2)
# SC=O(1)
# 2. best time to buy and sell a stock (optimal)
# buy and sell not happend on same day
# should be maximum profit
# first buy then sell
# buy and sell on any day
prices = [7, 2, 1, 5, 6, 4, 8]
n = len(prices)
max_profit = float("-inf")
min_price = float("inf")
for i in range(n):
    min_price = min(min_price, prices[i])
    max_profit = max(max_profit, prices[i] - min_price)

print(max_profit)
# TC=O(n)
# SC=O(1)
