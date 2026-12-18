MOD = 998244353
INV2 = (MOD + 1) // 2

n = int(input())
m = 2 * n
base = m + 1
lo = [False] * (m + 1)
d = [0] * (m + 1)
seen = bytearray(m + 1)
vals = []
edges = set()

for _ in range(n):
    a, b = map(int, input().split())
    if a == b:
        if not seen[a]:
            seen[a] = 1
            vals.append(a)
        lo[a] = True
    else:
        if not seen[a]:
            seen[a] = 1
            vals.append(a)
        if not seen[b]:
            seen[b] = 1
            vals.append(b)
        d[a] += 1
        d[b] += 1
        if a > b:
            a, b = b, a
        edges.add(a * base + b)

invp = [1] * (n + 1)
for i in range(1, n + 1):
    invp[i] = invp[i - 1] * INV2 % MOD

p = [0] * (m + 1)
sp = 0
sp2 = 0
for v in vals:
    if not lo[v]:
        p[v] = invp[d[v]]
    sp = (sp + p[v]) % MOD
    sp2 = (sp2 + p[v] * p[v]) % MOD

se = 0
for k in edges:
    se = (se + p[k // base] * p[k % base]) % MOD

sz = len(vals)
ans = (sz * sz - (2 * sz - 1) * sp + sp * sp - sp2 - 2 * se) % MOD
print(ans)
