# consider u selling juice at price p and customer comes with the amount of  single note given in bills
#  so u have to give change( return remaining money ) back to costomer in start u dont have any changes(money)
#  every customer buys only one juice at price p
# if all customer get their changes return True else return False
bills = [5, 5, 5, 10, 20]  # do only for last coin is 20
n = len(bills)
p = 5
five = 0
ten = 0
for i in range(n):
    if bills[i] == 5:
        five += 1
    elif bills[i] == 10:
        if five > 0:
            five -= 1
            ten += 1
        else:
            print("False")
            break
    else:
        if five > 0 and ten > 0:
            five -= 1
            ten -= 1
        elif five > 3:
            five -= 3
        else:
            print(False)
            break
else:
    print("True")
# TC=(n)
# SC=(1)
