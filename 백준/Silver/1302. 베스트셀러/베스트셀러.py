import sys

n = int(sys.stdin.readline())

book = {}
ans = []

for i in range(n):

    name = sys.stdin.readline().strip()
    
    
    if name in book.keys(): 
        book[name] += 1
    else:
        book[name] = 1
        
num = max(book.values())

for bookn in book.keys():
    if book[bookn] == num:      
        ans.append(bookn)

print(sorted(ans)[0])
    
        



