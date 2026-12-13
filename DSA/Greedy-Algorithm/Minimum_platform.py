# tow list is given arrival time and departure time find minimum platform requeired to get pass all this train
arr = [900, 940, 950, 1100, 1500, 1800]
dep = [910, 1200, 1120, 1130, 1900, 2000]


class Solution:
    def minimumPlatform(self, arr, dep):
        arr.sort()
        dep.sort()

        ans = 1
        count = 1
        i = 1
        j = 0
        while i < len(arr) and j < len(dep):
            if arr[i] <= dep[j]:  # one more platform needed
                count += 1
                i += 1
            else:  # one platform can be reduced
                count -= 1
                j += 1
            ans = max(ans, count)
        return ans


obj = Solution()
obj.minimumPlatform(arr, dep)
# TC = O( nlogn + n)
# SC = O(1)
