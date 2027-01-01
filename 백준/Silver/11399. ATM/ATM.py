import sys

input = sys.stdin.readline

cnt = input()

arr = list(map(int, input().split()))

arr.sort(reverse=True)

res = 0

for i in range(1, len(arr)+1):
    res += arr[i-1]*i


print(res)