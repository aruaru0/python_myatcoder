import sys
sys.setrecursionlimit(10**6)

n, k = map(int, input().split())

node = [[] for _ in range(n)]
for i in range(n-1):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    node[u].append(v)
    node[v].append(u)

c = list(map(int, input().split()))

parent = [-1] * n
order = [0]
for v in order:
    p = parent[v]
    for u in node[v]:
        if u != p:
            parent[u] = v
            order.append(u)

dp_a = [0] * n
dp_b = [0] * n

for v in reversed(order):
    p = parent[v]
    base = 0
    d = []
    for u in node[v]:
        if u != p:
            a = dp_a[u]
            b = dp_b[u]
            base += b
            d.append(b - a)

    d.sort(reverse=True)
    cv = c[v]
    a, b, now = 0, -cv, 0
    for i, val in enumerate(d):
        now += val
        t1 = now - cv * ((i + k) // k)
        if t1 > a:
            a = t1
        t2 = now - cv * ((i + k + 1) // k)
        if t2 > b:
            b = t2

    dp_a[v] = base - a
    dp_b[v] = base - b

print(dp_a[0])
            