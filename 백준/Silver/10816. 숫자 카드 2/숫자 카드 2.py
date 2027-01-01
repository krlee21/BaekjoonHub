import sys
import bisect


a = int(sys.stdin.readline())
arr = list(map(int, sys.stdin.readline().split()))
arr.sort()

b = int(sys.stdin.readline())
target = list(map(int, sys.stdin.readline().split()))

resarr = []

for i in range(b):
    left_idx = bisect.bisect_left(arr, target[i])
    right_idx = bisect.bisect_right(arr, target[i])

    
    if left_idx < a and arr[left_idx] == target[i]:
        resarr.append(right_idx - left_idx)
    else:
        resarr.append(0)

# 결과 출력
sys.stdout.write(' '.join(map(str, resarr)) + ' ')
