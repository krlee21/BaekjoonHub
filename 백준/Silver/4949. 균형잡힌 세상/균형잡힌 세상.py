from collections import deque

res = []


while True:
    sen = input()
    sen = list(sen)
    
    if sen[0] == ".":
        break

    arr = []
    temp = True

    for i in range(len(sen)):
        if sen[i] == "(" or sen[i] == ")" or sen[i] == "[" or sen[i] == "]":
            if len(arr) > 0:
                if (arr[len(arr)-1] == "[" and sen[i] == "]" ) or (arr[len(arr)-1] == "(" and sen[i] == ")"):
                    arr.pop()
                elif (arr[len(arr)-1] == "[" and sen[i] == ")" ) or (arr[len(arr)-1] == "(" and sen[i] == "]"): 
                    temp = False
                    break
        
                else:
                    arr.append(sen[i])
            else:
                arr.append(sen[i])



    if len(arr) == 0 and temp:
        res.append("yes")
        
    elif len(arr) != 0 or not temp:
        res.append("no")
        

for ans in res:
    print(ans)