a,b = map(int, input().split())

k = ""

for i in range(a):
    k += str(i+1)

print(k.count(str(b)))
