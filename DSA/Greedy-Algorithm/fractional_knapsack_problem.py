# a list contain value and weight  u have to add values in a container having weight capacity of w
#  and fractional part can be added into container find maximum value can be added to container
lst = [(100, 20), (60, 10), (100, 50), (200, 50)]


class Item:  # creating claas
    def __init__(self, value, weight):
        self.value = value
        self.weight = weight


items = []
for value, weight in lst:
    items.append(
        Item(value, weight)
    )  # just conerting in a class given in leetcode question and all in items
# items=[(100, 20) (60, 10) (100, 50) (200, 50) ]


# actual code
container_weight = 90
items.sort(key=lambda x: x.value // x.weight, reverse=True)  # very imp

curr_weight = 0
final_value = 0
n = len(items)
for i in range(n):
    if curr_weight + items[i].weight <= container_weight:
        curr_weight += items[i].weight
        final_value += items[i].value

    else:
        rem = container_weight - curr_weight
        cost = rem * (items[i].value // items[i].weight)
        final_value += cost
        break
print(final_value)
# TC=(nlogn+n)
# SC=(1)
