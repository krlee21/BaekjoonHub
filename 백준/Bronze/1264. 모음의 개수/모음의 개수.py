arr = ['a', 'e', 'i', 'o', 'u', "A", "I", "E", "O", "U"]

while True:
    a = input()
    cnt = 0
    if a == "#":
        break
    for i in a:
        if i in arr:
            cnt+=1
     
    print(cnt)