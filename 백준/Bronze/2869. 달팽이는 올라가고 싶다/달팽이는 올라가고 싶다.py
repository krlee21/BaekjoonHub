import math


a = list(map(int, input().split()))
A = a[0]
B = a[1]
V = a[2]

days = (V - B) / (A - B)

print(math.ceil(days))