import sys

b,a = map(int, sys.stdin.readline().split())

n = 1
c= 1

for i in range(a):
    n*=b-i

for i in range(a):
    c*=a-i

print(int(n/c))