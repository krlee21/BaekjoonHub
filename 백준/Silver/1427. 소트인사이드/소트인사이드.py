a = input()

arr = []

for i in a:
    arr.append(int(i))

arr.sort(reverse=True)

print(*arr, sep="")