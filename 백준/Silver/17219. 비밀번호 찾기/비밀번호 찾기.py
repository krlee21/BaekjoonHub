import sys

input = sys.stdin.readline

a, b = map(int, input().split())

dic = dict()

res = []

for i in range(a):
    site, password = map(str, input().split())
    dic[site.strip()] = password.strip()

for i in range(b):
    catch = input()
    res.append(dic[catch.strip()])

sys.stdout.write("\n".join(res))