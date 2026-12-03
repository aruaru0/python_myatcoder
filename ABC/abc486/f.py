t = int(input())
out = []

for _ in range(t):
    n, m = map(int, input().split())
    ab = [tuple(map(int, input().split())) for _ in range(n)]
    ab.sort(reverse=True)  # descending A

    st = [] 
    eve = [] 

    for a, b in ab:
        p = a
        while b > 0:
            if st and st[-1][0] == p:
                p = st.pop()[1]
                continue

            k = b
            if st:
                d = st[-1][0] - p 
                if d < k:
                    k = d

            eve.append((p - a, 1))
            eve.append((p - a + k, -1))

            p += k
            b -= k

        st.append((a, p))

    eve.sort()

    ans = 0
    c = 0
    l = 0
    for r, d in eve:
        if c > 0 and l < r:
            k = r - l
            cost = c * (l + r - 1) * k // 2  # c * sum_{v=l}^{r-1} v

            if cost <= m:
                m -= cost
                ans += c * k
            else:
                # binary search how many whole cost levels from l are affordable
                ok, ng = 0, k
                while ng - ok > 1:
                    mid = (ok + ng) // 2
                    if c * (2 * l + mid - 1) * mid // 2 <= m:
                        ok = mid
                    else:
                        ng = mid

                m -= c * (2 * l + ok - 1) * ok // 2
                ans += c * ok
                # partial level at cost l+ok
                ans += min(c, m // (l + ok))
                break

        c += d
        l = r

    out.append(str(ans))

print("\n".join(out))
