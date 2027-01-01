l = int(input())
a = input()

alphabet = {chr(i): i - ord('a') + 1 for i in range(ord('a'), ord('z') + 1)}

res = 0
for i in range(0, l):
    res += alphabet.get(a[i])*31**i 


res%=1234567891

print(res)