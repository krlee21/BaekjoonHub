import sys

cnt = int(sys.stdin.readline())

for i in range(cnt):
    a,b = sys.stdin.readline().split()
    
    for i in b:
        print(i*int(a), end='')
    print()