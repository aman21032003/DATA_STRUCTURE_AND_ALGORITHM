# for a given digit what should i press on mobile key to get that digit give all combination
# digit len <=4 in digit 1 is not included
digits = "46"
char_map = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs*",
    "8": "tuv0",
    "9": "wxyz#",
}
res = []


def solve(index, subset):
    if index >= len(digits):
        res.append("".join(subset))
        return
    for ch in char_map[digits[index]]:
        subset.append(ch)
        solve(index + 1, subset)
        subset.pop()


solve(0, [])
print(res)
# # TC=O((4**n)*(n))   # n=len(digits)
# # SC=O(n)
