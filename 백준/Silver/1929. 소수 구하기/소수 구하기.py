import math

a = list(map(int, input().split()))


for num in range(a[0], a[1]+1):
    if num == 1:
        continue
    a = True
    for j in range(2, int(math.sqrt(num))+1):
        if num%j == 0:
            a = False
            break
    if a:
        print(num)
    

        