a, b = map(int, input().split())

find = []

cnt = 0

k = int(input())
for i in range(k):
    find.append(int(input()))
    
cnt = abs(a - b)

for n in find:
    if abs(n-b) < cnt:
        cnt = abs(n-b) + 1
        
print(cnt)
