# a sorted ncoin list is given of coin pick any coin any time
#  to get total  in mininimum count of coins return the coins
coins = [1, 2, 5, 10, 20, 50, 100, 200, 500, 2000]
total = 47
n = len(coins)
res = []
for i in range(n - 1, -1, -1):
    while total >= coins[i]:
        res.append(coins[i])
        total -= coins[i]

print(res)
# TC=(n)
# SC=(1)
