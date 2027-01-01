n, m = map(int, input().split())
a = list(map(int, input().split()))

c = m
for e in a :
    c = (e*c) // 100

print(c)