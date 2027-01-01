import sys

input = sys.stdin.readline

nums = int(input())

for _ in range(0, nums):
    N, M = map(int, input().split())
    important_score = list(map(int, input().split()))

    files = []

    for i in range(0, N):
        files.append(i)

    target = files[M]

    order = 0

    while target in files:
        if important_score[0] == max(important_score):
            important_score.remove(important_score[0])
            check_target = files[0]
            files.remove(files[0])
            order += 1

            if target == check_target:
                print(order)
                break


        else:
            insert_back_score = important_score[0]
            important_score.remove(important_score[0])
            important_score.append(insert_back_score)

            insert_back_file = files[0]
            files.remove(files[0])
            files.append(insert_back_file)