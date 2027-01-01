import sys

input = sys.stdin.readline

n,m = map(int, input().split())
arr = list(map(int, input().split()))
ans = []

arr.sort()

result = []

def dfs(s):
    if len(result) == m:
        print(*result)
        return

    last = 0

    for i in range(s, n):
        if arr[i] == last:
            continue

        last = arr[i]
        result.append(arr[i])

        dfs(i + 1)

        result.pop()

dfs(0)

