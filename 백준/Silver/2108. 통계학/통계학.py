import sys
from collections import defaultdict

n = int(sys.stdin.readline())

arr = defaultdict(int)

ave = 0

check_mid = []

for i in range(n):
    k = int(sys.stdin.readline())
    ave += k
    arr[k] += 1
    check_mid.append(k)

ave = round(ave/n)

mid = sorted(check_mid)[n//2]

temp_arr = [key for key, value in arr.items() if value == max(list(arr.values()))]

if len(temp_arr) > 1:
    temp_arr.sort()
    cnt = temp_arr[1]
else:
    cnt = temp_arr[0]


new_list = sorted(list(arr.keys()))

diff = new_list[len(new_list)-1] - new_list[0]

print(ave)
print(mid)
print(cnt)
print(diff)


