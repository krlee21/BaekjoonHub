
total_price = int(input())


prices = [int(input()) for _ in range(9)]

missing_price = total_price - sum(prices)

print(missing_price)
