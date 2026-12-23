from atcoder.fenwicktree import FenwickTree

n, m = map(int, input().split())

lsb = [[] for _ in range(m)]
lsr = [[] for _ in range(m)]
for _ in range(n) :
    l, w = map(int, input().split())
    l -= 1
    r = l + w
    r %= m
    if l < r :
        lsb[r].append(l)
    else:
        lsr[l].append(r)


ans = 0
t = FenwickTree(m)
for r in range(m) :
    for l in lsr[r] :
        t.add(l, 1)
    for l in lsb[r] :
        ans += t.sum(l, m)

t = FenwickTree(m)
for r in range(m) :
    t.add(r, len(lsr[r]))
for r in range(m) :
    for l in  lsr[r] :
        ans += t.sum(0, l+1)

print(ans)