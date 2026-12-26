from collections import defaultdict


n, k = map(int, input().split())
a = list(map(int, input().split()))

s = [0] * (n+1)
m = defaultdict(int)
for i in range(n) :
    s[i+1] = s[i] + a[i]

for e in s :
    m[e%k] += 1

ans = 0
for e, v in m.items():
    ans += v*(v-1)//2

print(ans)