from collections import defaultdict
import sys

cnt = int(sys.stdin.readline())

cdn = defaultdict(list)

for i in range(cnt):
    x,y = map(int, sys.stdin.readline().split())
    cdn[x].append(y)


for x in sorted(list(cdn.keys())):
    cdn[x].sort()
    for cd in cdn[x]:
        print(f"{x} {cd}")