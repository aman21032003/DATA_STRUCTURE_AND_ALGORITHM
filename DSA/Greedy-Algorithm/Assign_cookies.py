# two list greed and cookies if greed's element is k then
# cookis element requiered more or equale to k for every element in greed
# find maximum element of greed get cookis not required every element of greed get cookis
greed = [2, 6, 8, 1, 4]
cookies = [4, 2, 7, 1, 2, 3]
greed.sort()  # nlogn for sort
cookies.sort()  # mlogm
n = len(greed)
m = len(cookies)
greed_index = 0
cookies_index = 0
c = 0
while greed_index < n and cookies_index < m:
    if greed[greed_index] <= cookies[cookies_index]:
        c += 1
        greed_index += 1
    cookies_index += 1
print(c)
# TC=(nlogn + mlogm + m)
# SC=(1)
