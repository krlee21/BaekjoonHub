a, b = map(int, input().split())

arr = [[0] * 1001 for _ in range(1001)]

for _ in range(a):
    x, y = map(int, input().split())
    arr[x + 500][y + 500] = 1

my_x, my_y = 500, 500

method = input()

for m in method:
    temp_x, temp_y = my_x, my_y

    if m == "U":
        my_y += 1
    elif m == "D":
        my_y -= 1
    elif m == "R":
        my_x += 1
    elif m == "L":
        my_x -= 1

    if 0 <= my_x < 1001 and 0 <= my_y < 1001 and arr[my_x][my_y] == 1:
        my_x, my_y = temp_x, temp_y  

print(my_x - 500, my_y - 500)
