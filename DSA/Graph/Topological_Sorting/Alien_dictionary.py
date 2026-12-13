# normal dictionary   ==>  in order      abcd...xyz
# alien dictonary  ==> any rule aply (like in order   bdac)

# b a a    b comes befor a (down wala a )
# a b c d
# a b c a  # a comes befor c (down wala c)
# c a b
# c a d

# return a list which suggest  the priority of character(alphabets)

from collections import deque


class Solution:
    def alienOrder(self, words):

        # 1. Create graph for all characters
        adj = {ch: [] for word in words for ch in word}

        # 2. Compare adjacent words
        for i in range(len(words) - 1):
            word1 = words[i]
            word2 = words[i + 1]

            # Invalid case: ["abc", "ab"]
            if len(word1) > len(word2) and word1.startswith(word2):
                return ""

            # Find first different character
            for j in range(min(len(word1), len(word2))):
                if word1[j] != word2[j]:
                    u = word1[j]
                    v = word2[j]

                    # u comes before v
                    adj[u].append(v)
                    break

        # 3. Calculate indegree
        indegree = {ch: 0 for ch in adj}

        for u in adj:
            for v in adj[u]:
                indegree[v] += 1

        # 4. Put nodes with indegree 0 into queue
        queue = deque()

        for ch in indegree:
            if indegree[ch] == 0:
                queue.append(ch)

        # 5. Topological sort
        answer = ""

        while queue:
            u = queue.popleft()
            answer += u

            for v in adj[u]:
                indegree[v] -= 1

                if indegree[v] == 0:
                    queue.append(v)

        # 6. Cycle detection
        if len(answer) != len(indegree):
            return ""

        return answer


words = ["wrt", "wrf", "er", "ett", "rftt"]

obj = Solution()
print(obj.alienOrder(words))

# TC=O(3n+e) E=no.of edges
# SC=O(3n)   n==v
