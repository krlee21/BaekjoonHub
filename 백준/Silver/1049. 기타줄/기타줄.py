cnt = list(map(int, input().split()))
pack = []
one = []

for i in range(cnt[1]):
    brand = list(map(int, input().split()))
    pack.append(brand[0])
    one.append(brand[1])
 

if(min(pack) > min(one)*6 and (cnt[0]%6)*min(one) > min(pack)):
    print(min(one)*(cnt[0]//6)*6 + min(pack))
elif(min(pack) <= min(one)*6 and (cnt[0]%6)*min(one) > min(pack)):
    print(min(pack)*(cnt[0]//6) + min(pack))
elif(min(pack) > min(one)*6 and (cnt[0]%6)*min(one) <= min(pack)):
    print(min(one)*(cnt[0]//6)*6 + (cnt[0]%6)*min(one))
elif(min(pack) <= min(one)*6 and (cnt[0]%6)*min(one) <= min(pack)):
    print(min(pack)*(cnt[0]//6) + (cnt[0]%6)*min(one))