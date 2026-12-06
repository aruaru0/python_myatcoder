import atcoder.fenwicktree as ft

n, m, q, k = map(int, input().split())

b = []
for _ in range(m) :
    s, d = map(int, input().split())
    s-=1
    b.append((d, s))

b.sort(reverse=True)

# print(b)

qs = []
for qi in range(q) :
    l, r, t = map(int, input().split())
    l -= 1
    qs.append((t, l, r, qi))

qs.sort(reverse=True)

ans = [0]*q

bit = ft.FenwickTree(n+1)
idx = 0
for t, l, r, qi in qs :
    while idx < len(b) and b[idx][0] >= t :
        bit.add(b[idx][1], 1)
        idx+=1
    ans[qi] = max(0, bit.sum(l, r)-k)

print(*ans, sep='\n')

