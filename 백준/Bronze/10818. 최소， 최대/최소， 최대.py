a = int(input())

b = []

k = list(map(int, input().split()))

for i in range(a):
    b.append(k[i])

print(str(min(b)) +" "+ str(max(b)))