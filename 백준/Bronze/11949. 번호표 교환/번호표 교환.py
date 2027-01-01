import sys

n, m = map(int, sys.stdin.readline().split())
a = [int(sys.stdin.readline().strip()) for _ in range(n)]

for i in range(1, m + 1):
    for j in range(n - 1):  
        if a[j] % i > a[j + 1] % i: 
            a[j], a[j + 1] = a[j + 1], a[j]
            
print(*a)
