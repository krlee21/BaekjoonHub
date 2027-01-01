import sys

input = sys.stdin.readline

cnt = int(input())

arr = []

def combination(n):
    if n == 0:
        return 1
    if n < 0:
        return 0


    return combination(n - 1) + combination(n - 2) + combination(n - 3)


for i in range(cnt):
    num = int(input())
    result = combination(num)
    arr.append(result)

for res in arr:
    print(res)
