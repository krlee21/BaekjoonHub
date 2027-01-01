n , k, i = map(int, input().split())

round = 0


while k != i:
    k = (k + 1) // 2
    i = (i + 1) // 2
    round += 1
    
print(round)



