X = int(input())

n = 1
while n * (n + 1) // 2 < X:
    n += 1

start_index = (n - 1) * n // 2 + 1

pos = X - start_index

if n % 2 == 1:
    numerator = n - pos
    denominator = 1 + pos
else:
    numerator = 1 + pos
    denominator = n - pos

print(f"{numerator}/{denominator}")
