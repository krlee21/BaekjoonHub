import math

a = int(input())
b = list(map(int, input().split()))
c = list(map(int, input().split()))

shirt = 0

for i in b:
    shirt += math.ceil(i / c[0])

cnt = a//c[1]
one = a%c[1]

print(shirt)
print(cnt, one)