import sys

arr = []
test = []

for i in range(30):
    test.append(i+1)

for i in range(28):
    a = int(sys.stdin.readline())
    arr.append(a)

for i in arr:
    test.remove(i)

print(f'{test[0]} {test[1]}')