arr = []

res = 1

for i in range(10):
    arr.append(int(input())%42)


arr.sort()

for i in range(9):
    if(arr[i] != arr[i+1]):
        res += 1
    
print(res)
    
    
