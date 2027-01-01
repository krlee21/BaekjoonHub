import sys

a = int(sys.stdin.readline())

for i in range(a):
    x,y = map(int, sys.stdin.readline().split())
    sys.stdout.write(str(x+y) + '\n')