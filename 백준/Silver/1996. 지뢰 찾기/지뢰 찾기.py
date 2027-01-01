cnt = int(input())

board = [list(input()) for _ in range(cnt)]
digit = [(0,1), (1,0), (1,1), (0,-1), (-1,0), (-1,-1), (-1, 1), (1, -1)]

for i in range(len(board)):
    temp = []
    for j in range(len(board)):
       
        if board[i][j].isdigit():
            temp.append("*")
        else:
            temp_cnt = 0
            for a,b in digit:
                    if i+a >= 0 and j+b >= 0 and i+a < len(board) and j+b < len(board):
                        if board[i+a][j+b].isdigit(): 
                            temp_cnt += int(board[i+a][j+b])
                    
            temp.append(temp_cnt) if temp_cnt < 10 else temp.append("M")
    for ans in temp:
        print(ans, end="")
    print()