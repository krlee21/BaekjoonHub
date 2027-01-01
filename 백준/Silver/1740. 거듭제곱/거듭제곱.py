ans = 0

n = int(input())
k = str(bin(n)).split("b")[1]
k = k[::-1]

for i in range(len(k)):
    if k[i] == "1":
        ans += 3**i

print(ans)
