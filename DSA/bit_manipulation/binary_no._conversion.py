# # convertin integer into binary
# def convert2binary(num: int) -> str:
#     result = ""
#     while num > 0:
#         if num % 2 == 1:
#             result += "1"
#         else:
#             result += "0"
#         num = num // 2
#     result = result[::-1]
#     print(result)


# convert2binary(10)


# TC=O(log2(n))
# SC=O(log2(n))


# convert binary to decimal number
def convert2decimal(x: str) -> int:
    index = len(x) - 1
    total = 0
    power = 0
    while index >= 0:
        num = int(x[index]) * (2**power)
        total += num
        index -= 1
        power += 1
    print(total)


convert2decimal("101101")
# TC=O(n)
# SC=O(1)

# And(&) if all 1 then 1 else 0
# Or(|)  if one is 1 then 1 else 0
# Xor(^) if no. of 1 is odd then 1 else 0
# right shift = x>>k=x/2**k
# left shift  = x<<K
# Not(~)


# x=-13=2'complement of 13
