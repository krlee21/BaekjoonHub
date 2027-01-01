a, b = map(int, input().split())

k = 0

arr = []

while (len(arr) < b):
    k += 1
    for i in range(k):
        arr.append(k)

print(sum(arr[a - 1:b]))

