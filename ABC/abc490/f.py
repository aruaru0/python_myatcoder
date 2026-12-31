import math


n, k = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

m = 8
d = [(b[i] - a[i]) % m for i in range(n)]
e = [(d[(i + 1) % n] - d[i]) % m for i in range(n)]

g = math.gcd(n, k)
INF = 10**18
c = [[INF] * m for _ in range(g)]

for si in range(g):
    for sp in range(m):
        i, p = si, sp
        tot, r = 0, 0
        for _ in range(n // g):
            x = (e[i] + p) % m
            tot += x
            if i + k >= n:
                r = (r + x) % m
            i = (i + k) % n
            p = x
        if p != sp:
            print(-1)
            exit()
        if tot < c[si][r]:
            c[si][r] = tot

dp = [INF] * m
dp[0] = 0
for i in range(g):
    ndp = [INF] * m
    for j in range(m):
        if dp[j] == INF:
            continue
        for t in range(m):
            val = dp[j] + c[i][t]
            nj = (j + t) % m
            if val < ndp[nj]:
                ndp[nj] = val
    dp = ndp

ans = dp[d[0]]
print(-1 if ans >= INF else ans)


