a = int(input())

arr = [0,1,0,0]

for i in range(a):
    b ,c = map(int, input().split())
    temp = arr[b]
    arr[b] = arr[c]
    arr[c] = temp

print(arr.index(1))
    