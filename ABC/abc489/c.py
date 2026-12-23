import bisect

n, q = map(int, input().split())

l, r = [0]*n, [0]*n
for i in range(n) :
    l[i], r[i] = map(int, input().split())

l.sort()
r.sort()


for _ in range(q) :
    s, e = map(int, input().split())
    lcnt = bisect.bisect_right(r, s)
    rcnt = n - bisect.bisect_left(l, e)
    print(lcnt + rcnt)