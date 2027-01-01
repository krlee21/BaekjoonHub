x = int(input())

k = str()
check = 0
while True:
   k += f"{x%2}"
   x//=2
   if (x == 0): break

for i in range(len(k)):
    if(k[i] == "1"):
        check+=1
        
print(check)