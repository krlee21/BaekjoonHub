import sys
from collections import deque

n, m = map(int, sys.stdin.readline().split())

com = {}
ans = []
t = 0

for i in range(m):
    a, b = map(int, sys.stdin.readline().split())
    if b not in com:
        com[b] = []
    com[b].append(a)

def bfs(i):
    visited = [False] * (n + 1)
    visited[k] = True  
    queue = deque([i])
    score = 0

    while queue:
        q = queue.popleft()
        if q in com:
            for t in com[q]:
                if not visited[t]:
                    visited[t] = True
                    queue.append(t)
                    score += 1

    return score

for k in com.keys():

    test = bfs(k)
    
    if test > t:
        ans.clear()
        ans.append(k)
        t = test
    elif test == t:
        ans.append(k)

ans.sort()
print(*ans)
