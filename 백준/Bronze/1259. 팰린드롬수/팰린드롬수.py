while True:
    num = input()
    temp = []
    res = True
    if num == "0":
        break
    if len(num)%2 == 1:
        k = len(num)//2 
        for i in range(k):
            temp.append(num[i])
        temp.reverse()
        for i in range(k):
            if(num[i+k+1]) != temp[i]:
                res = False
                break
    else:
        k = len(num)//2 
        for i in range(k):
            temp.append(num[i])
        temp.reverse()
        for i in range(k):
            if(num[i+k]) != temp[i]:
                res = False
                break
        
    if res:
        print("yes")
    else:
        print("no")
            

        

    