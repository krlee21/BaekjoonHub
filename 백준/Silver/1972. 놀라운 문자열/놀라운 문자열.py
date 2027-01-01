a = ""

while True:
    a = input()
    if a == "*":
        break
    if len(a) == 1:
        print(a + " is surprising.")
        continue
    k = len(a)-1
    t = 1
    bool = True
    temp = []

    while True:
        for i in range(k):
            new_temp = a[i]+a[i+t]
          
            if new_temp in temp:
                bool = False
                break
            temp.append(new_temp)

        temp.clear()
        if bool == False:
            print(a + " is NOT surprising.")
            break

        k -= 1
        t += 1 

        if t == len(a):
            print(a + " is surprising.")
            break
