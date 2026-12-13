# remove outer paranthesis
# for each given combined paranthesisi remove outer most
# always valid string is given= open and close paranthesis are same

# Input: s = "(()())(())"
# Output: "()()()"
# Explanation:
# The input string is "(()())(())", with primitive decomposition "(()())" + "(())".
# After removing outer parentheses of each part, this is "()()" + "()" = "()()()"

s = "(()())(())"
n = len(s)
c = 0
res = ""
for i in s:
    if i == "(":
        c += 1
        if c > 1:
            res += i
    else:
        c -= 1
        if c > 0:
            res += i

print(res)
# # TC=O(n)
# # SC=O(1)
