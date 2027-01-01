a = int(input())
b = list(map(int, input().split()))

res = 0

for i in b:
    up = 1
    if i == 1:
        continue
    for j in range(2,i-1):

        if i%j == 0:
            up = 0
            break

    res += up
    up = 1
    

print(res)