import math

a = int(input())

print(math.isqrt(a) + (math.isqrt(a) ** 2 < a))