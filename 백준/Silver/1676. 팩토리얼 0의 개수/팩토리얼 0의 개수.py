a = int(input())

res = 1
cnt = 0

for i in range(1, a+1):
    res*=i


for i in range(len(str(res))-1 , 0 , -1):
    if str(res)[i] != "0":
        break
    cnt += 1
    
print(cnt)