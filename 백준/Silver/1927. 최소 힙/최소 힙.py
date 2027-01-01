import heapq
import sys

heap = []

a = int(sys.stdin.readline())



for i in range(a):
    num = int(sys.stdin.readline())

    if num == 0:
        if len(heap) == 0:
            print(0)
        else:
            print(heapq.heappop(heap))

    else:
        heapq.heappush(heap, num)






