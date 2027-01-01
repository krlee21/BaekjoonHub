nemo = [list(map(int, input().split())) for _ in range(4)]

a = [[0] * 101 for _ in range(101)]

for x1, y1, x2, y2 in nemo:
    for x in range(x1, x2):
        for y in range(y1, y2):
            a[x][y] = 1
            
area = sum(sum(row) for row in a)

print(area)