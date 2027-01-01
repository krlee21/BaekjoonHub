import sys

S = int(sys.stdin.readline().strip())
D = int(sys.stdin.readline().strip())  

K = (S + D) // 2  
N = (S - D) // 2 

print(K)
print(N)

