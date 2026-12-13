# 1. print x , n times
# def func(x, n):
#     if n == 0:
#         return
#     print(x)
#     func(x , n - 1)
# func(15, 4)
# 2. print 1 to n using recursion
def func(i, n):
    if i > n:
        return
    print(i)
    func(i + 1, n)  # tail recursion


func(1, 4)
