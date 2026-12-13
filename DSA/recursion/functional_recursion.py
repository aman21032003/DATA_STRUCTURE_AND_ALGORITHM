# 1. sum of 1 to n
# def total(sum, i, n):
#     s = 0
#     if i > n:
#         print(sum)
#         return
#     total(sum + i, i + 1, n)
# total(0, 1, 100)

# 2. solving above problem using functional recursion
# def total(n):
#     if n == 1:
#         return 1
#     return n + total(n - 1)
# print(total(100))
# TC=o(n)
# SC=o(n)

# 3. finding factorial using functional recursion
# def fact(n):
#     if n == 1 or n == 0:
#         return 1
#     return n * fact(n - 1)
# num = int(input("enter the number "))
# if num < -1:
#     print("incorect input")
# else:
#     print(fact(num))
# TC=o(n)
# SC=o(n)

# 4. reverse an array using recursion
# you have given two input left and right only this two position and element between them
#  should be reversed
# num = [5, 7, 3, 2, 6, 1, 5, 9]
# left = int(input("enter the left elements position "))
# right = int(input("enter the right elements position "))
# def rev(left, right):
#     if left >= right:
#         print(num)
#         return
#     else:
#         num[left], num[right] = (
#             num[right],
#             num[left],
#         )  # this line code and below three line code are same
#         # temp = num[left]
#         # num[left] = num[right]
#         # num[right] = temp
#         left += 1
#         right -= 1
#         rev(left, right)
# rev(left, right)
# TC=o(n)
# SC=o(n)

# 5. check the string is a palindrome using recursion
# string = input("enter the string ")
# right = len(string)
# left = 0
# def rev(string, left, right):
#     if left >= right:
#         print("its a palindrome")
#         return
#     else:
#         if string[left] != string[right - 1]:
#             print("its not a palindrome")
#             return
#     rev(string, left + 1, right - 1)
# rev(string, left, right)


# 6. find fibonacci number (my method)(its an optimized mathod than below one)
# f = [0, 1]
# a = int(input("enter the position of fibonacci series  to get number"))
# b = 0
# m = 0
# n = 1
# def fab(b, a, m, n):
#     if b == a:
#         print(f[a])
#         return
#     else:
#         temp = m + n
#         f.append(temp)
#         m = n
#         n = temp
#     b += 1
#     fab(b, a, m, n)
# fab(b, a, 0, 1)
# TC=O(n)
# SC=O(n)
# 7. fibonacci (solved by me easy method )
# def fab(n):
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return fab(n - 2) + fab(n - 1)
# num = int(input("enter the postion of fibonacci to get the number"))
# print(fab(num))
# TC=O(2**n)
# SC=O(2**n)
