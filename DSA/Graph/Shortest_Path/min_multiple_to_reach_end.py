# multply start number with number in list to reach destination number
# if its get bigger than mode it by 10**5  give minimum step(multiply) else retun -1

from typing import List
import sys
from collections import deque


class Solution:
    def minimumMultiplications(self, arr: List[int], start: int, end: int) -> int:
        MOD = 100000  # fixed modulus
        distance = [sys.maxsize] * MOD
        distance[start] = 0  # 0 moves to reach start

        queue = deque()
        queue.append([0, start])  # [steps_so_far, current_num]

        while queue:
            step, num = queue.popleft()

            if num == end:  # reached goal
                return step

            # try every multiplier
            for m in arr:
                new_num = (num * m) % MOD
                new_step = step + 1

                # relax only if shorter path
                if new_step < distance[new_num]:
                    distance[new_num] = new_step
                    queue.append([new_step, new_num])

        return -1  # unreachable


arr = [2, 5, 7]
start = 3
end = 30

obj = Solution()

ans = obj.minimumMultiplications(arr, start, end)

print(ans)
# TC = O(N × M)  n=1000  m=len(list)
# SC = O(N)
