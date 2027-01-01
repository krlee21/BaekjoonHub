a  = int(input())

res = 0

for i in range(a):
    num1, num2 = map(int, input().split())

    res += num1*num2

print(res)
