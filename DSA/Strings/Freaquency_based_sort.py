# sort the string according to frequency (type 1)
# Given a string s, sort it in decreasing order based on the frequency of the characters.
#  The frequency of a character is the number of times it appears in the string.

# Return the sorted string. If there are multiple answers, return any of them.

# Example 1:

# Input: s = "tree"
# Output: "eert"
# Explanation: 'e' appears twice while 'r' and 't' both appear once.
# So 'e' must appear before both 'r' and 't'. Therefore "eetr" is also a valid answer.

s = "tree"
res = ""
dict = {}
for ch in s:
    dict[ch] = dict.get(ch, 0) + 1
sorted_dict = sorted(dict.items(), key=lambda x: x[1], reverse=True)
# sort the dict on basis of frequencythat is dict[1] and stores in tuple
for ch, freq in sorted_dict:
    res = res + (ch * freq)

print(res)
# # TC=O(nlogn)
# # SC=O(n)

# sort the string according to frequency  (type 2)
# Given a string s, sort it in decreasing order based on the frequency of the characters.
#  The frequency of a character is the number of times it appears in the string.
# Return the sorted string. If there are multiple answers, return any of them.

# if same frequency sort on basis os ascii value

# Example 1:

# Input: s = "tree"
# Output: "eert"
# Explanation: 'e' appears twice while 'r' and 't' both appear once.
# So 'e' must appear before both 'r' and 't'. Therefore "eetr" is also a valid answer.


s = "tree"
res = ""
dict = {}
for ch in s:
    dict[ch] = dict.get(ch, 0) + 1
sorted_dict = sorted(dict.items(), key=lambda x: (x[1], x[0]))
# sort the dict on basis of frequencythat is dict[1] and stores in tuple
for ch, freq in sorted_dict:
    res = res + (ch * freq)

print(res)
# # TC=O(nlogn)
# # SC=O(n)
