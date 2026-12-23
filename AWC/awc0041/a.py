n, m = map(int, input().split())
c, k = [0] * n, [0] * n
for i in range(n) :
    c[i], k[i] = map(int, input().split())

ans = 0
for _ in range(m) :
    p = int(input())-1
    if k[p] != 0 :
        k[p] -= 1
        ans += c[p]

print(ans)