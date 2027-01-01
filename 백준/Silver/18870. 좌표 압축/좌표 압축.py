import sys


input = sys.stdin.readline


a = int(input())
arr = list(map(int, input().split()))


unique_sorted = sorted(set(arr))

dic = {value: index for index, value in enumerate(unique_sorted)}

print(" ".join(map(str, (dic[num] for num in arr))))
