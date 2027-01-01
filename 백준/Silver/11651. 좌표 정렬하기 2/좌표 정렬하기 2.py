from collections import defaultdict
import sys

cnt = int(sys.stdin.readline())

cdn = defaultdict(list)

for i in range(cnt):
    x,y = map(int, sys.stdin.readline().split())
    cdn[y].append(x)


for y in sorted(list(cdn.keys())):
    cdn[y].sort()
    for cd in cdn[y]:
        print(f"{cd} {y} ")