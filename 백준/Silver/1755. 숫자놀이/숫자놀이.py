import math

a, b = map(str, input().split())

arr = {}
num = ["zero","one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
arr2 = []

for i in range(int(a), int(b)+1):
    s = ""
    for k in str(i):
        s += num[int(k)]
    arr[i] = s
    arr2.append(s)

arr2 = sorted(arr.keys(), key=lambda x: arr[x])

for i in range(math.ceil(len(arr2)/10)):
    print(*arr2[10*i:10*i+10])
