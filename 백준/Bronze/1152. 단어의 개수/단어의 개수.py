a = list(map(str ,input().split(' ')))


while ('' in a):
    a.remove('')

print(len(a))