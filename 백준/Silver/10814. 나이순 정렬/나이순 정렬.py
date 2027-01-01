from collections import defaultdict
import sys

member = defaultdict(list)

cnt = int(sys.stdin.readline())


for i in range(cnt):
    j , k = map(str, sys.stdin.readline().split())

    member[int(j)].append(k)

for age in sorted(list(member.keys())):
    
    for name in list(member[age]):
        print(age, name)
