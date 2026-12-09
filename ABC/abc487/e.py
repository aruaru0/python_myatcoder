from math import gcd

MOD = 998244353

A, B, K = map(int, input().split())

if gcd(10, A) != 1:
    print(-1)
    raise SystemExit


def order(m):
    x = 10 % m
    L = 1
    while x != 1:
        x = x * 10 % m
        L += 1
    return L


a = order(A)

if gcd(10, B) != 1:
    l = None 
else:
    b = order(B)
    l = a // gcd(a, b) * b
    if l == a:
        print(-1)
        raise SystemExit


def cnt(X):
    c = X // a
    if l is not None:
        c -= X // l
    return c


lo, hi = 0, 1
while cnt(hi) < K:
    hi *= 2
while hi - lo > 1:
    mid = (lo + hi) // 2
    if cnt(mid) >= K:
        hi = mid
    else:
        lo = mid

print((pow(10, hi, MOD) - 1) % MOD)
