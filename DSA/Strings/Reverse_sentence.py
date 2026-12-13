# reverse the word in string

# Example 1:

# Input: s = "the sky is blue"
# Output: "blue is sky the"


# # my method
# s = "the sky is blue"
# s1 = s.split()
# n = len(s1)
# for i in range(n - 1, -1, -1):
#     print(s1[i], end=" ")
# print()
# # # TC=O(n)
# # # SC=O(1)


s = "the sky is blue"
words = s.split()  # n
words.reverse()  # n
res = " ".join(words)  # n
print(res)
# # # TC=O(n)
# # # SC=O(1)
