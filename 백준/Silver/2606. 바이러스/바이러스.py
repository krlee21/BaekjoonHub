import sys
from collections import defaultdict

input = sys.stdin.readline

cnt = int(input())  
com = int(input())

dic = defaultdict(list)
arr = [0]*(cnt+1)

for i in range(com):
    a, b = map(int, input().split())
    dic[a].append(b)
    dic[b].append(a)

def virus(index):
    arr[index] = 1
    for neighbor in dic[index]:
        if arr[neighbor] == 0:
            virus(neighbor)


virus(1)

print(arr.count(1) - 1)
