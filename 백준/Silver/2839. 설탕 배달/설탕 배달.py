import sys

ans = 0

cnt = int(sys.stdin.readline())

k5 = cnt//5
k3 = cnt//3

for j in range(0, k3+1):
    
    for i in range(0, k5+1):
        
        if 5*i + 3*j > cnt:
            
            break
        
        elif 5*i + 3*j == cnt:
            ans = i + j
            break

    if ans > 0:
        break

if ans == 0:
    ans = -1

print(ans)