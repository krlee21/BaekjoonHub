a = input().split()

x, y = int(a[0]), int(a[1])

if (x>y):
    print(">")
elif (x==y):
    print("==")
else:
    print("<")