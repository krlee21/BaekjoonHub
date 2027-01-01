arr = list(map(int, input().split()))



arr.reverse()

a,b = arr[0],arr[1]
r = a%b
rx = b

while True:

    if r == 0:
        break
    else:
        temp = r
        r = rx%r
        rx = temp


k1 = a/rx 
k2 = b/rx
res = k1*k2*rx    

print(rx)
print(int(res))