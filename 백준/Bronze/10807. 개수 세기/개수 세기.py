import sys

cnt = int(sys.stdin.readline())

a = list(map(int, sys.stdin.readline().split()))

goal = int(sys.stdin.readline())

sys.stdout.write(str(a.count(goal)))