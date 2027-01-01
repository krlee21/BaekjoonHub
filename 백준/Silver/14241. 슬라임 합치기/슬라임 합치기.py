from collections import deque

a = int(input())

b = list(map(int, input().split()))

b.sort()

#arr = deque(b)

arr = list(b)

res = 0

for i in range(a-1):
    num1 = arr.pop()
    num2 = arr.pop()
    res += num1*num2
    arr.append(num1+num2)

print(res)