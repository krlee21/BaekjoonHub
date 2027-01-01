def count_paper(x, y, size, paper, white_count, blue_count):
    color = paper[x][y] 
    is_uniform = True

    for i in range(x, x + size):
        for j in range(y, y + size):
            if paper[i][j] != color:
                is_uniform = False
                break
        if not is_uniform:
            break

    if is_uniform:

        if color == 0:
            white_count[0] += 1
        else:
            blue_count[0] += 1
    else:

        half_size = size // 2
        count_paper(x, y, half_size, paper, white_count, blue_count)
        count_paper(x, y + half_size, half_size, paper, white_count, blue_count)
        count_paper(x + half_size, y, half_size, paper, white_count, blue_count)
        count_paper(x + half_size, y + half_size, half_size, paper, white_count, blue_count)



N = int(input())
paper = [list(map(int, input().split())) for _ in range(N)]

white_count = [0]
blue_count = [0]

count_paper(0, 0, N, paper, white_count, blue_count)

print(white_count[0])
print(blue_count[0])
