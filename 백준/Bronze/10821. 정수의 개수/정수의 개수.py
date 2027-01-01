a = list(map(int, input().split(",")))  

res = 0
for i in a:
    try:
        int(i) 
        res += 1
    except ValueError: 
        pass
print(res)
