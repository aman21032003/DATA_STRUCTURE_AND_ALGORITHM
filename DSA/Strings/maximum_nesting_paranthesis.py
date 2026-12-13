# find maximum nesting of paranthesis

s = "((4+5)(((45))))"
c = 0
maxi = 0
for ch in s:
    if ch == "(":
        c += 1
        maxi = max(maxi, c)
    elif ch == ")":
        c -= 1
    else:
        continue

print(maxi)
# # TC=O(n)
# # SC=O(1)
