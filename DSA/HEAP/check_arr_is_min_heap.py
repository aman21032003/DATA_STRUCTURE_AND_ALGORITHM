# check internal node  if they correct leaf node automatical get checked

arr = [2, 3, 4, 4, 5, 5, 6, 7, 10]
n = len(arr)
for i in range((n // 2) - 1, -1, -1):
    l = 2 * i + 1
    r = 2 * i + 2
    if l < n and arr[l] < arr[i]:
        print("false")
        break
    if r < n and arr[r] < arr[i]:
        print("false")
        break
else:
    print("True")

# # TC=O(n/2)
# # SC=O(1))
