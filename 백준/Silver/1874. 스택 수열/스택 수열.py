import sys
from collections import deque

cnt = int(sys.stdin.readline())

stack = deque()

res = []

num = 1

unable = False

for i in range(cnt):
    a = int(sys.stdin.readline())

    while True:

        if num > cnt + 1:
            unable = True
            break

        if not stack:
            stack.appendleft(num)
            res.append('+')
            num += 1

        elif stack[0] != a:
            stack.appendleft(num)
            res.append('+')
            num += 1

        elif stack[0] == a:
            res.append('-')
            stack.popleft()
            break

    if unable:
        break

if not unable:
    for i in res:
        print(i)
else:
    print("NO")