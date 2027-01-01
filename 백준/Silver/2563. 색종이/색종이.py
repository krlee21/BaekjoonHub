arr = set()

cnt = int(input())

for _ in range(cnt):
    a,b = map(int, input().split())
    for i in range(10):
        for j in range(0,10):
            arr.add((a+i,b+j))

print(len(arr))