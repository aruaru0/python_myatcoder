n, m = map(int, input().split())
S = [tuple(map(int, input().split())) for _ in range(n)]
T = [tuple(map(int, input().split())) for _ in range(m)]

ss = set(S)
ts = set(T)
smin = min(S)
smax = max(S)
tmin = min(T)
tmax = max(T)

k1 = (tmin[0] - smin[0], tmin[1] - smin[1])
for r, c in S:
    if (r + k1[0], c + k1[1]) not in ts:
        print(-1)
        raise SystemExit

d = (tmax[0] - k1[0] - smax[0], tmax[1] - k1[1] - smax[1])

if d == (0, 0):
    if m == n:
        print(1)
        print(k1[0], k1[1])
    else:
        print(-1)
    raise SystemExit

if d[0] < 0 or (d[0] == 0 and d[1] < 0):
    print(-1)
    raise SystemExit

k2 = (k1[0] + d[0], k1[1] + d[1])
for r, c in S:
    if (r + k2[0], c + k2[1]) not in ts:
        print(-1)
        raise SystemExit

inter = 0
for r, c in S:
    if (r + d[0], c + d[1]) in ss:
        inter += 1

if inter == 2 * n - m:
    print(2)
    print(k1[0], k1[1])
    print(k2[0], k2[1])
else:
    print(-1)
