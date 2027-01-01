a , b = map(int, input().split())
c = list(map(int, input().split()))

t = a*b

for i in range(len(c)):
    c[i] -= t

print(*c)