import sys

input = sys.stdin.readline

t = int(input())


for _ in range(t):

    ans = 0
    # 1*1, 1*2, 1*3
    a,b,c = map(int, input().split())

    ans = (c // 2) * 3
    c %= 2

    if c == 1:
        ans += 3
        if b > 0:
            b -= 1
            if a > 0:
                a -= 1
        elif a >= 3:
            a -= 3
        else:
            print(ans)
            continue

    ans += b + (a + 1) // 2
    print(ans)



    


    
    


    
