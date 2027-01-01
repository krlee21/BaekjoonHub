cnt = int(input())

arr = list(map(int, input().split()))

score = 0
fixed = max(arr) 

for i in range(len(arr)):
    arr[i] = arr[i]/fixed*100
    
for i in arr:
    score += i
    
print(round(score/len(arr), 2))