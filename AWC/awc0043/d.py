n = int(input())
a = list(map(int, input().split()))

a.sort()

ans = 0
tot = sum(a)
for i in range(n) :
    tot -= a[i]
    diff = tot - a[i] * (n-i-1)
    ans += diff

print(ans)