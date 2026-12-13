# rearange the string to get goal string

s = "anagram"
t = "nagaram"


def func():
    if len(s) != len(t):
        return False
    sort_s = sorted(s)  # in built function to make string in alphabetical order
    sort_t = sorted(t)
    if sort_s == sort_t:
        return True
    return False


print(func())
# # TC=O(2n)
# # SC=O(2n)
# rearange the string to get goal string (optimal)

s = "anagram"
t = "nagaramk"


def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    chars = {}
    for ch in s:
        chars[ch] = chars.get(ch, 0) + 1
    for ch in t:
        if ch not in chars:
            return False
        else:
            if chars[ch] == 0:
                return False
            chars[ch] -= 1
    return True


print(isAnagram(s, t))
# # TC=O(2n)
# # SC=O(26)
