import heapq
import sys

input = sys.stdin.readline

arr = []

a = int(input())

for i in range(a):
    b = int(input())
    if b == 0:
        if len(arr) == 0:
            print(0)
        else:
            res = heapq.heappop(arr)
            print(res[0]*res[1])
    else:
        heapq.heappush(arr, (abs(b), -1 if b < 0 else 1))


