cnt = int(input())

for i in range(cnt):
    bonus = 1
    score = 0
    ox = input()
    for i in ox:
        if i == "O":
            score += bonus
            bonus += 1
        else:
            bonus = 1
    print(score)
