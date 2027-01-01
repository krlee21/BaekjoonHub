n = int(input())
arr = [input() for _ in range(n)]

arr.sort(key=lambda x: (
    len(x),
    sum(int(c) for c in x if c.isdigit()),
    x
))

print(*arr, sep='\n')

#chatgpt