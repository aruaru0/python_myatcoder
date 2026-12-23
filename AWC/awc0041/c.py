from bisect import bisect_left

n, k = map(int, input().split())
a = list(map(int, input().split()))
a.sort()

ans = 0
for l in range(n):
    pos = bisect_left(a, k - a[l], l + 1)
    ans += n - pos

print(ans)