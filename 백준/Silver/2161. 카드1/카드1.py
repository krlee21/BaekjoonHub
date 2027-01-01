from collections import deque

a = int(input())
arr = deque([int(i) for i in range(1, a+1)])
ans = []

while len(arr) > 1:
    ans.append(arr.popleft())
    arr.append(arr.popleft())

ans.append(arr.pop())

print(*ans)

