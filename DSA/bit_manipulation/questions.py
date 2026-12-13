# # 1. swap two number by using bit manipulation
# a = 5
# b = 10
# a = a ^ b  #  ^ = xor
# b = a ^ b
# # puting value of a from above =(a^b)^b=a^0=a       b^b=0  and a^0=a  is used #now b=a
# a = a ^ b  # puting value of b =a^(a^b)=b^0=b
# print(a)
# print(b)


# 2.1 check if ith bit is set or not (using left shift)(<<)
# = check if a binary form of a number is 1 at ith position
# n = 13 #1101
# i = 2
# k = 1 << i #0100  # 1=0001    1<<2=0100
# num = n & k 1101 &0100=0100
# if num == 0:
#     print("false")
# else:
#     print("true")
# TC=O(1)
# SC=O(1)

# 2.2 check if ith bit is set or not (using right shift)(>>)
# = check if a binary form of a number is 1 at ith position
# n = 13
# i = 2
# k = n >> i
# num = 1 & k
# if num == 0:
#     print("false")
# else:
#     print("true")
# TC=O(1)
# SC=O(1)

# 3. set the ith bit=make the ith position of a number 1 in binary form
# n = 13
# i = 1
# k = 1 << i
# num = n | k

# print(num)
# TC=O(1)
# SC=O(1)

# 4. clear the ith bit=make the ith position of a number 0 in binary form
# n = 13
# i = 2
# k = 1 << i
# k = ~k
# num = n & k

# print(num)
# TC=O(1)
# SC=O(1)

# 5. toggle the ith bit=make the ith position of a number 0  if its 1 and 1 if its 0 in binary form
# n = 13
# i = 1
# k = 1 << i

# num = n ^ k

# print(num)
# TC=O(1)
# SC=O(1)

# 6.  change the last set bit=convert the right most 1 into 0
# logic  conside num=40=>101000   .*. pre_num=39=>100111
# 40 and 39 from left to right every bit is same until first right 1 comes
# then including this 1 next bits are appossit
# num = 15  # 1101
# pre_num = num - 1
# res = num & pre_num
# print(res)
# TC=O(1)
# SC=O(1)

# 7. check if the number is power of 2
num = 0

pre_num = num - 1
res = num & pre_num
if res == 0 and num != 0:
    print("number is power of 2")
else:
    print("number is  not power of 2")
# TC=O(1)
# SC=O(1)
