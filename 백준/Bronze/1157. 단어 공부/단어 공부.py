import sys

a = input()

k = {}

check = 0

a = a.lower()

for i in a:
    if list(k.keys()).count(i) == 1:
        continue
    
    k[i] = a.count(i)


if len(list(k.keys())) > 1:
    for i in k.keys():
        
        if max(k.values()) == k[i]:
            check += 1 
        if check == 2:
            print("?")
            break
else:
    print(list(k.keys())[0].upper())
    check = 2


if check != 2:
    print([i for i, j in k.items() if j == max(k.values())][0].upper())
    


