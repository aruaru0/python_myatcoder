T = int(input())
out = []
for _ in range(T):
    n, m = map(int, input().split())
    es = []
    for _ in range(m):
        u, v, c = map(int, input().split())
        es.append((c, u, v))
    es.sort()

    dp = [0] * (n + 1)
    i = 0
    while i < m:
        c = es[i][0]
        j = i
        tmp = []
        # same weight must be applied simultaneously (strictly increasing)
        while j < m and es[j][0] == c:
            _, u, v = es[j]
            tmp.append((u, dp[v] + c))
            tmp.append((v, dp[u] + c))
            j += 1
        for x, val in tmp:
            if val > dp[x]:
                dp[x] = val
        i = j

    out.append(str(max(dp)))

print("\n".join(out))
