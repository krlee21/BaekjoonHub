from collections import deque

a = int(input())



for i in range(a):
    bool = False
    rotate = False
    func = input()
    length = int(input())

    try:
        arr = deque(list(map(int, input().rstrip("]").strip("[").split(","))))
    except:
        arr = deque([])

    for method in func:

        if method == "R":
            rotate = not rotate
        elif method == "D":
            if not arr:
                bool = True
                break
            if rotate:
                arr.pop()
            else:
                arr.popleft()


    if bool:
        print("error")
    else:
        if rotate:
            arr.reverse()
            print(f"[{','.join(map(str, arr))}]")
        else:
            print(f"[{','.join(map(str, arr))}]")

