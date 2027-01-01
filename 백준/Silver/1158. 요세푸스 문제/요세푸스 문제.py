

n, k = map(int, input().split())


yo = list(range(1, 1+n))

ans = []

i = k

while len(yo) > 0:

 
    
    if i > len(yo):
        i -= len(yo)
        while 0 in yo:
            yo.remove(0)
    else:
        ans.append(yo[i-1])
        yo[i-1] = 0
        i+=k

print("<" + str(ans)[1:-1] + ">")