# find largest odd number in string
# in string only number
# it can be a character or substring or whole string


num = "6887421"
n = len(num)
for i in range(n - 1, -1, -1):
    if int(num[i]) % 2 == 1:
        print(num[0 : i + 1])
        break
# # # TC=O(n)
# # # SC=O(1)
