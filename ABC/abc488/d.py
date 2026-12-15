n = int(input())
p = [e-1 for e in map(int, input().split())]

D = 19
to = [[0 for _ in range(n)] for _ in range(D)]
to[0] = p
for i in range(D-1) :
    for v in range(n) :
        to[i+1][v] = to[i][to[i][v]]

cnt = [0]*n
for i in range(n) :
    cnt[to[D-1][i]] += 1
ans = 0
for i in range(n) :
    ans += cnt[i] * (cnt[i]-1) // 2
print(ans)