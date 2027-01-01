score = {}
total = 0
arr = []

for i in range(8):
    s = int(input())
    score[i+1] = s

sorted_dict = dict(
    sorted(score.items(), key=lambda x: x[1], reverse=True)
)


for i in range(5):
    total+=list(sorted_dict.values())[i]
    arr.append(list(sorted_dict.keys())[i])

arr.sort()

print(total)
print(*arr)
    

