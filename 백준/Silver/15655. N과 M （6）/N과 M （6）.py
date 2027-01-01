from itertools import combinations


N, M = map(int, input().split())
numbers = sorted(map(int, input().split())) 

for seq in combinations(numbers, M):
    print(*seq)
