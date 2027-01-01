import itertools

a = list(map(int, input().split()))  # 첫 번째 입력
b = list(map(int, input().split()))  # 두 번째 입력

target = -1
b.sort()

for comb in itertools.combinations(b, 3):
    check = sum(comb)
    if check <= a[1] and check > target:
        target = check

print(target)
