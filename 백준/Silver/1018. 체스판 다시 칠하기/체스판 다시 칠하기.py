N, M = map(int, input().split())
board = [input() for _ in range(N)]

def count_repaints(sub_board):
    repaints = 0
    for i in range(8):
        for j in range(8):
            if (i + j) % 2 == 0:  
                if sub_board[i][j] == 'B':
                    repaints += 1
            else: 
                if sub_board[i][j] == 'W':
                    repaints += 1
    return repaints

min_repaints = float('inf')

for i in range(N - 7):
    for j in range(M - 7):
        sub_board = [row[j:j+8] for row in board[i:i+8]]
        min_repaints = min(min_repaints, count_repaints(sub_board), 64 - count_repaints(sub_board))

print(min_repaints)
