import sys

a = sys.stdin.readline()

a = int(a)

arr = []

for i in range(a):
    arr.append(int(sys.stdin.readline()))

arr.sort()

for i in arr:
    print(i)