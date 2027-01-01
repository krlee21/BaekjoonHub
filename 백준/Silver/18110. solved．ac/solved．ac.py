from collections import deque
import sys

def manual_round(n):
    if n - int(n) >= 0.5:
        return int(n) + 1
    else:
        return int(n)

a = int(sys.stdin.readline())

arr = []

stack = deque()

delete = manual_round(a * 0.15) 

if a>0:

    for i in range(a):
        k = int(sys.stdin.readline())
        arr.append(k)

    arr.sort()
    stack = deque(arr)

    res = 0

    for i in range(delete):
        stack.pop()
        stack.popleft()

    for i in list(stack):
        res += i


    op = manual_round(res / (a - delete * 2))
else:
    op = 0

print(op)
