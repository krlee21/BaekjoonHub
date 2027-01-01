a = int(input())

b = input()

cnt_1 = 0
cnt_2 = 0

for i in b:
    if int(i)%2 == 0 :
        cnt_2 += 1
    else:
        cnt_1 += 1
if cnt_1 > cnt_2:
    print(1)
elif cnt_2 > cnt_1:
    print(0)
else:
    print(-1)