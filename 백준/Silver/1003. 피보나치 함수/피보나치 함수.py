import sys

cnt = int(sys.stdin.readline())

max_n = 0
test_cases = []

for _ in range(cnt):
    k = int(sys.stdin.readline())
    test_cases.append(k)
    if k > max_n:
        max_n = k

count_0 = [0] * (max_n + 1)
count_1 = [0] * (max_n + 1)

count_0[0] = 1
count_1[0] = 0

if max_n >= 1:
    count_0[1] = 0
    count_1[1] = 1


for i in range(2, max_n + 1):
    count_0[i] = count_0[i - 1] + count_0[i - 2]
    count_1[i] = count_1[i - 1] + count_1[i - 2]

for k in test_cases:
    print(f"{count_0[k]} {count_1[k]}")
