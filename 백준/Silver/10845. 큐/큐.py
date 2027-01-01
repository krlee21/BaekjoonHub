import sys
from collections import deque

cnt = int(sys.stdin.readline())

stack = deque()


for i in range(cnt):
    method = list(map(str, sys.stdin.readline().split()))
    
    if method[0] == "push":
        stack.append(int(method[1]))

    elif method[0] == "pop":
        if len(stack) > 0:
            print(stack[0])
            stack.popleft()
        else:
            print(-1)

    elif method[0] == "size":

        print(len(stack))

    elif method[0] == "empty":

        if len(stack) == 0:
            print(1)
        else:
            print(0)
        
    elif method[0] == "front":

        if len(stack) > 0:
            print(stack[0])
            
        else:
            print(-1)
    
    elif method[0] == "back":

        if len(stack) > 0:
            print(stack[len(stack)-1])
            
        else:
            print(-1)