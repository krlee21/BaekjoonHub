import sys

a = int(input())

n = list(map(int, sys.stdin.readline().split()))

n.sort()

print(n[0]*n[len(n)-1])