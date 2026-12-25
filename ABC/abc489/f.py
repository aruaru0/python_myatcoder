def solve(a):
    x = 0
    y = 0

    def calc():
        nonlocal x, y
        x = (a[0] - a[3]) + (a[5] - a[2])
        y = (a[1] - a[4]) + (a[2] - a[5])

    def rot(t):
        nonlocal a
        a = a[t:] + a[:t]
        calc()

    calc()
    while x < 0 or y < 0:
        rot(1)
    if a[0] < x:
        a.reverse()
        rot(4)

    return x + y + max(0, y - a[1])


s = input()
k, w = map(int, input().split())

rot = [0] * (k + 1)
llen = [0] * (k + 1)
d = [[0] * 6 for _ in range(k + 1)]

rot[0] = 0
llen[0] = 1
d[0][0] = 1

INF = 2 * 10**18

for ki in range(k):
    p = d[ki]
    nd = d[ki + 1]
    v = 0
    l = 0
    for c in s:
        if c == 'F':
            for i in range(6):
                idx = (v + i) % 6
                nd[idx] = min(nd[idx] + p[i], INF)
            v = (v + rot[ki]) % 6
            l += llen[ki]
        elif c == 'L':
            v = (v + 1) % 6
            l += 1
        elif c == 'R':
            v = (v + 5) % 6
            l += 1
        if l > INF:
            l = INF
    rot[ki + 1] = v
    llen[ki + 1] = l

a = [0] * 6
v = 0
for ki in range(k - 1, -1, -1):
    for c in s:
        if w == 0:
            break
        if c == 'F':
            if llen[ki] <= w:
                for i in range(6):
                    idx = (v + i) % 6
                    a[idx] = min(a[idx] + d[ki][i], INF)
                v = (v + rot[ki]) % 6
                w -= llen[ki]
            else:
                break
        elif c == 'L':
            v = (v + 1) % 6
            w -= 1
        elif c == 'R':
            v = (v + 5) % 6
            w -= 1

if w == 1:
    a[v] += 1

print(solve(a))


