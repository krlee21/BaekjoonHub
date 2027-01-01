import sys

cnt = int(sys.stdin.readline())
res = 0


a = list(map(int, sys.stdin.readline().split()))
b = list(map(int, sys.stdin.readline().split()))

a.sort(reverse=True)
b.sort()



for i in range(cnt):
    res += a[i]*b[i]
    
print(res)
