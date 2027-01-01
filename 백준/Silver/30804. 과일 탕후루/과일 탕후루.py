from collections import defaultdict

def make(arr):
    front = 0
    res = 0
    counter = defaultdict(int)
    unique_count = 0

    for back in range(len(arr)):

        counter[arr[back]] += 1
        if counter[arr[back]] == 1:
            unique_count += 1

   

        while unique_count > 2:
            counter[arr[front]] -= 1
            if counter[arr[front]] == 0:
                unique_count -= 1
            front += 1


        res = max(res, back - front + 1)

    return res


import sys
input = sys.stdin.readline

a = int(input())
array = list(map(int, input().split()))

print(make(array))
