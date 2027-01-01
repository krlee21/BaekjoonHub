import sys

cnt = int(input())

ans1 = 0
ans2 = 0

for i in range(cnt):
    temp = ''
    num = list(map(int, sys.stdin.readline().split()))
    
    if num[0] == 1:
        
        ans1+=int(num[1]) 
        ans2^=int(num[1]) 
        
    elif num[0] == 2:

        ans1-=int(num[1]) 
        ans2^=int(num[1]) 
        
    elif num[0] == 3:
        temp =  str(ans1) + "\n"
        
        
    else:
        temp =  str(ans2) + "\n"
        
    sys.stdout.write(temp)