
r,c,k = map(int, input().split())

arr = []
visited = [[False] * c for _ in range(r)]

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

for i in range(r):
    j = input()
    arr.append(j)

ans = 0 

def dfs(x, y, s):

    global ans

    if x == 0 and y == c-1:
        if s == k:
            ans += 1
        return

    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]

        if nx < 0 or nx >= r or ny < 0 or ny >= c:
            continue

        if arr[nx][ny] == "T":
            continue

        if visited[nx][ny]:
            continue

        visited[nx][ny] = True
        dfs(nx, ny, s+1)
        visited[nx][ny] = False
        
visited[r - 1][0] = True
dfs(r-1, 0, 1)

print(ans)