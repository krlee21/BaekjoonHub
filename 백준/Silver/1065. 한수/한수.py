a = int(input())

sc = 99


if a < 100:
    sc = a
else:
    arr = [str(k) for k in range(100, a+1)]
    for i in arr:
        if int(i[1]) - int(i[0]) == int(i[2]) - int(i[1]):
            sc+=1

print(sc)