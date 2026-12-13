# # # 1. count the number of digit
# num = int(input("enter the number"))
# n = num
# c = 0
# if n == 0:
#     print("number of digits is", 1)
# else:
#     while n > 0:
#         n = n // 10
#         c = c + 1
#     print("number of digits is", c)
# # # time complexity = o(log10(n))
# # # space complexity = o(1)
# # 2.check the palindrome (using string)
# num = input("enter the number")
# if num == num[::-1]:
#     print("its a palindrome")
# else:
#     print("its not a palindrome")
# # time complexity = o(n)
# # space complexity = o(1)
# # 3.check the palindrome (not use string)
# n = input("enter the number")
# num = n
# r = 0
# while num > 0:
#     d = num % 10
#     num = num // 10
#     r = r * 10 + d
# if n == r:
#     print("its a palindrome")
# else:
#     print("its not a palindrome")
# # time complexity = o(log10(n))
# # space complexity = o(1)
# # 4. check amrstrong number
# num=  int(input("enter the number"))
# n = num
# r = 0
# c = len(str(num))
# if num == 0:
#     print("its a armstrong number")
# while n > 0:
#     d = n % 10
#     n = n // 10#defines the time complexity
#     r = r + d**c
# if r == num:
#     print("its a armstrong number")
# else:
#     print("its not a armstrong numbenum =r")
# # time complexity = o(log10(n))
# # space complexity = o(1)
# 5. find all factors of a given number
# num = int(input("enter the number"))
# for i in range(1, num // 2):
#      if num % i == 0:
#         print(i)
# print(num) # to get last factor which is the itself the number
# # time complexity = o(n)
# # space complexity = o(1)
# 6. find all factors of a given number(optimal)
# import math
# num = int(input("enter the number"))
# for i in range(1, int(math.sqrt(num)) + 1):
#     if num % i == 0:
#         print(i)
#         if num // i != i:
#             print(num // i)
# # time complexity = o(sqrt(n))
# # space complexity = o(k) ,k=no.of factors
# 7. find the frequency(method 1)
# n = int(input("enter the length of input"))
# list = []
# for i in range(1, n + 1):
#     x = int(input("enter the number "))
#     list.append(x)
# dic = {}
# for i in range(n):
#     if list[i] in dic:
#         dic[list[i]] = dic[list[i]] + 1
#     else:
#         dic[list[i]] = 1
# print(dic)
# # time complexity = o(n)
# # space complexity = o(n)
# 8. find the frequency(method 2)

# # time complexity = o(n)
# # space complexity = o(n)
