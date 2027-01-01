num = int(input())

res = 0

for i in range(num):
    
    sum = 0

    for j in str(i):
        sum += int(j)

    if(i + sum == num):
        res = i
        break

print(res)