cnt = int(input())
ans = 0

for _ in range(cnt):
    a = input()
    check = []

    for i in range(len(a)):
        if a[i] not in check:
            check.append(a[i])
        elif a[i] != a[i-1]:
            break
    else:
        ans += 1

print(ans)