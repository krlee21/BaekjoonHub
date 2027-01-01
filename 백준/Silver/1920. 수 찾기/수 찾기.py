import sys

N = int(sys.stdin.readline())

A = list(map(int, sys.stdin.readline().split()))

M = int(sys.stdin.readline())

num = list(map(int, sys.stdin.readline().split()))

A.sort()

def binary_search(array, target, start, end):
    while start <= end:
        mid = (start + end) // 2

        if array[mid] == target:
            return mid
        elif array[mid] > target:
            end = mid - 1
        else:
            start = mid + 1

    return None

for n in num:
    if binary_search(A, n, 0, len(A)-1) == None:
        sys.stdout.write("0\n")
    else:
        sys.stdout.write("1\n")

        