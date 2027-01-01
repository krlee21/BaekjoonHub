import sys

cnt = int(sys.stdin.readline())

arr = [0]*20

for i in range(cnt):
    que = list(map(str, sys.stdin.readline().split()))
    method = que[0]
    if len(que) > 1 :
        num = que[1]
        num = int(num)
        index = num - 1


    if method == "add":

        if arr[index] == 0:
            arr[index] = num

    elif method == "remove":
        arr[index] = 0

    elif method == "check":

        if arr[index] == 0:
            print(0)
        else:
            print(1)

    elif method == "toggle":

        if arr[index] == 0:
            arr[index] = num
        else:
            arr[index] = 0

    elif method == "all":
        arr = list(range(1, 21))

    elif method == "empty":
        arr = [0]*20


