

while True:
    temp = []
    cnt = input()
    if (cnt == "EOI"):
        break
    
    
    for i in (cnt):
        temp.append(i.lower())
    
    
    
    find = 0

    for i in range(len(temp)-3):
        
        if(temp[i] == 'n' and temp[i+1] == 'e' and temp[i+2] == 'm' and temp[i+3] == 'o'):
            find = 1
            break
        
    print("Missing" if find == 0 else "Found")
    