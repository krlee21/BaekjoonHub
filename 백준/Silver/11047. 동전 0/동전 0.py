import sys
from collections import deque

coin, cost = map(int, sys.stdin.readline().split())

arr = deque()

res = 0

for i in range(coin):
    j = int(sys.stdin.readline())
    arr.appendleft(j)

while cost > 0:
    if cost < arr[0]:
        arr.popleft()
    else:
        temp = cost//arr[0]
        cost -= temp*arr[0]
        res += temp
        arr.popleft()

print(res)