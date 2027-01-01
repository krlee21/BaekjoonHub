from collections import deque

def bfs(campus, n, m):

    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    visited = [[False] * m for _ in range(n)]


    start_x, start_y = 0, 0
    for i in range(n):
        for j in range(m):
            if campus[i][j] == 'I':
                start_x, start_y = i, j
                break


    queue = deque([(start_x, start_y)])
    visited[start_x][start_y] = True

    people_count = 0

    while queue:
        x, y = queue.popleft()

        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]

            if 0 <= nx < n and 0 <= ny < m and not visited[nx][ny]:
                if campus[nx][ny] == 'X':
                    continue

                if campus[nx][ny] == 'P':
                    people_count += 1

                visited[nx][ny] = True
                queue.append((nx, ny))

    return people_count


n, m = map(int, input().split())
campus = [input().strip() for _ in range(n)]



result = bfs(campus, n, m)
if result == 0:
    print("TT")
else:
    print(result)
