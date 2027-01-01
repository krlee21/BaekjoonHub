a = int(input())

arr = list(map(int, input().split()))
m = max(arr)
n = min(arr)
ans = 0

for i in range(m, n-1, -1):
    if arr.count(i) == i:
        ans = i
        break

else:
    if arr.count(0) >= 1:
        ans = -1

print(ans)
