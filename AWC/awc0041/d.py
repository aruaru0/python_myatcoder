import heapq

n, k = map(int, input().split())
p = []
for _ in range(n) :
    a, b = map(int, input().split())
    p.append((b, a))

p.sort(reverse=True)

sum, ans = 0,0
pq = []
for i in range(n) :
    b, a = p[i]
    sum += a
    heapq.heappush(pq, a)
    while len(pq) > k :
        sum -= heapq.heappop(pq)
    if len(pq) == k :
        ans = max(ans, sum*b)

print(ans)