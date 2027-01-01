import math

count = int(input())

for i in range(count):
    k = [int(x) for x in input().split(" ")]

    d = float(((k[0] - k[3])**2 + (k[1] - k[4])**2)**0.5)


    if (k[0] == k[3]) and (k[1] == k[4]):
        
        if (k[2] == k[5]):
            print(-1)
        else:
            print(0)
    else:
        if ((k[2] + k[5] == d) or (abs(k[5] - k[2]) == d)):
            print(1)
        elif (abs(k[2] - k[5] ) < d < (k[2] + k[5]) ):
            print(2)
        else:
            print(0)
