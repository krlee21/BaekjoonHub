from collections import deque

a1, b2 = map(int, input().split())

a = deque(sorted(list(map(int, input().split()))))
b = deque(sorted(list(map(int, input().split()))))

score = 0
high = b[-1]

while len(a) > 0 and len(b) > 0:
    
    if a[0] > high:
        break
    
    elif a[0] == b[0]:
        a.popleft()
        b.popleft()
        
    elif a[0] < b[0]:
        a.popleft()
        score += 1
          
    elif a[0] > b[0]:
        b.popleft()
        score += 1
    
print(len(a)+len(b)+score)


