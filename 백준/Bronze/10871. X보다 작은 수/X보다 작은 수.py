import sys

a,b = map(int , sys.stdin.readline().split())

c = list(map(int, input().split()))


for i in range(a):
    if c[i] < b:
        sys.stdout.write(str(c[i]) +' ')