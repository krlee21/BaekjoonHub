count = int(input())
num = []

for i in range(count):
    num.append([int(x) for x in input().split(" ")])
    
    num[i].sort()

   
for i in range(count):
    m = 1
    n = 1
    for j in range(num[i][0]):
        m *= num[i][1]
        num[i][1] -= 1
        n *= num[i][0]
        num[i][0] -= 1

    print(int(m/n))