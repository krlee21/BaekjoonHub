board = input().split(".")

for t in range(len(board)):
    if len(board[t]) > 0 and len(board[t])%2 != 0:
       print(-1)
       break
    else:
        board[t] = "AAAA"*(len(board[t])//4)+"BB"*((len(board[t])%4)//2)
              
           
else:
    print(*board,sep=".")
   
    




