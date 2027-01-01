cnt = int(input())

res = []


for i in range(cnt):
    sen = input()
    sen = list(sen)
    
    if sen[0] == ".":
        break

    arr = []
    temp = True

    for i in range(len(sen)):
            if len(arr) > 0:
                if arr[len(arr)-1] == "(" and sen[i] == ")":
                    arr.pop()

                else:
                    arr.append(sen[i])
            else:
                arr.append(sen[i])



    if len(arr) == 0 and temp:
        res.append("YES")
        
    elif len(arr) != 0 or not temp:
        res.append("NO")
        

for ans in res:
    print(ans)