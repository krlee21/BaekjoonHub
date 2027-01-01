a,b,c = map(int, input().split()) 
d = int(input())  

current_time = a * 3600 + b * 60 + c

total_time = current_time + d  

hour = (total_time // 3600) % 24
minute = (total_time % 3600) // 60
second = (total_time % 3600) % 60

print(hour, minute, second)