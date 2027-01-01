import heapq
import sys

a = int(sys.stdin.readline())

arr = []

for i in range(a):
    num = int(sys.stdin.readline())
    if num == 0:
        if len(arr) == 0:
            print(0)
        else:
            print(-heapq.heappop(arr))

    else:
        heapq.heappush(arr, -num)



