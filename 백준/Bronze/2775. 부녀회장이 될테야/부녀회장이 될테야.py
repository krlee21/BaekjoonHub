cnt = int(input())

flo = []
arr = []


for i in range(cnt):
    res = 1
    k = int(input())   
    n = int(input()) 

    for x in range(n):     
        flo.append(x+1)
    
    for j in range(k+1):
        temp = list(flo) 
        
        for k in range(n):

            flo[k] = sum(temp[:k+1])
        
            
    arr.append(temp[n-1])
    flo.clear()
    temp.clear()

for i in arr:
    print(i)