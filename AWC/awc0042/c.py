n, d = map(int, input().split())
p = list(map(int, input().split()))
d = list(map(int, input().split()))

mod = 998244353
s = sum(p)%mod
sum_w = sum(d)%mod

ans = 1

si = pow(s, mod-2, mod)
for e in p :
    ti = (e * sum_w) % mod
    ti = (ti*si)%mod
    ans *= ti
    ans %= mod

print(ans)

