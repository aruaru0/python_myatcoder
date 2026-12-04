n, k = map(int, input().split())

a = list(map(int, input().split()))
b = list(map(int, input().split()))

ans = 0
cur_a, cur_b = 0,0
r = 0

for l in range(n) :
    while r < n and cur_b + b[r] <= k :
        cur_a += a[r]
        cur_b += b[r]
        r += 1
    # print(cur_a, cur_b, l, r)
    ans = max(ans, cur_a)
    cur_a -= a[l]
    cur_b -= b[l]

print(ans)