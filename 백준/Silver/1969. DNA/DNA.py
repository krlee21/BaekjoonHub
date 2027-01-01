from collections import Counter

a, b = map(int, input().split())

arr = [[] for _ in range(b)]

sc = 0

for i in range(a):
    k = input()
    for j in range(b):
        arr[j].append(k[j])

for i in range(b):
    arr[i].sort()

ans = ""

for i in range(b):
    target = Counter(arr[i])
    ans += str(target.most_common(1)[0][0])

for i in range(b):
    for j in range(a):
        if ans[i] != arr[i][j]:
            sc += 1

print(ans)
print(sc)