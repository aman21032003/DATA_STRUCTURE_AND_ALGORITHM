# rules of time complexity
# 1.always calculate T.C. in terms of worst case
# 2.avoid the constant value
# 3.avoid lower bound (select hihgest power)
age = int(input("enter the age "))
if age >= 80:
    print("very senior")
elif age >= 60 and age < 80:
    print("senior")
elif age >= 24 and age < 60:
    print("adult")
elif age >= 16 and age < 24:
    print("teen")
else:
    print("baby")
# for above code
# omega    # 1.best case = 2   (lower bound)
# theta    # 2.average case = in between 2 to 5
# bug oh   # 3.worst case = 5    (upper bound)
