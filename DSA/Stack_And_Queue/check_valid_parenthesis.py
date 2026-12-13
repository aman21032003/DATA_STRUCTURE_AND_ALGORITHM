# check in a list no. of oppening parenthesis is = to no. of closing parenthesis
list = " (,(,)"


def isvalid(s: str) -> bool:
    stack = []
    for b in s:
        if b == "{" or b == "[" or b == "(":
            stack.append(b)

        else:
            if len(stack) == 0:
                return False
            ch = stack.pop()
            if (
                (ch == "(" and b == ")")
                or (ch == "[" and b == "]")
                or (ch == "{" and b == "}")
            ):
                continue
            else:
                return False
    return len(stack) == 0


print(isvalid("()"))
print(isvalid("(){[}]}"))

print(isvalid("(){[}"))
print(isvalid("(){[((}}]}"))
# # TC=O(n)
# # SC=O(n)
