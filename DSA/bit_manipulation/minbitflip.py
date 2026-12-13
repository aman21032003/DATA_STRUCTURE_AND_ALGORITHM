# minimum number of bit flip requred do convert start into goal
start = 10
goal = 7
res = start ^ goal
c = 0
for i in range(0, 32):
    if res & (1 << i) != 0:
        c += 1
print("minimum flip requeses is ", c)
# TC=O(32)
# SC=O(1)
