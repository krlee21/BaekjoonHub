a,b,n = map(int, input().split())

a = a%b

ans = 0

for i in range(n):
    ans = a*10//b
    temp = a*10%b
    a = temp
    
print(ans)



