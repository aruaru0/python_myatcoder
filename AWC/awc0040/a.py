n, m, s = map(int, input().split())
p = list(map(int, input().split()))

for i in range(m) :
    t, q = map(int, input().split())
    t -= 1
    x = p[t] * q
    x -= x//2
    s += x
print(s)
