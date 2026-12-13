# Write a function to find the longest common prefix string amongst an array of strings.
# If there is no common prefix, return an empty string "".
# logic -> using first word as base to compare

# Example 1:

# Input: strs = ["flower","flow","flight"]
# Output: "fl"

strs = ["flower", "flow", "flight"]
n = len(strs)


def func():
    res = ""
    base = strs[0]
    if n == 0:
        return " "
    for i in range(0, len(base)):
        for word in strs[1:]:
            if i == len(word) or word[i] != base[i]:
                return res
        res += base[i]
    return res  # for if any word is empty


print(func())
# # # TC=O(m*n) m=base len  n=total word
# # # SC=O(m)
