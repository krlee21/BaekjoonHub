import sys


arr = [x for x in (sys.stdin.readline().strip())]
n = int(sys.stdin.readline().strip())
temp = []

for i in range(n):
    m = sys.stdin.readline().strip()
    if m[0] == 'P':
        arr.append(m[-1])
    elif m[0] == 'L':
        if arr:
            temp.append(arr.pop())
    elif m[0] == 'D':
        if temp:
            arr.append(temp.pop())
    else:
        if arr:
            arr.pop()

while temp:
    arr.append(temp.pop())

sys.stdout.write(''.join(arr))