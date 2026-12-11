n, k = map(int, input().split())
x = list(map(int, input().split()))

x.sort()
x.append(10*18)

r = 0
ans = 0
for l in range(n) :
    while r < n and x[r] - x[l] <= k :
        r+=1
    ans = max(ans, r-l)

print(ans)
