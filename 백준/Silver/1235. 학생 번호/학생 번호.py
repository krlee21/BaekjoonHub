a = int(input())
arr = []

for i in range(a):
    k = int(input())
    arr.append(k)

k = 1
while True:
    temp = []
    for t in arr:
        m = t%10**k
        if m in temp:
            break
        temp.append(m)
    else:
        break
    k += 1

print(k)