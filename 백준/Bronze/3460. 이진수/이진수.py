cnt = int(input()) 

for i in range(cnt):
    num = int(input())  
    num = format(num, 'b')  
    
    res = []
    
    for j in range(len(num)):
        if num[-(j + 1)] == "1":  
            res.append(str(j)) 

    print(" ".join(res)) 
