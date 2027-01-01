import sys

a,b = map(int, sys.stdin.readline().split())

arr1 = []
arr2 = []


for i in range(a):
    arr1.append(list(map(int, sys.stdin.readline().split())))

for i in range(a):
    arr2.append(list(map(int, sys.stdin.readline().split())))
    
for i in range(a):
    for j in range(b):
        sys.stdout.write(str(arr1[i][j] + arr2[i][j]) + ' ')
        if (j == b-1):
            sys.stdout.write('\n')

    

