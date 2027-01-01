from collections import deque

a = int(input())
arr = [input() for _ in range(a)]
visited = [[False] * a for _ in range(a)]

def dfs(arr, visited, i, j):
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    queue = deque([(i, j)])
    visited[i][j] = True
    res = 1

    while queue:
        x, y = queue.popleft()
        for k in range(4):
            nx, ny = x + dx[k], y + dy[k]
            if 0 <= nx < a and 0 <= ny < a and arr[nx][ny] == "1" and not visited[nx][ny]:
                visited[nx][ny] = True
                res += 1
                queue.append((nx, ny))
    return res

res_arr = []
for i in range(a):
    for j in range(a):
        if arr[i][j] == "1" and not visited[i][j]:
            res_arr.append(dfs(arr, visited, i, j))

res_arr.sort()

print(len(res_arr))
for i in res_arr:
    print(i)
