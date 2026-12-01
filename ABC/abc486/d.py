n = int(input())
l = [0]*n
p = [0]*n
for i in range(n) :
    l[i], p[i] = map(int, input().split()) 


if l[n - 1] > n:
    print(-1)
    exit()

inf = 10**18
dp = [inf] * (n + 1)
dp[1] = 0

tmp = [inf] * (n + 1)
for i in range(n - 1):
    tmp[:] = dp
    li, pi = l[i], p[i]
    for j in range(li, n):
        if dp[j] + pi < tmp[j + 1]:
            tmp[j + 1] = dp[j] + pi
    dp, tmp = tmp, dp

ans = dp[l[n - 1]]
if ans == inf:
    print(-1)
else:
    print(ans + p[n - 1])