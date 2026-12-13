# count all distinct substring including empty (in continues manner and in order)


# 1. using for loop
# s = "abab"
# n = len(s)
# sub = set()
# for i in range(n):
#     st = ""
#     for j in range(n):
#         st += s[j]
#         sub.add(st)

# print(len(sub)+1)
# # TC=O(n**2)
# # SC=O(n**3)


# 2. using trie

s = "abab"
n = len(s)


class TrieNode:
    def __init__(self):
        self.children = {}


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert_and_count(self, word):
        node = self.root
        count_new_nodes = 0
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
                count_new_nodes += 1
            node = node.children[ch]
        return count_new_nodes


def countDistinctSubstrings(s):
    trie = Trie()
    result = 0

    # Insert all suffixes
    for i in range(len(s)):
        suffix = s[i:]
        result += trie.insert_and_count(suffix)

    # +1 for empty substring
    return result + 1
