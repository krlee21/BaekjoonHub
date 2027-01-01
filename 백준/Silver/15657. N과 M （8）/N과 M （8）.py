from itertools import combinations_with_replacement

N, M = map(int, input().split()) 
numbers = list(map(int, input().split())) 

numbers.sort() 
sequences = combinations_with_replacement(numbers, M)  

for seq in sequences:
    print(*seq)


