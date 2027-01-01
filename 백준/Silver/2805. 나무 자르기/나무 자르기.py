N , M = map(int, input().split())

tree = list(map(int, input().split()))

end = max(tree)
start = 0

out = False
res = 0

while True:
    mine = 0
    mid = (end + start) // 2

    for i in tree:
        if i-mid > 0:
            mine += i - mid

    if mine >= M:
        start = mid
    else:
        end = mid



    if start == end+1 or  start+1 == end :
        res = start
        break

print(res)


