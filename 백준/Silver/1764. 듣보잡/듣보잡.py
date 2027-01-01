import sys
from collections import defaultdict

a, b = map(int, sys.stdin.readline().split())

cnt = a+b

dic = defaultdict(int)

res = []

for i in range(cnt):
    name = input()
    dic[name] += 1
    if dic[name] == 2:
        res.append(name)

res.sort()
print(len(res))
for i in res:
    print(i)

