cnt = int(input())

for i in range(cnt):
    h,w,n = map(int, input().split())
    
    first = n%h
    if (first == 0):
        first = h
    second = n//h + 1
    if (n/h == n//h):
        second = n//h
    
    if second >= 10:
        print(str(first)+str(second))
    else:
        print(str(first)+"0"+str(second))